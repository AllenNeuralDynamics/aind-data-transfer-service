"""Routes to validate, submit, and monitor jobs."""

import csv
import io
import json
import logging

from fastapi import APIRouter, Request
from fastapi.responses import JSONResponse, Response, StreamingResponse
from httpx import AsyncClient, Timeout
from openpyxl import load_workbook
from pydantic import ValidationError

from aind_data_transfer_service_server import (
    __version__ as aind_data_transfer_service_version,
)
from aind_data_transfer_service_server.airflow import _airflow_auth, get_airflow_jobs
from aind_data_transfer_service_server.configs.csv_handler import map_csv_row_to_job
from aind_data_transfer_service_server.configs.job_upload_template import (
    JobUploadTemplate,
)
from aind_data_transfer_service_server.log_handler import (
    EventType,
    log_submit_job_request,
)
from aind_data_transfer_service_server.metadata_service import get_project_names
from aind_data_transfer_service_server.models.api import (
    CancelJobRequest,
    CancelJobResponse,
    JobStatusListResponse,
    JobTasksListResponse,
    SubmitJobsResponse,
    TaskLogsResponse,
    ValidateCsvResponse,
    ValidateJsonResponse,
)
from aind_data_transfer_service_server.models.core import (
    SubmitJobRequestV2,
    validation_context,
)
from aind_data_transfer_service_server.models.internal import (
    AirflowDagRunsRequestParameters,
    AirflowTaskInstanceLogsRequestParameters,
    AirflowTaskInstancesRequestParameters,
    AirflowTaskInstancesResponse,
    JobTasks,
)
from aind_data_transfer_service_server.openapi import _ERRORS, _INT, _STR, _json_body, _param, _ref
from aind_data_transfer_service_server.parameter_store import get_job_types
from aind_data_transfer_service_server.settings import settings

_XLSX_MEDIA_TYPE = "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"


async def validate_csv(request: Request) -> JSONResponse:
    """
    Validate a csv or xlsx file. Return parsed contents as json.

    Returns
    -------
    JSONResponse
    """
    logging.info("Received request to validate csv")
    async with request.form() as form:
        basic_jobs = []
        errors = []
        if not form["file"].filename.endswith((".csv", ".xlsx")):
            errors.append("Invalid input file type")
        else:
            content = await form["file"].read()
            if form["file"].filename.endswith(".csv"):
                # A few csv files created from excel have extra unicode
                # byte chars. Adding "utf-8-sig" should remove them.
                data = content.decode("utf-8-sig")
            else:
                xlsx_book = load_workbook(io.BytesIO(content), read_only=True)
                xlsx_sheet = xlsx_book.active
                csv_io = io.StringIO()
                csv_writer = csv.writer(csv_io)
                for r in xlsx_sheet.iter_rows(values_only=True):
                    if any(r):
                        csv_writer.writerow(r)
                xlsx_book.close()
                data = csv_io.getvalue()
            csv_reader = csv.DictReader(io.StringIO(data))
            params = AirflowDagRunsRequestParameters(
                dag_ids=["transform_and_upload_v2", "run_list_of_jobs"],
                states=["running", "queued"],
            )
            airflow_semaphore = request.app.state.validate_airflow_semaphore
            async with airflow_semaphore:
                _, current_jobs = await get_airflow_jobs(
                    get_confs=True, **params.model_dump(mode="json")
                )
            context = {
                "job_types": get_job_types("v2"),
                "project_names": await get_project_names(),
                "current_jobs": current_jobs,
            }
            for row in csv_reader:
                if not any(row.values()):
                    continue
                try:
                    with validation_context(context):
                        job = map_csv_row_to_job(row=row)
                    # Construct hpc job setting most of the vars from the env
                    basic_jobs.append(
                        json.loads(
                            job.model_dump_json(
                                round_trip=True,
                                exclude_none=True,
                                warnings=False,
                            )
                        )
                    )
                except ValidationError as e:
                    errors.append(e.json())
                except Exception as e:
                    errors.append(f"{str(e.args)}")
        message = "There were errors" if len(errors) > 0 else "Valid Data"
        status_code = 406 if len(errors) > 0 else 200
        content = {
            "message": message,
            "data": {"jobs": basic_jobs, "errors": errors},
        }
        return JSONResponse(
            content=content,
            status_code=status_code,
        )


async def validate_json_v2(request: Request) -> JSONResponse:
    """
    Validate raw json against data transfer models.

    Returns validated json or errors if request is invalid.

    Returns
    -------
    JSONResponse
    """
    logging.info("Received request to validate json v2")
    content = await request.json()
    try:
        log_submit_job_request(content=content)
        params = AirflowDagRunsRequestParameters(
            dag_ids=["transform_and_upload_v2", "run_list_of_jobs"],
            states=["running", "queued"],
        )
        airflow_semaphore = request.app.state.validate_airflow_semaphore
        async with airflow_semaphore:
            _, current_jobs = await get_airflow_jobs(
                get_confs=True, **params.model_dump(mode="json")
            )
        context = {
            "job_types": get_job_types("v2"),
            "project_names": await get_project_names(),
            "current_jobs": current_jobs,
        }
        with validation_context(context):
            validated_model = SubmitJobRequestV2.model_validate_json(json.dumps(content))
        validated_content = json.loads(
            validated_model.model_dump_json(warnings=False, exclude_none=True)
        )
        logging.info("Valid model detected")
        return JSONResponse(
            status_code=200,
            content={
                "message": "Valid model",
                "data": {
                    "version": aind_data_transfer_service_version,
                    "model_json": content,
                    "validated_model_json": validated_content,
                },
            },
        )
    except ValidationError as e:
        logging.warning(f"There were validation errors processing {content}")
        return JSONResponse(
            status_code=406,
            content={
                "message": "There were validation errors",
                "data": {
                    "version": aind_data_transfer_service_version,
                    "model_json": content,
                    "errors": e.json(),
                },
            },
        )
    except Exception as e:
        logging.exception(e, exc_info=True)
        return JSONResponse(
            status_code=500,
            content={
                "message": "There was an internal server error",
                "data": {
                    "version": aind_data_transfer_service_version,
                    "model_json": content,
                    "errors": str(e.args),
                },
            },
        )


async def submit_jobs_v2(request: Request) -> JSONResponse:
    """
    Post SubmitJobRequestV2 raw json to Airflow to process.

    Returns
    -------
    JSONResponse
    """
    logging.info("Received request to submit jobs v2")
    content = await request.json()
    try:
        log_submit_job_request(content=content, event_type=EventType.STAGE_START)
        params = AirflowDagRunsRequestParameters(
            dag_ids=["transform_and_upload_v2", "run_list_of_jobs"],
            states=["running", "queued"],
        )
        airflow_semaphore = request.app.state.validate_airflow_semaphore
        async with airflow_semaphore:
            _, current_jobs = await get_airflow_jobs(
                get_confs=True, **params.model_dump(mode="json")
            )
        context = {
            "job_types": get_job_types("v2"),
            "project_names": await get_project_names(),
            "current_jobs": current_jobs,
        }
        with validation_context(context):
            model = SubmitJobRequestV2.model_validate_json(json.dumps(content))
        full_content = json.loads(model.model_dump_json(warnings=False, exclude_none=True))
        logging.info(f"Valid request detected. Sending list of jobs. dag_id: {model.dag_id}")
        total_jobs = len(model.upload_jobs)
        for job_index, job in enumerate(model.upload_jobs, 1):
            logging.info(
                f"{job.job_type}, {job.s3_prefix} sending to airflow. {job_index} of {total_jobs}."
            )

        async with AsyncClient(
            auth=_airflow_auth(),
            timeout=Timeout(120.0),
        ) as async_client:
            response = await async_client.post(
                url=settings.aind_airflow_service_url,
                json={"conf": full_content},
            )
        response.raise_for_status()
        status_code = response.status_code
        response_json = response.json()
        log_submit_job_request(content=content, event_type=EventType.STAGE_COMPLETE)
        return JSONResponse(
            status_code=status_code,
            content={
                "message": "Submitted request to airflow",
                "data": {"responses": [response_json], "errors": []},
            },
        )
    except ValidationError as e:
        logging.warning(f"There were validation errors processing {content}")
        log_submit_job_request(content=content, event_type=EventType.STAGE_FAILURE)
        return JSONResponse(
            status_code=406,
            content={
                "message": "There were validation errors",
                "data": {"responses": [], "errors": e.json()},
            },
        )
    except Exception as e:
        logging.exception(e, exc_info=True)
        log_submit_job_request(content=content, event_type=EventType.STAGE_FAILURE)
        return JSONResponse(
            status_code=500,
            content={
                "message": "There was an internal server error",
                "data": {"responses": [], "errors": str(e.args)},
            },
        )


async def get_job_status_list(request: Request) -> JSONResponse:
    """
    Get status of jobs using input query params.

    Returns
    -------
    JSONResponse
    """
    try:
        params = AirflowDagRunsRequestParameters.from_query_params(request.query_params)
        params_dict = json.loads(params.model_dump_json(exclude_none=True))
        airflow_semaphore = request.app.state.get_job_status_list_semaphore
        async with airflow_semaphore:
            total_entries, job_status_list = await get_airflow_jobs(
                get_confs=False, **params.model_dump(mode="json")
            )
        status_code = 200
        message = "Retrieved job status list from airflow"
        data = {
            "params": params_dict,
            "total_entries": total_entries,
            "job_status_list": job_status_list,
        }
    except ValidationError as e:
        logging.warning(f"There was a validation error process job_status list: {e}")
        status_code = 406
        message = "Error validating request parameters"
        data = {"errors": json.loads(e.json())}
    except Exception as e:
        logging.exception(e, exc_info=True)
        status_code = 500
        message = "Unable to retrieve job status list from airflow"
        data = {"errors": [f"{e.__class__.__name__}{e.args}"]}
    return JSONResponse(
        status_code=status_code,
        content={
            "message": message,
            "data": data,
        },
    )


async def get_tasks_list(request: Request) -> JSONResponse:
    """
    Get list of task instances given dag id and job id.

    Returns
    -------
    JSONResponse
    """
    try:
        url = settings.aind_airflow_service_jobs_url.strip("/")
        params = AirflowTaskInstancesRequestParameters.from_query_params(request.query_params)
        params_dict = json.loads(params.model_dump_json())
        async with AsyncClient(auth=_airflow_auth()) as async_client:
            response_tasks = await async_client.get(
                url=(f"{url}/{params.dag_id}/dagRuns/{params.dag_run_id}/taskInstances"),
            )
            status_code = response_tasks.status_code
            response_json = response_tasks.json()
        if status_code == 200:
            task_instances = AirflowTaskInstancesResponse.model_validate_json(
                json.dumps(response_json)
            )
            job_tasks_list = sorted(
                [JobTasks.from_airflow_task_instance(t) for t in task_instances.task_instances],
                key=lambda t: (t.priority_weight, t.map_index),
            )
            message = "Retrieved job tasks list from airflow"
            data = {
                "params": params_dict,
                "total_entries": task_instances.total_entries,
                "job_tasks_list": [json.loads(t.model_dump_json()) for t in job_tasks_list],
            }
        else:
            message = "Error retrieving job tasks list from airflow"
            data = {
                "params": params_dict,
                "errors": [response_json],
            }
    except ValidationError as e:
        logging.warning(f"There was a validation error process task_list: {e}")
        status_code = 406
        message = "Error validating request parameters"
        data = {"errors": json.loads(e.json())}
    except Exception as e:
        logging.exception(e, exc_info=True)
        status_code = 500
        message = "Unable to retrieve job tasks list from airflow"
        data = {"errors": [f"{e.__class__.__name__}{e.args}"]}
    return JSONResponse(
        status_code=status_code,
        content={
            "message": message,
            "data": data,
        },
    )


async def get_task_logs(request: Request) -> JSONResponse:
    """
    Get task logs given dag id, job id, task id, and task try number.

    Returns
    -------
    JSONResponse
    """
    try:
        url = settings.aind_airflow_service_jobs_url.strip("/")
        params = AirflowTaskInstanceLogsRequestParameters.from_query_params(request.query_params)
        params_dict = json.loads(params.model_dump_json())
        params_full = dict(params)
        async with AsyncClient(auth=_airflow_auth()) as async_client:
            response_logs = await async_client.get(
                url=(
                    f"{url}/{params.dag_id}/dagRuns/{params.dag_run_id}"
                    f"/taskInstances/{params.task_id}/logs/{params.try_number}"
                ),
                params=params_dict,
            )
            status_code = response_logs.status_code
            if status_code == 200:
                message = "Retrieved task logs from airflow"
                data = {"params": params_full, "logs": response_logs.text}
            else:
                message = "Error retrieving task logs from airflow"
                data = {
                    "params": params_full,
                    "errors": [response_logs.json()],
                }
    except ValidationError as e:
        logging.warning(f"Error validating request parameters: {e}")
        status_code = 406
        message = "Error validating request parameters"
        data = {"errors": json.loads(e.json())}
    except Exception as e:
        logging.exception(e, exc_info=True)
        status_code = 500
        message = "Unable to retrieve task logs from airflow"
        data = {"errors": [f"{e.__class__.__name__}{e.args}"]}
    return JSONResponse(
        status_code=status_code,
        content={
            "message": message,
            "data": data,
        },
    )


async def download_job_template(_: Request) -> Response:
    """
    Get job template as xlsx filestream for download.

    Returns
    -------
    Response
    """
    try:
        xl_io = JobUploadTemplate.create_excel_sheet_filestream()
        return StreamingResponse(
            io.BytesIO(xl_io.getvalue()),
            media_type=_XLSX_MEDIA_TYPE,
            headers={
                "Content-Disposition": (f"attachment; filename={JobUploadTemplate.FILE_NAME}")
            },
            status_code=200,
        )
    except Exception as e:
        logging.exception(e, exc_info=True)
        return JSONResponse(
            content={
                "message": "Error creating job template",
                "data": {"error": f"{e.__class__.__name__}{e.args}"},
            },
            status_code=500,
        )


async def cancel_job(request: Request) -> JSONResponse:
    """
    Cancel a running job.

    Returns
    -------
    JSONResponse
    """
    request_json = await request.json()
    logging.info(f"Received request to cancel job: {request_json}")
    try:
        dag_run_id = request_json["dag_run_id"]
        dag_id = request_json["dag_id"]
        s3_prefix = request_json["s3_prefix"]
        partition = request_json.get("partition", "aind")
        airflow_url = settings.aind_airflow_service_jobs_url.strip("/")
        cancel_slurm_jobs_DAG_ID = settings.aind_airflow_service_cancel_jobs_dag_id
        async with AsyncClient(auth=_airflow_auth()) as async_client:
            cancel_dag_url = f"{airflow_url}/{dag_id}/dagRuns/{dag_run_id}"
            cancel_dag_response = await async_client.patch(
                url=cancel_dag_url, json={"state": "failed"}
            )
            cancel_dag_response.raise_for_status()
            cancel_slurm_jobs_url = f"{airflow_url}/{cancel_slurm_jobs_DAG_ID}/dagRuns"
            cancel_slurm_jobs_response = await async_client.post(
                url=cancel_slurm_jobs_url,
                json={
                    "conf": {
                        "dag_run_id": dag_run_id,
                        "s3_prefix": s3_prefix,
                        "partition": partition,
                    }
                },
            )
            cancel_slurm_jobs_response.raise_for_status()
            return JSONResponse(
                content={
                    "message": "Success",
                    "data": dict(),
                },
                status_code=200,
            )
    except Exception as e:
        logging.exception(e, exc_info=True)
        return JSONResponse(
            content={
                "message": "Error canceling job.",
                "data": {"error": str(e)},
            },
            status_code=500,
        )


router = APIRouter()
router.add_api_route(
    "/api/v1/get_job_status_list",
    get_job_status_list,
    methods=["GET"],
    operation_id="get_job_status_list",
    responses={200: {"model": JobStatusListResponse}, **_ERRORS},
    openapi_extra={
        "parameters": [
            _param("page_limit", "query", _INT, required=False),
            _param("page_offset", "query", _INT, required=False),
            _param("states", "query", _STR, required=False)
            | {"description": "Python list literal, for example ['running', 'queued']"},
            _param("execution_date_gte", "query", _STR, required=False),
            _param("execution_date_lte", "query", _STR, required=False),
            _param("order_by", "query", _STR, required=False),
        ]
    },
)
router.add_api_route(
    "/api/v1/get_tasks_list",
    get_tasks_list,
    methods=["GET"],
    operation_id="get_tasks_list",
    responses={200: {"model": JobTasksListResponse}, **_ERRORS},
    openapi_extra={
        "parameters": [_param("dag_id", "query", _STR), _param("dag_run_id", "query", _STR)]
    },
)
router.add_api_route(
    "/api/v1/get_task_logs",
    get_task_logs,
    methods=["GET"],
    operation_id="get_task_logs",
    responses={200: {"model": TaskLogsResponse}, **_ERRORS},
    openapi_extra={
        "parameters": [
            _param("dag_id", "query", _STR),
            _param("dag_run_id", "query", _STR),
            _param("task_id", "query", _STR),
            _param("try_number", "query", _INT),
            _param("map_index", "query", _INT),
            _param("full_content", "query", {"type": "boolean"}, required=False),
        ]
    },
)
router.add_api_route(
    "/api/v2/validate_csv",
    validate_csv,
    methods=["POST"],
    operation_id="validate_csv",
    responses={
        200: {"model": ValidateCsvResponse},
        406: {"model": ValidateCsvResponse, "description": "Invalid file"},
    },
    openapi_extra={
        "requestBody": {
            "required": True,
            "content": {
                "multipart/form-data": {
                    "schema": {
                        "type": "object",
                        "properties": {"file": {"type": "string", "format": "binary"}},
                        "required": ["file"],
                    }
                }
            },
        }
    },
)
router.add_api_route(
    "/api/v2/validate_json",
    validate_json_v2,
    methods=["POST"],
    operation_id="validate_json",
    responses={200: {"model": ValidateJsonResponse}, **_ERRORS},
    openapi_extra=_json_body(_ref(SubmitJobRequestV2)),
)
router.add_api_route(
    "/api/v2/submit_jobs",
    submit_jobs_v2,
    methods=["POST"],
    operation_id="submit_jobs",
    responses={200: {"model": SubmitJobsResponse}, **_ERRORS},
    openapi_extra=_json_body(_ref(SubmitJobRequestV2)),
)
router.add_api_route(
    "/api/v2/cancel_job",
    cancel_job,
    methods=["POST"],
    operation_id="cancel_job",
    responses={200: {"model": CancelJobResponse}, 500: _ERRORS[500]},
    openapi_extra=_json_body(_ref(CancelJobRequest)),
)


router.add_api_route(
    "/api/job_upload_template",
    download_job_template,
    methods=["GET"],
    operation_id="get_job_upload_template",
    response_class=StreamingResponse,
    responses={
        200: {
            "description": "The job template as an xlsx file",
            "content": {_XLSX_MEDIA_TYPE: {"schema": {"type": "string", "format": "binary"}}},
        },
        500: _ERRORS[500],
    },
)
