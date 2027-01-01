"""Routes to view and update job type parameters."""

import asyncio
import json
import logging
import re

from fastapi import APIRouter, Request
from fastapi.responses import JSONResponse
from pydantic import ValidationError

from aind_data_transfer_service_server.models.api import (
    ErrorResponse,
    ParameterListResponse,
    ParameterResponse,
    StepPresetListResponse,
)
from aind_data_transfer_service_server.models.internal import (
    JobParamInfo,
)
from aind_data_transfer_service_server.models.v3 import TasksV3
from aind_data_transfer_service_server.openapi import (
    _ERRORS,
    _JOB_TYPE_PATH,
    _MODALITY_PATH,
    _STR,
    _VERSION_PATH,
    _json_body,
    _param,
)
from aind_data_transfer_service_server.parameter_store import (
    clear_parameters_cache,
    get_parameter_infos,
    get_parameter_value,
    get_step_preset_infos,
    get_step_preset_parameter_name,
    put_parameter_value,
)
from aind_data_transfer_service_server.settings import settings


def _list_parameters(version: str) -> JSONResponse:
    """
    List job type parameters for a version.

    Parameters
    ----------
    version : str

    Returns
    -------
    JSONResponse
    """
    params = get_parameter_infos(version)
    return JSONResponse(
        content={
            "message": "Retrieved job parameters",
            "data": [p.model_dump(mode="json") for p in params],
        },
        status_code=200,
    )


def list_parameters_v2(_: Request) -> JSONResponse:
    """
    List v2 job type parameters.

    Returns
    -------
    JSONResponse
    """
    return _list_parameters("v2")


def list_parameters_v3(_: Request) -> JSONResponse:
    """
    List v3 job type parameters.

    Returns
    -------
    JSONResponse
    """
    return _list_parameters("v3")


def _get_parameter(request: Request, version: str) -> JSONResponse:
    """
    Get parameter from AWS param store based on job_type and task_id.

    Parameters
    ----------
    request : Request
    version : str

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
        version=version,
    )
    param_value = get_parameter_value(param_name)
    return JSONResponse(
        content={
            "message": f"Retrieved parameter for {param_name}",
            "data": param_value,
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
    return _get_parameter(request, "v2")


def get_parameter_v3(request: Request) -> JSONResponse:
    """
    Get v3 parameter from AWS param store based on job_type and task_id.

    Returns
    -------
    JSONResponse
    """
    return _get_parameter(request, "v3")


def list_step_presets_v3(_: Request) -> JSONResponse:
    """
    List v3 step presets.

    Returns
    -------
    JSONResponse
    """
    infos = get_step_preset_infos("v3")
    return JSONResponse(
        content={
            "message": "Retrieved step presets",
            "data": [i.model_dump(mode="json") for i in infos],
        },
        status_code=200,
    )


def get_step_preset_v3(request: Request) -> JSONResponse:
    """
    Get a v3 step preset from AWS param store based on step and preset name.

    Returns
    -------
    JSONResponse
    """
    param_name = get_step_preset_parameter_name(
        version="v3",
        step=request.path_params.get("step"),
        preset=request.path_params.get("preset"),
    )
    param_value = get_parameter_value(param_name)
    return JSONResponse(
        content={
            "message": f"Retrieved parameter for {param_name}",
            "data": param_value,
        },
        status_code=200,
    )


def _not_signed_in() -> JSONResponse:
    """
    Create the response for requests that need a signed in user.

    Returns
    -------
    JSONResponse
    """
    return JSONResponse(
        content={
            "message": "User not authenticated",
            "data": {"error": "User not authenticated"},
        },
        status_code=401,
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
        return _not_signed_in()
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
        await clear_parameters_cache()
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


async def put_step_preset_v3(request: Request) -> JSONResponse:
    """
    Set a v3 step preset in AWS param store based on step and preset name.

    Returns
    -------
    JSONResponse
    """
    user = request.session.get("user")
    if not user:
        return _not_signed_in()
    step = request.path_params.get("step")
    preset = request.path_params.get("preset")
    param_value = await request.json()
    errors = []
    if step not in TasksV3.model_fields:
        errors.append(f"step must be one of {list(TasksV3.model_fields)}")
    if not re.fullmatch(r"[^\s/]+", preset):
        errors.append("preset can't contain spaces or slashes")
    if not isinstance(param_value, dict) or "step_preset" in param_value:
        errors.append("The step preset must be a json object that doesn't set step_preset")
    if errors:
        return JSONResponse(
            content={"message": "Invalid parameter", "data": {"errors": errors}},
            status_code=400,
        )
    param_name = get_step_preset_parameter_name(version="v3", step=step, preset=preset)
    logging.info(f"Received request from {user} to set parameter {param_name}")
    logging.info(f"Setting parameter {param_name} to {param_value}")
    result = await asyncio.to_thread(
        put_parameter_value, param_name=param_name, param_value=param_value
    )
    logging.info(result)
    await clear_parameters_cache()
    return JSONResponse(
        content={"message": f"Set parameter for {param_name}", "data": param_value},
        status_code=200,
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
router.add_api_route(
    "/api/v3/parameters",
    list_parameters_v3,
    methods=["GET"],
    operation_id="list_parameters_v3",
    responses={200: {"model": ParameterListResponse}},
)
router.add_api_route(
    "/api/v3/parameters/job_types/{job_type:str}/tasks/{task_id:str}",
    get_parameter_v3,
    methods=["GET"],
    operation_id="get_parameter_v3",
    responses={200: {"model": ParameterResponse}, 500: _ERRORS[500]},
    openapi_extra={"parameters": _JOB_TYPE_PATH},
)
router.add_api_route(
    "/api/v3/parameters/job_types/{job_type:str}/tasks/{task_id:str}/{modality:str}",
    get_parameter_v3,
    methods=["GET"],
    operation_id="get_modality_parameter_v3",
    responses={200: {"model": ParameterResponse}, 500: _ERRORS[500]},
    openapi_extra={"parameters": _JOB_TYPE_PATH + _MODALITY_PATH},
)
router.add_api_route(
    "/api/v3/step_presets",
    list_step_presets_v3,
    methods=["GET"],
    operation_id="list_step_presets_v3",
    responses={200: {"model": StepPresetListResponse}},
)
router.add_api_route(
    "/api/v3/step_presets/{step:str}/{preset:str}",
    get_step_preset_v3,
    methods=["GET"],
    operation_id="get_step_preset_v3",
    responses={200: {"model": ParameterResponse}, 500: _ERRORS[500]},
    openapi_extra={"parameters": [_param("step", "path", _STR), _param("preset", "path", _STR)]},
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
router.add_api_route(
    "/api/v3/step_presets/{step:str}/{preset:str}",
    put_step_preset_v3,
    methods=["PUT"],
    operation_id="put_step_preset_v3",
    responses={200: {"model": ParameterResponse}, **_PUT_ERRORS},
    openapi_extra={"parameters": [_param("step", "path", _STR), _param("preset", "path", _STR)]}
    | _json_body({"type": "object", "additionalProperties": True}),
)
