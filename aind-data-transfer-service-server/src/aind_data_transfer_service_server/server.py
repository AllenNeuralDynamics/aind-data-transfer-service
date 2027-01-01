"""Starts and Runs Starlette Service."""

import csv
import io
import json
import logging
import os
import re
from asyncio import Semaphore, gather
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from typing import List, Optional

import boto3
from authlib.integrations.starlette_client import OAuth
from botocore.exceptions import ClientError
from fastapi import APIRouter, FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.openapi.utils import get_openapi
from fastapi.responses import HTMLResponse, JSONResponse, Response, StreamingResponse
from fastapi.templating import Jinja2Templates
from fastapi_cache import FastAPICache
from fastapi_cache.backends.inmemory import InMemoryBackend
from fastapi_cache.backends.redis import RedisBackend
from fastapi_cache.decorator import cache
from httpx import AsyncClient, Timeout
from mypy_boto3_ssm.type_defs import PutParameterResultTypeDef
from openpyxl import load_workbook
from pydantic import BaseModel, ValidationError
from redis.asyncio import from_url  # noqa
from starlette.config import Config
from starlette.middleware.sessions import SessionMiddleware
from starlette.responses import RedirectResponse
from starlette.routing import Route

from aind_data_transfer_service_server import (
    __version__ as aind_data_transfer_service_version,
)
from aind_data_transfer_service_server import __version__ as service_version
from aind_data_transfer_service_server.configs.csv_handler import map_csv_row_to_job
from aind_data_transfer_service_server.configs.job_upload_template import (
    JobUploadTemplate,
)
from aind_data_transfer_service_server.log_handler import (
    EventType,
    log_submit_job_request,
)
from aind_data_transfer_service_server.models.api import (
    CancelJobRequest,
    CancelJobResponse,
    ErrorResponse,
    JobStatusListResponse,
    JobTasksListResponse,
    ParameterListResponse,
    ParameterResponse,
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
    AirflowDagRunsResponse,
    AirflowTaskInstanceLogsRequestParameters,
    AirflowTaskInstancesRequestParameters,
    AirflowTaskInstancesResponse,
    JobParamInfo,
    JobStatus,
    JobTasks,
)

_XLSX_MEDIA_TYPE = "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"

template_directory = os.path.abspath(os.path.join(os.path.dirname(__file__), "templates"))
templates = Jinja2Templates(directory=template_directory)

# TODO: Add server configs model
# JOB_STATUS_LIST_SEMAPHORE
# VALIDATE_AIRFLOW_SEMAPHORE
# REDIS_URL
# AIND_METADATA_SERVICE_PROJECT_NAMES_URL
# AIND_AIRFLOW_SERVICE_URL
# AIND_AIRFLOW_SERVICE_JOBS_URL
# AIND_AIRFLOW_SERVICE_PASSWORD
# AIND_AIRFLOW_SERVICE_USER
# ENV_NAME
# LOG_LEVEL

project_names_url = os.getenv("AIND_METADATA_SERVICE_PROJECT_NAMES_URL")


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


async def get_project_names() -> List[str]:
    """
    Get a list of project_names.

    Returns
    -------
    List[str]
    """
    # TODO: Cache response for 5 minutes
    async with AsyncClient() as async_client:
        response = await async_client.get(project_names_url)
        response.raise_for_status()
        project_names = response.json()["data"]
    return project_names


def set_oauth() -> OAuth:
    """
    Set up OAuth for the service.

    Returns
    -------
    OAuth
    """
    secrets_client = boto3.client("secretsmanager")
    secret_response = secrets_client.get_secret_value(SecretId=os.getenv("AIND_SSO_SECRET_NAME"))
    secret_value = json.loads(secret_response["SecretString"])
    for secrets in secret_value:
        os.environ[secrets] = secret_value[secrets]
    config = Config()
    oauth = OAuth(config)
    oauth.register(
        name="azure",
        client_id=config("CLIENT_ID"),
        client_secret=config("CLIENT_SECRET"),
        server_metadata_url=config("AUTHORITY"),
        client_kwargs={"scope": "openid email profile"},
    )
    return oauth


def get_job_types(version: Optional[str] = None) -> List[str]:
    """
    Get a list of job_types.

    Parameters
    ----------
    version : Optional[str]

    Returns
    -------
    List[str]
    """
    params = get_parameter_infos(version)
    job_types = list(set([p.job_type for p in params]))
    return job_types


def get_parameter_infos(version: Optional[str] = None) -> List[JobParamInfo]:
    """
    Get a list of job_type parameters.

    Parameters
    ----------
    version : Optional[str]

    Returns
    -------
    List[JobParamInfo]
    """
    ssm_client = boto3.client("ssm")
    paginator = ssm_client.get_paginator("describe_parameters")
    params_iterator = paginator.paginate(
        ParameterFilters=[
            {
                "Key": "Path",
                "Option": "Recursive",
                "Values": [JobParamInfo.get_parameter_prefix(version)],
            }
        ]
    )
    params = []
    param_regex = JobParamInfo.get_parameter_regex(version)
    for page in params_iterator:
        for param in page["Parameters"]:
            if match := re.match(param_regex, param.get("Name")):
                param_info = JobParamInfo.from_aws_describe_parameter(
                    parameter=param,
                    job_type=match.group("job_type"),
                    task_id=match.group("task_id"),
                    modality=match.group("modality"),
                    version=version,
                )
                params.append(param_info)
            else:
                logging.info(f"Ignoring {param.get('Name')}")
    return params


def get_parameter_value(param_name: str) -> dict:
    """
    Get a parameter value from AWS param store based on parameter name.

    Parameters
    ----------
    param_name : str

    Returns
    -------
    dict
    """
    ssm_client = boto3.client("ssm")
    param_response = ssm_client.get_parameter(Name=param_name, WithDecryption=True)
    param_value = json.loads(param_response["Parameter"]["Value"])
    return param_value


def put_parameter_value(param_name: str, param_value: dict) -> PutParameterResultTypeDef:
    """
    Set a parameter value in AWS param store based on parameter name.

    Parameters
    ----------
    param_name : str
    param_value : dict

    Returns
    -------
    PutParameterResultTypeDef
    """
    param_value_str = json.dumps(param_value)
    ssm_client = boto3.client("ssm")
    result = ssm_client.put_parameter(
        Name=param_name,
        Value=param_value_str,
        Type="String",
        Overwrite=True,
    )
    return result


@cache(15)
async def get_airflow_jobs(
    dag_ids: list[str],
    page_limit: int,
    page_offset: int,
    states: Optional[list[str]],
    execution_date_gte: Optional[str],
    execution_date_lte: Optional[str],
    order_by: str,
    get_confs: bool,
) -> tuple[int, List[dict]]:
    """
    Get Airflow jobs using input query params.

    If get_confs is true, only the job conf dictionaries are returned.

    Parameters
    ----------
    dag_ids : list[str]
    page_limit : int
    page_offset : int
    states : Optional[list[str]]
    execution_date_gte : Optional[str]
    execution_date_lte : Optional[str]
    order_by : str
    get_confs : bool

    Returns
    -------
    tuple[int, List[dict]]
      The total number of entries and the list of jobs.
    """
    logging.info("Fetching data from airflow server...")

    async def fetch_jobs(
        client: AsyncClient, url: str, request_body: dict
    ) -> tuple[int, List[dict]]:
        """
        Fetch jobs using httpx async client.

        Parameters
        ----------
        client : AsyncClient
        url : str
        request_body : dict

        Returns
        -------
        tuple[int, List[dict]]
        """
        response = await client.post(url, json=request_body, timeout=120)
        response.raise_for_status()
        response_jobs = response.json()
        dag_runs = AirflowDagRunsResponse.model_validate_json(json.dumps(response_jobs))
        if get_confs:
            jobs_list_x = [d.conf for d in dag_runs.dag_runs if d.conf]
        else:
            jobs_list_x = [
                JobStatus.from_airflow_dag_run(d).model_dump(mode="json") for d in dag_runs.dag_runs
            ]
        total_entries_x = dag_runs.total_entries
        return (total_entries_x, jobs_list_x)

    airflow_url = os.getenv("AIND_AIRFLOW_SERVICE_JOBS_URL", "").strip("/")
    airflow_url = f"{airflow_url}/~/dagRuns/list"
    params = AirflowDagRunsRequestParameters(
        dag_ids=dag_ids,
        page_limit=page_limit,
        page_offset=page_offset,
        states=states,
        execution_date_gte=execution_date_gte,
        execution_date_lte=execution_date_lte,
        order_by=order_by,
    )
    params_dict = json.loads(params.model_dump_json(exclude_none=True))
    # Send request to Airflow to ListDagRuns
    async with AsyncClient(
        auth=(
            os.getenv("AIND_AIRFLOW_SERVICE_USER"),
            os.getenv("AIND_AIRFLOW_SERVICE_PASSWORD"),
        )
    ) as async_client:
        # Fetch initial jobs
        (total_entries, jobs_list) = await fetch_jobs(
            client=async_client,
            url=airflow_url,
            request_body=params_dict,
        )
        # Fetch remaining jobs concurrently
        tasks = list()
        offset = params_dict["page_offset"] + params_dict["page_limit"]
        while offset < total_entries:
            batch_params = {**params_dict, "page_offset": offset}
            tasks.append(
                fetch_jobs(
                    client=async_client,
                    url=airflow_url,
                    request_body=batch_params,
                )
            )
            offset += params_dict["page_limit"]
        batches = await gather(*tasks)
        for _, jobs_batch in batches:
            jobs_list.extend(jobs_batch)
    return (total_entries, jobs_list)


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
            auth=(
                os.getenv("AIND_AIRFLOW_SERVICE_USER"),
                os.getenv("AIND_AIRFLOW_SERVICE_PASSWORD"),
            ),
            timeout=Timeout(120.0),
        ) as async_client:
            response = await async_client.post(
                url=os.getenv("AIND_AIRFLOW_SERVICE_URL"),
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
        url = os.getenv("AIND_AIRFLOW_SERVICE_JOBS_URL", "").strip("/")
        params = AirflowTaskInstancesRequestParameters.from_query_params(request.query_params)
        params_dict = json.loads(params.model_dump_json())
        async with AsyncClient(
            auth=(
                os.getenv("AIND_AIRFLOW_SERVICE_USER"),
                os.getenv("AIND_AIRFLOW_SERVICE_PASSWORD"),
            )
        ) as async_client:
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
        url = os.getenv("AIND_AIRFLOW_SERVICE_JOBS_URL", "").strip("/")
        params = AirflowTaskInstanceLogsRequestParameters.from_query_params(request.query_params)
        params_dict = json.loads(params.model_dump_json())
        params_full = dict(params)
        async with AsyncClient(
            auth=(
                os.getenv("AIND_AIRFLOW_SERVICE_USER"),
                os.getenv("AIND_AIRFLOW_SERVICE_PASSWORD"),
            )
        ) as async_client:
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
            "project_names_url": project_names_url,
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
    response_tasks = await get_tasks_list(request)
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
    response_tasks = await get_task_logs(request)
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
            "project_names_url": project_names_url,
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
            "project_names_url": os.getenv("AIND_METADATA_SERVICE_PROJECT_NAMES_URL"),
            "default_version": "v2",
            "modalities": JobParamInfo._MODALITIES_LIST,
            "modality_tasks": JobParamInfo._MODALITY_TASKS,
        }),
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
        job_type=job_type, task_id=task_id, modality=modality, version="v2"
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
            job_type=param_info.job_type,
            task_id=param_info.task_id,
            modality=param_info.modality,
            version=param_info.version,
        )
        # update param store
        logging.info(f"Received request from {user} to set parameter {param_name}")
        param_value = await request.json()
        logging.info(f"Setting parameter {param_name} to {param_value}")
        result = put_parameter_value(param_name=param_name, param_value=param_value)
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
                "project_names_url": project_names_url,
            }),
        )
    return RedirectResponse(url="/login")


async def login(request: Request) -> RedirectResponse:
    """
    Redirect to Azure login page.

    Returns
    -------
    RedirectResponse
    """
    if os.getenv("ENV_NAME") == "local":
        request.session["user"] = {"name": "local user"}
        return RedirectResponse(url="/admin")
    oauth = set_oauth()
    redirect_uri = request.url_for("auth")
    response = await oauth.azure.authorize_redirect(request, redirect_uri)
    return response


async def logout(request: Request) -> RedirectResponse:
    """
    Logout user and clear session.

    Returns
    -------
    RedirectResponse
    """
    request.session.pop("user", None)
    return RedirectResponse(url="/")


async def auth(request: Request) -> Response:
    """
    Authenticate user and store user info in session.

    Returns
    -------
    Response
    """  # noqa: DOC501 - the ValueError is caught below
    oauth = set_oauth()
    try:
        token = await oauth.azure.authorize_access_token(request)
        user = token.get("userinfo")
        if not user:
            raise ValueError("User info not found in access token.")
        request.session["user"] = dict(user)
    except Exception as error:
        return JSONResponse(
            content={
                "message": "Error Logging In",
                "data": {"error": f"{error.__class__.__name__}{error.args}"},
            },
            status_code=500,
        )
    return RedirectResponse(url="/admin")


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
        airflow_url = os.getenv("AIND_AIRFLOW_SERVICE_JOBS_URL", "").strip("/")
        cancel_slurm_jobs_DAG_ID = os.getenv(
            "AIND_AIRFLOW_SERVICE_CANCEL_JOBS_DAG_ID", "cancel_slurm_jobs"
        )
        async with AsyncClient(
            auth=(
                os.getenv("AIND_AIRFLOW_SERVICE_USER"),
                os.getenv("AIND_AIRFLOW_SERVICE_PASSWORD"),
            )
        ) as async_client:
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


def _param(name: str, location: str, schema: dict, required: bool = True) -> dict:
    """
    Describe a parameter for the OpenAPI schema.

    Parameters
    ----------
    name : str
    location : str
      Either "path" or "query".
    schema : dict
    required : bool

    Returns
    -------
    dict
    """
    return {"name": name, "in": location, "required": required, "schema": schema}


def _json_body(schema: dict) -> dict:
    """
    Describe a required json request body for the OpenAPI schema.

    Parameters
    ----------
    schema : dict

    Returns
    -------
    dict
    """
    return {"requestBody": {"required": True, "content": {"application/json": {"schema": schema}}}}


def _ref(model: type[BaseModel]) -> dict:
    """
    Point to a model in the OpenAPI schema components.

    Parameters
    ----------
    model : type[BaseModel]

    Returns
    -------
    dict
    """
    return {"$ref": f"#/components/schemas/{model.__name__}"}


# Handlers read the request directly, so their validation and error responses
# stay the same. The schema below describes them for the generated clients.
_STR = {"type": "string"}
_INT = {"type": "integer"}
_JOB_TYPE_PATH = [_param("job_type", "path", _STR), _param("task_id", "path", _STR)]
_MODALITY_PATH = [_param("modality", "path", _STR)]
_VERSION_PATH = [_param("version", "path", _STR)]
_ERRORS = {
    406: {"model": ErrorResponse, "description": "Invalid request"},
    500: {"model": ErrorResponse, "description": "Internal error"},
}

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


# noinspection PyUnresolvedReferences
@asynccontextmanager
async def lifespan(_: FastAPI) -> AsyncIterator[None]:
    """Init cache and add to lifespan of app."""
    app.state.get_job_status_list_semaphore = Semaphore(os.getenv("JOB_STATUS_LIST_SEMAPHORE", 2))
    app.state.validate_airflow_semaphore = Semaphore(os.getenv("VALIDATE_AIRFLOW_SEMAPHORE", 2))
    # TODO: Add check
    if os.getenv("REDIS_URL") is not None:  # pragma: no cover
        redis = from_url(os.getenv("REDIS_URL"))
        FastAPICache.init(RedisBackend(redis), prefix="fastapi-cache")
    else:
        FastAPICache.init(InMemoryBackend(), prefix="fastapi-cache")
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
app.include_router(router)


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
    for model in (SubmitJobRequestV2, CancelJobRequest):
        model_schema = model.model_json_schema(ref_template="#/components/schemas/{model}")
        for name, definition in model_schema.pop("$defs", {}).items():
            components.setdefault(name, definition)
        components[model.__name__] = model_schema
    app.openapi_schema = schema
    return schema


app.openapi = custom_openapi

# noinspection PyTypeChecker
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["GET"],
    allow_headers=["*"],
)
app.add_middleware(SessionMiddleware, secret_key=None)
