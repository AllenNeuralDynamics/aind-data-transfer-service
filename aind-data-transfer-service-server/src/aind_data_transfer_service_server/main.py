"""Starts and runs the service."""

from asyncio import Semaphore
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.openapi.utils import get_openapi
from fastapi_cache import FastAPICache
from fastapi_cache.backends.inmemory import InMemoryBackend
from fastapi_cache.backends.redis import RedisBackend
from redis.asyncio import from_url  # noqa
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.middleware.sessions import SessionMiddleware
from starlette.routing import Route

from aind_data_transfer_service_server import __version__ as service_version
from aind_data_transfer_service_server.airflow import airflow_client_lifespan
from aind_data_transfer_service_server.errors import internal_error_middleware
from aind_data_transfer_service_server.models.api import (
    CancelJobRequest,
)
from aind_data_transfer_service_server.models.core import (
    SubmitJobRequestV2,
)
from aind_data_transfer_service_server.models.v3 import SubmitJobRequestV3
from aind_data_transfer_service_server.routes.auth import auth, login, logout
from aind_data_transfer_service_server.routes.jobs import router as jobs_router
from aind_data_transfer_service_server.routes.jobs_v3 import router as jobs_v3_router
from aind_data_transfer_service_server.routes.pages import (
    admin,
    index,
    job_params,
    job_tasks_table,
    jobs,
    task_logs,
)
from aind_data_transfer_service_server.routes.parameters import router as parameters_router
from aind_data_transfer_service_server.settings import settings

routes = [
    Route("/", endpoint=index, methods=["GET", "POST"]),
    Route("/jobs", endpoint=jobs, methods=["GET"]),
    Route("/job_tasks_table", endpoint=job_tasks_table, methods=["GET"]),
    Route("/task_logs", endpoint=task_logs, methods=["GET"]),
    Route("/job_params", endpoint=job_params, methods=["GET"]),
    Route("/login", login, methods=["GET"]),
    Route("/logout", logout, methods=["GET"]),
    Route("/auth", auth, methods=["GET"]),
    Route("/admin", admin, methods=["GET"]),
]


# noinspection PyUnresolvedReferences
@asynccontextmanager
async def lifespan(_: FastAPI) -> AsyncIterator[None]:
    """Init cache and add to lifespan of app."""
    app.state.get_job_status_list_semaphore = Semaphore(settings.job_status_list_semaphore)
    app.state.validate_airflow_semaphore = Semaphore(settings.validate_airflow_semaphore)
    # TODO: Add check
    if settings.redis_url is not None:  # pragma: no cover
        redis = from_url(settings.redis_url)
        FastAPICache.init(RedisBackend(redis), prefix="fastapi-cache")
    else:
        FastAPICache.init(InMemoryBackend(), prefix="fastapi-cache")
    async with airflow_client_lifespan():
        yield


app = FastAPI(
    title="aind-data-transfer-service",
    description="Handles compress and upload requests.",
    summary="Handles compress and upload requests.",
    version=service_version,
    license_info={"name": "MIT", "identifier": "MIT"},
    lifespan=lifespan,
    routes=routes,
)
app.include_router(jobs_router)
app.include_router(jobs_v3_router)
app.include_router(parameters_router)


def custom_openapi() -> dict:
    """
    Build the OpenAPI schema, adding the request models handlers read directly.

    Returns
    -------
    dict
    """
    if app.openapi_schema:
        return app.openapi_schema
    schema = get_openapi(
        title=app.title,
        version=app.version,
        summary=app.summary,
        description=app.description,
        license_info=app.license_info,
        routes=app.routes,
    )
    components = schema.setdefault("components", {}).setdefault("schemas", {})
    for model in (SubmitJobRequestV2, SubmitJobRequestV3, CancelJobRequest):
        model_schema = model.model_json_schema(ref_template="#/components/schemas/{model}")
        for name, definition in model_schema.pop("$defs", {}).items():
            components.setdefault(name, definition)
        components[model.__name__] = model_schema
    # Generated clients read a per-modality dict as an empty Task, so v2 tasks are
    # described as plain objects and sent as written. The server still validates them.
    components["UploadJobConfigsV2"]["properties"]["tasks"]["additionalProperties"] = {
        "type": "object"
    }
    app.openapi_schema = schema
    return schema


app.openapi = custom_openapi

# Added first so it runs inside CORS and its responses get CORS headers
app.add_middleware(BaseHTTPMiddleware, dispatch=internal_error_middleware)
# noinspection PyTypeChecker
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["GET"],
    allow_headers=["*"],
)
app.add_middleware(
    SessionMiddleware,
    secret_key=settings.app_secret_key.get_secret_value(),
    max_age=settings.session_max_age,
)
