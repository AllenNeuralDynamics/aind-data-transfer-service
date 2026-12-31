"""Request and response models that describe the API in the OpenAPI schema."""

from typing import Any, Dict, List

from pydantic import BaseModel, Field

from aind_data_transfer_service_server.models.internal import JobParamInfo, JobStatus, JobTasks


class ErrorResponse(BaseModel):
    """Response returned when a request fails."""

    message: str
    data: Dict[str, Any]


class CancelJobRequest(BaseModel):
    """Request to cancel a job."""

    dag_run_id: str
    dag_id: str
    s3_prefix: str
    partition: str = "aind"


class CancelJobResponse(BaseModel):
    """Response from canceling a job."""

    message: str
    data: Dict[str, Any]


class ValidateCsvData(BaseModel):
    """Jobs parsed from a csv or xlsx file, and any errors."""

    jobs: List[Dict[str, Any]]
    errors: List[str]


class ValidateCsvResponse(BaseModel):
    """Response from validating a csv or xlsx file."""

    message: str
    data: ValidateCsvData


class ValidateJsonData(BaseModel):
    """Submitted and validated job request."""

    version: str
    model_json: Dict[str, Any]
    validated_model_json: Dict[str, Any]


class ValidateJsonResponse(BaseModel):
    """Response from validating a job request."""

    message: str
    data: ValidateJsonData


class SubmitJobsData(BaseModel):
    """Responses from Airflow."""

    responses: List[Dict[str, Any]]
    errors: List[Any]


class SubmitJobsResponse(BaseModel):
    """Response from submitting a job request."""

    message: str
    data: SubmitJobsData


class JobStatusListData(BaseModel):
    """Jobs matching the query parameters."""

    params: Dict[str, Any]
    total_entries: int
    job_status_list: List[JobStatus]


class JobStatusListResponse(BaseModel):
    """Response from listing job statuses."""

    message: str
    data: JobStatusListData


class JobTasksListData(BaseModel):
    """Tasks of a job."""

    params: Dict[str, Any]
    total_entries: int
    job_tasks_list: List[JobTasks]


class JobTasksListResponse(BaseModel):
    """Response from listing the tasks of a job."""

    message: str
    data: JobTasksListData


class TaskLogsData(BaseModel):
    """Logs of a task."""

    params: Dict[str, Any]
    logs: str


class TaskLogsResponse(BaseModel):
    """Response from getting the logs of a task."""

    message: str
    data: TaskLogsData


class ParameterListResponse(BaseModel):
    """Response from listing job type parameters."""

    message: str
    data: List[JobParamInfo]


class ParameterResponse(BaseModel):
    """Response with a job type parameter value."""

    message: str
    data: Dict[str, Any] = Field(..., description="The parameter value")
