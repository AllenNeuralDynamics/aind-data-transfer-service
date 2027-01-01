"""Routes to validate and submit v3 jobs."""

import json
import logging
from typing import Callable

from fastapi import APIRouter, Request
from fastapi.responses import JSONResponse, StreamingResponse
from pydantic import ValidationError

from aind_data_transfer_service_server import (
    __version__ as aind_data_transfer_service_version,
)
from aind_data_transfer_service_server.airflow import airflow_client
from aind_data_transfer_service_server.configs.csv_handler import (
    map_csv_row_to_job,
    map_csv_row_to_job_v3,
)
from aind_data_transfer_service_server.configs.job_upload_template import JobUploadTemplateV3
from aind_data_transfer_service_server.log_handler import EventType, log_submit_job_request_v3
from aind_data_transfer_service_server.models.api import (
    ErrorResponse,
    SubmitJobsResponse,
    ValidateCsvV3Response,
    ValidateJsonResponse,
)
from aind_data_transfer_service_server.models.core import validation_context
from aind_data_transfer_service_server.models.v3 import SubmitJobRequestV3
from aind_data_transfer_service_server.openapi import _ERRORS, _json_body, _ref
from aind_data_transfer_service_server.parameter_store import get_job_types, get_step_presets
from aind_data_transfer_service_server.routes.jobs import (
    TEMPLATE_RESPONSES,
    _get_validation_context,
    get_current_jobs,
    read_csv_file,
    template_response,
)
from aind_data_transfer_service_server.settings import settings

_CSV_FILE_BODY_V3 = {
    "requestBody": {
        "required": True,
        "content": {
            "multipart/form-data": {
                "schema": {
                    "type": "object",
                    "properties": {
                        "file": {"type": "string", "format": "binary"},
                        "transfer_version": {
                            "type": "string",
                            "enum": ["v2", "v3"],
                            "default": "v2",
                            "description": "Version of the jobs in the file.",
                        },
                    },
                    "required": ["file"],
                }
            }
        },
    }
}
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


async def _get_csv_row_mapper(request: Request, version: str) -> Callable[[dict], dict]:
    """
    Get a function that validates a csv row as a job of the version and returns it as json.

    Parameters
    ----------
    request : Request
    version : str

    Returns
    -------
    Callable[[dict], dict]
    """
    if version == "v3":
        context = {
            "job_types": await get_job_types("v3"),
            "step_presets": await get_step_presets("v3"),
        }
        return lambda row: json.loads(
            map_csv_row_to_job_v3(row=row, context=context).model_dump_json(exclude_none=True)
        )
    context_v2 = await _get_validation_context(request)

    def to_json_v2(row: dict) -> dict:
        """
        Validate a csv row as a v2 job and return it as json.

        Parameters
        ----------
        row : dict

        Returns
        -------
        dict
        """
        with validation_context(context_v2):
            job = map_csv_row_to_job(row=row)
        return json.loads(job.model_dump_json(round_trip=True, exclude_none=True, warnings=False))

    return to_json_v2


async def validate_csv_v3(request: Request) -> JSONResponse:
    """
    Validate a csv or xlsx file of v2 or v3 jobs. Return parsed contents as json.

    The transfer_version form field sets whether the rows are v2 or v3 jobs, and
    defaults to v2.

    Returns
    -------
    JSONResponse
    """
    logging.info("Received request to validate csv v3")
    async with request.form() as form:
        version = None
        jobs = []
        errors = []
        transfer_version = str(form.get("transfer_version") or "v2").strip()
        if not form["file"].filename.endswith((".csv", ".xlsx")):
            errors.append("Invalid input file type")
        elif transfer_version not in ["v2", "v3"]:
            errors.append(f"transfer_version must be v2 or v3, not {transfer_version}")
        else:
            version = transfer_version
            csv_reader = read_csv_file(form["file"].filename, await form["file"].read())
            to_json = await _get_csv_row_mapper(request, version)
            for row in csv_reader:
                if not any(row.values()):
                    continue
                try:
                    jobs.append(to_json(row))
                except ValidationError as e:
                    errors.append(e.json())
                except Exception as e:
                    errors.append(f"{str(e.args)}")
    return JSONResponse(
        status_code=406 if errors else 200,
        content={
            "message": "There were errors" if errors else "Valid Data",
            "data": {"transfer_version": version, "jobs": jobs, "errors": errors},
        },
    )


async def download_job_template_v3(_: Request) -> StreamingResponse:
    """
    Get v3 job template as xlsx filestream for download.

    Returns
    -------
    StreamingResponse
    """
    return template_response(JobUploadTemplateV3)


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
router.add_api_route(
    "/api/v3/validate_csv",
    validate_csv_v3,
    methods=["POST"],
    operation_id="validate_csv_v3",
    responses={
        200: {"model": ValidateCsvV3Response},
        406: {"model": ValidateCsvV3Response, "description": "Invalid file"},
    },
    openapi_extra=_CSV_FILE_BODY_V3,
)
router.add_api_route(
    "/api/v3/job_upload_template",
    download_job_template_v3,
    methods=["GET"],
    operation_id="get_job_upload_template_v3",
    response_class=StreamingResponse,
    responses=TEMPLATE_RESPONSES,
)
