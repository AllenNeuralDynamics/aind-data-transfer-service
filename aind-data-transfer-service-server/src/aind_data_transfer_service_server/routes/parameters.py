"""Routes to view and update job type parameters."""

import asyncio
import json
import logging

from botocore.exceptions import ClientError
from fastapi import APIRouter, Request
from fastapi.responses import JSONResponse
from pydantic import ValidationError

from aind_data_transfer_service_server.models.api import (
    ErrorResponse,
    ParameterListResponse,
    ParameterResponse,
)
from aind_data_transfer_service_server.models.internal import (
    JobParamInfo,
)
from aind_data_transfer_service_server.openapi import (
    _ERRORS,
    _JOB_TYPE_PATH,
    _MODALITY_PATH,
    _VERSION_PATH,
    _json_body,
)
from aind_data_transfer_service_server.parameter_store import (
    get_parameter_infos,
    get_parameter_value,
    put_parameter_value,
)
from aind_data_transfer_service_server.settings import settings


def list_parameters_v2(_: Request) -> JSONResponse:
    """
    List v2 job type parameters.

    Returns
    -------
    JSONResponse
    """
    params = get_parameter_infos("v2")
    return JSONResponse(
        content={
            "message": "Retrieved job parameters",
            "data": [p.model_dump(mode="json") for p in params],
        },
        status_code=200,
    )


def get_parameter_v2(request: Request) -> JSONResponse:
    """
    Get v2 parameter from AWS param store based on job_type and task_id.

    Returns
    -------
    JSONResponse
    """
    # path params are auto validated
    job_type = request.path_params.get("job_type")
    task_id = request.path_params.get("task_id")
    modality = request.path_params.get("modality")
    param_name = JobParamInfo.get_parameter_name(
        prefix=settings.aind_airflow_param_prefix,
        job_type=job_type,
        task_id=task_id,
        modality=modality,
        version="v2",
    )
    try:
        param_value = get_parameter_value(param_name)
        return JSONResponse(
            content={
                "message": f"Retrieved parameter for {param_name}",
                "data": param_value,
            },
            status_code=200,
        )
    except ClientError as e:
        logging.exception(e, exc_info=True)
        return JSONResponse(
            content={
                "message": f"Error retrieving parameter {param_name}",
                "data": {"error": f"{e.__class__.__name__}{e.args}"},
            },
            status_code=500,
        )


async def put_parameter(request: Request) -> JSONResponse:
    """
    Set parameter in AWS param store based on job_type and task_id.

    Returns
    -------
    JSONResponse
    """
    # User must be signed in
    user = request.session.get("user")
    if not user:
        return JSONResponse(
            content={
                "message": "User not authenticated",
                "data": {"error": "User not authenticated"},
            },
            status_code=401,
        )
    try:
        # path params
        param_info = JobParamInfo(
            name=None,
            last_modified=None,
            job_type=request.path_params.get("job_type"),
            task_id=request.path_params.get("task_id"),
            modality=request.path_params.get("modality"),
            version=request.path_params.get("version"),
        )
        param_name = JobParamInfo.get_parameter_name(
            prefix=settings.aind_airflow_param_prefix,
            job_type=param_info.job_type,
            task_id=param_info.task_id,
            modality=param_info.modality,
            version=param_info.version,
        )
        # update param store
        logging.info(f"Received request from {user} to set parameter {param_name}")
        param_value = await request.json()
        logging.info(f"Setting parameter {param_name} to {param_value}")
        result = await asyncio.to_thread(
            put_parameter_value, param_name=param_name, param_value=param_value
        )
        logging.info(result)
        return JSONResponse(
            content={
                "message": f"Set parameter for {param_name}",
                "data": param_value,
            },
            status_code=200,
        )
    except ValidationError as error:
        return JSONResponse(
            content={
                "message": "Invalid parameter",
                "data": {"errors": json.loads(error.json())},
            },
            status_code=400,
        )
    except Exception as e:
        logging.exception(e, exc_info=True)
        return JSONResponse(
            content={
                "message": f"Error setting parameter {param_name}",
                "data": {"error": f"{e.__class__.__name__}{e.args}"},
            },
            status_code=500,
        )


router = APIRouter()
router.add_api_route(
    "/api/v2/parameters",
    list_parameters_v2,
    methods=["GET"],
    operation_id="list_parameters",
    responses={200: {"model": ParameterListResponse}},
)
router.add_api_route(
    "/api/v2/parameters/job_types/{job_type:str}/tasks/{task_id:str}",
    get_parameter_v2,
    methods=["GET"],
    operation_id="get_parameter",
    responses={200: {"model": ParameterResponse}, 500: _ERRORS[500]},
    openapi_extra={"parameters": _JOB_TYPE_PATH},
)
router.add_api_route(
    "/api/v2/parameters/job_types/{job_type:str}/tasks/{task_id:str}/{modality:str}",
    get_parameter_v2,
    methods=["GET"],
    operation_id="get_modality_parameter",
    responses={200: {"model": ParameterResponse}, 500: _ERRORS[500]},
    openapi_extra={"parameters": _JOB_TYPE_PATH + _MODALITY_PATH},
)
_PUT_ERRORS = {
    400: {"model": ErrorResponse, "description": "Invalid parameter"},
    401: {"model": ErrorResponse, "description": "User not signed in"},
    500: _ERRORS[500],
}
router.add_api_route(
    "/api/{version:str}/parameters/job_types/{job_type:str}/tasks/{task_id:str}",
    put_parameter,
    methods=["PUT"],
    operation_id="put_parameter",
    responses={200: {"model": ParameterResponse}, **_PUT_ERRORS},
    openapi_extra={"parameters": _VERSION_PATH + _JOB_TYPE_PATH}
    | _json_body({"type": "object", "additionalProperties": True}),
)
router.add_api_route(
    "/api/{version:str}/parameters/job_types/{job_type:str}/tasks/{task_id:str}/{modality:str}",
    put_parameter,
    methods=["PUT"],
    operation_id="put_modality_parameter",
    responses={200: {"model": ParameterResponse}, **_PUT_ERRORS},
    openapi_extra={"parameters": _VERSION_PATH + _JOB_TYPE_PATH + _MODALITY_PATH}
    | _json_body({"type": "object", "additionalProperties": True}),
)
