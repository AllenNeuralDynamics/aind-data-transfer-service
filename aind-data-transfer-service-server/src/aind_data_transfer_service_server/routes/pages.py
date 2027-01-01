"""Routes that render HTML pages."""

import json
import logging
import os

from fastapi import Request
from fastapi.responses import HTMLResponse, JSONResponse, Response
from fastapi.templating import Jinja2Templates
from starlette.responses import RedirectResponse

from aind_data_transfer_service_server.models.internal import (
    AirflowDagRunsRequestParameters,
    JobParamInfo,
)
from aind_data_transfer_service_server.models.v3 import FanOutTaskV3, TasksV3
from aind_data_transfer_service_server.routes.jobs import get_task_logs, get_tasks_list
from aind_data_transfer_service_server.settings import settings

template_directory = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "templates"))
templates = Jinja2Templates(directory=template_directory)
templates.env.globals["banner_message"] = settings.banner_message


async def index(request: Request) -> HTMLResponse:
    """
    GET|POST /: form handler.

    Returns
    -------
    HTMLResponse
      The rendered page.
    """
    user = request.session.get("user")
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context=({
            "user_signed_in": user is not None,
            "project_names_url": settings.aind_metadata_service_project_names_url,
        }),
    )


async def job_tasks_table(request: Request) -> HTMLResponse:
    """
    Get Job Tasks table given a job id.

    Returns
    -------
    HTMLResponse
      The rendered page.
    """
    try:
        response_tasks = await get_tasks_list(request)
    except Exception:
        message = "Unable to retrieve job tasks list from airflow"
        logging.exception(message)
        response_tasks = JSONResponse(status_code=500, content={"message": message, "data": {}})
    response_tasks_json = json.loads(response_tasks.body)
    data = response_tasks_json.get("data")
    return templates.TemplateResponse(
        request=request,
        name="job_tasks_table.html",
        context=({
            "status_code": response_tasks.status_code,
            "message": response_tasks_json.get("message"),
            "errors": data.get("errors", []),
            "total_entries": data.get("total_entries", 0),
            "job_tasks_list": data.get("job_tasks_list", []),
        }),
    )


async def task_logs(request: Request) -> HTMLResponse:
    """
    Get task logs given a job id, task id, and task try number.

    Returns
    -------
    HTMLResponse
      The rendered page.
    """
    try:
        response_tasks = await get_task_logs(request)
    except Exception:
        message = "Unable to retrieve task logs from airflow"
        logging.exception(message)
        response_tasks = JSONResponse(status_code=500, content={"message": message, "data": {}})
    response_tasks_json = json.loads(response_tasks.body)
    data = response_tasks_json.get("data")
    return templates.TemplateResponse(
        request=request,
        name="task_logs.html",
        context=({
            "status_code": response_tasks.status_code,
            "message": response_tasks_json.get("message"),
            "errors": data.get("errors", []),
            "logs": data.get("logs"),
        }),
    )


async def jobs(request: Request) -> HTMLResponse:
    """
    Get Job Status page with pagination.

    Returns
    -------
    HTMLResponse
      The rendered page.
    """
    user = request.session.get("user")
    dag_ids = AirflowDagRunsRequestParameters.model_fields["dag_ids"].default
    return templates.TemplateResponse(
        request=request,
        name="job_status.html",
        context=({
            "user_signed_in": user is not None,
            "project_names_url": settings.aind_metadata_service_project_names_url,
            "dag_ids": dag_ids,
        }),
    )


async def job_params(request: Request) -> HTMLResponse:
    """
    Get Job Parameters page.

    Returns
    -------
    HTMLResponse
      The rendered page.
    """
    user = request.session.get("user")
    return templates.TemplateResponse(
        request=request,
        name="job_params.html",
        context=({
            "user_signed_in": user is not None,
            "project_names_url": settings.aind_metadata_service_project_names_url,
            "default_version": "v2",
            "modalities": JobParamInfo._MODALITIES_LIST,
            "modality_tasks": {
                "v2": JobParamInfo._MODALITY_TASKS,
                "v3": [k for k, v in TasksV3.model_fields.items() if v.annotation is FanOutTaskV3],
            },
            "steps": list(TasksV3.model_fields),
        }),
    )


async def admin(request: Request) -> Response:
    """
    Get admin page if authenticated, else redirect to login.

    Returns
    -------
    Response
    """
    user = request.session.get("user")
    if user:
        return templates.TemplateResponse(
            request=request,
            name="admin.html",
            context=({
                "user_signed_in": user is not None,
                "user_name": user.get("name", "unknown"),
                "user_email": user.get("email", "unknown"),
                "project_names_url": settings.aind_metadata_service_project_names_url,
            }),
        )
    return RedirectResponse(url="/login")
