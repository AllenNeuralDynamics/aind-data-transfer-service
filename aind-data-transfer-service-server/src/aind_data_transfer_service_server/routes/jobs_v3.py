"""Routes to validate and submit v3 jobs."""

import json
import logging

from fastapi import APIRouter, Request
from fastapi.responses import JSONResponse
from pydantic import ValidationError

from aind_data_transfer_service_server import (
    __version__ as aind_data_transfer_service_version,
)
from aind_data_transfer_service_server.airflow import airflow_client
from aind_data_transfer_service_server.log_handler import EventType, log_submit_job_request_v3
from aind_data_transfer_service_server.models.api import (
    ErrorResponse,
    SubmitJobsResponse,
    ValidateJsonResponse,
)
from aind_data_transfer_service_server.models.v3 import SubmitJobRequestV3
from aind_data_transfer_service_server.openapi import _ERRORS, _json_body, _ref
from aind_data_transfer_service_server.parameter_store import get_job_types, get_step_presets
from aind_data_transfer_service_server.routes.jobs import get_current_jobs
from aind_data_transfer_service_server.settings import settings

_V3_DISABLED_MESSAGE = "v3 submissions are turned off. Use validate_json to check requests."


async def _get_validation_context_v3(request: Request) -> dict:
    """
    Get the job types, step presets, and current jobs used to validate v3 jobs.

    Returns
    -------
    dict
    """
    return {
        "job_types": await get_job_types("v3"),
        "step_presets": await get_step_presets("v3"),
        "current_jobs": await get_current_jobs(request),
    }


async def validate_json_v3(request: Request) -> JSONResponse:
    """
    Validate a v3 job request.

    Returns
    -------
    JSONResponse
    """
    logging.info("Received request to validate json v3")
    content = await request.json()
    context = await _get_validation_context_v3(request)
    try:
        model = SubmitJobRequestV3.model_validate(content, context=context)
    except ValidationError as e:
        logging.warning(f"There were validation errors processing {content}")
        return JSONResponse(
            status_code=406,
            content={
                "message": "There were validation errors",
                "data": {
                    "version": aind_data_transfer_service_version,
                    "model_json": content,
                    "errors": json.loads(e.json()),
                },
            },
        )
    return JSONResponse(
        status_code=200,
        content={
            "message": "Valid model",
            "data": {
                "version": aind_data_transfer_service_version,
                "model_json": content,
                "validated_model_json": json.loads(model.model_dump_json(exclude_none=True)),
            },
        },
    )


async def submit_jobs_v3(request: Request) -> JSONResponse:
    """
    Send a v3 job request to Airflow.

    Returns
    -------
    JSONResponse
    """
    logging.info("Received request to submit jobs v3")
    if not settings.enable_v3_submissions:
        return JSONResponse(
            status_code=403,
            content={"message": _V3_DISABLED_MESSAGE, "data": {"errors": [_V3_DISABLED_MESSAGE]}},
        )
    content = await request.json()
    log_submit_job_request_v3(content=content, event_type=EventType.STAGE_START)
    try:
        context = await _get_validation_context_v3(request)
        model = SubmitJobRequestV3.model_validate(content, context=context)
        response = await airflow_client().post(
            url=settings.aind_airflow_service_url,
            json={"conf": json.loads(model.model_dump_json(exclude_none=True))},
            timeout=120,
        )
        response.raise_for_status()
    except ValidationError as e:
        logging.warning(f"There were validation errors processing {content}")
        log_submit_job_request_v3(content=content, event_type=EventType.STAGE_FAILURE)
        return JSONResponse(
            status_code=406,
            content={
                "message": "There were validation errors",
                "data": {"responses": [], "errors": json.loads(e.json())},
            },
        )
    except Exception:
        log_submit_job_request_v3(content=content, event_type=EventType.STAGE_FAILURE)
        raise
    log_submit_job_request_v3(content=content, event_type=EventType.STAGE_COMPLETE)
    return JSONResponse(
        status_code=response.status_code,
        content={
            "message": "Submitted request to airflow",
            "data": {"responses": [response.json()], "errors": []},
        },
    )


router = APIRouter()
router.add_api_route(
    "/api/v3/validate_json",
    validate_json_v3,
    methods=["POST"],
    operation_id="validate_json_v3",
    responses={200: {"model": ValidateJsonResponse}, **_ERRORS},
    openapi_extra=_json_body(_ref(SubmitJobRequestV3)),
)
router.add_api_route(
    "/api/v3/submit_jobs",
    submit_jobs_v3,
    methods=["POST"],
    operation_id="submit_jobs_v3",
    responses={
        200: {"model": SubmitJobsResponse},
        403: {"model": ErrorResponse, "description": "v3 submissions are turned off"},
        **_ERRORS,
    },
    openapi_extra=_json_body(_ref(SubmitJobRequestV3)),
)
