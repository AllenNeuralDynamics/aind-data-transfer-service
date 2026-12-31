"""Core models for using V2 of aind-data-transfer-service."""

import json
from contextlib import contextmanager
from contextvars import ContextVar
from datetime import datetime
from typing import Any, Dict, Iterator, List, Literal, Optional, Set, Union

from aind_data_schema_models.data_name_patterns import build_data_name
from aind_data_schema_models.modalities import Modality
from pydantic import (
    BaseModel,
    ConfigDict,
    EmailStr,
    Field,
    ValidationInfo,
    computed_field,
    field_validator,
    model_validator,
)
from pydantic_settings import BaseSettings

from aind_data_transfer_service_server.configs.platforms_v1 import Platform

_validation_context: ContextVar[Union[Dict[str, Any], None]] = ContextVar(
    "_validation_context", default=None
)


@contextmanager
def validation_context(context: Union[Dict[str, Any], None]) -> Iterator[None]:
    """
    Set a validation context for the models.

    Following guide in:
    https://docs.pydantic.dev/latest/concepts/validators/#validation-context

    Parameters
    ----------
    context : Union[Dict[str, Any], None]

    Yields
    ------
    None

    """
    token = _validation_context.set(context)
    try:
        yield
    finally:
        _validation_context.reset(token)


class Task(BaseModel):
    """Configuration for a task run during a data transfer upload job."""

    skip_task: bool = Field(
        default=False,
        description=("Skip running this task. If true, only task_id and skip_step are required."),
        title="Skip Step",
    )
    image: Optional[str] = Field(
        default=None, description="Name of docker image to run", title="Image"
    )
    image_version: Optional[str] = Field(
        default=None,
        description="Version of docker image to run",
        title="Image Version",
    )
    image_resources: Optional[Dict[str, Any]] = Field(
        default=None,
        description="Slurm environment. Must be json serializable.",
        title="Image Resources",
    )
    job_settings: Optional[Dict[str, Any]] = Field(
        default=None,
        description="Settings for the job.",
        title="Job Settings",
    )
    command_script: Optional[str] = Field(
        default=None,
        description=(
            """
            Command script to run. A few strings may be replaced:
            %JOB_SETTINGS: This will be replaced with json.dumps(job_settings)
            %OUTPUT_LOCATION: Output location such as a local directory
            %S3_LOCATION: Location of S3 where to upload data to
            %INPUT_SOURCE: If a job requires a dynamic input source,
             then this may be replaced.
            %IMAGE: The containerized image.
            %IMAGE_VERSION: The image version.
            %ENV_FILE: An environment file location, such as aws configs.
            """
        ),
    )

    @field_validator(
        "image_resources",
        "job_settings",
        mode="after",
    )
    def validate_json_serializable(
        cls, v: Optional[Dict[str, Any]], info: ValidationInfo
    ) -> Optional[Dict[str, Any]]:
        """
        Validate that fields are json serializable.

        Parameters
        ----------
        v : Optional[Dict[str, Any]]
        info : ValidationInfo

        Returns
        -------
        Optional[Dict[str, Any]]

        Raises
        ------
        ValueError
          If the field can't be serialized to json.
        """
        if v is not None:
            try:
                json.dumps(v)
            except Exception as e:
                raise ValueError(
                    f"{info.field_name} must be json serializable! If "
                    f"converting from a Pydantic model, please use "
                    f'model.model_dump(mode="json"). {e}'
                )
        return v


class UploadJobConfigsV2(BaseSettings):
    """Configuration for a data transfer upload job."""

    # noinspection PyMissingConstructor
    def __init__(self, /, **data: Any) -> None:  # noqa: ANN401 - pydantic init signature
        """Add context manager to init for validating fields."""
        self.__pydantic_validator__.validate_python(
            data,
            self_instance=self,
            context=_validation_context.get(),
        )

    model_config = ConfigDict(use_enum_values=True, extra="ignore")

    job_type: str = Field(
        ...,
        description=(
            "Job type for the upload job. Tasks will be run based on the "
            "job_type unless otherwise specified in task_overrides."
        ),
        title="Job Type",
    )

    user_email: Optional[EmailStr] = Field(
        default=None,
        description=(
            "Email address to receive job status notifications. "
            "If not set, will use email from SubmitJobRequestV2."
        ),
    )
    email_notification_types: Optional[Set[Literal["begin", "end", "fail", "retry", "all"]]] = (
        Field(
            default=None,
            description=("Types of job statuses to receive email notifications about"),
        )
    )
    s3_bucket: Literal["private", "open", "default"] = Field(
        default="default",
        description=(
            "Bucket where data will be uploaded. If not provided, will upload to default bucket."
        ),
        title="S3 Bucket",
    )

    project_name: Optional[str] = Field(
        default=None, description="Name of project", title="Project Name"
    )
    platform: Optional[Platform.ONE_OF] = Field(
        default=None,
        title="Platform",
        description=(
            "Legacy field required for aind-data-schema v1. Will be removed in future versions."
        ),
    )
    modalities: List[Modality.ONE_OF] = Field(
        ...,
        description="Data collection modalities",
        title="Modalities",
        min_length=1,
    )
    subject_id: str = Field(..., description="Subject ID", title="Subject ID")
    acq_datetime: datetime = Field(
        ...,
        description="Datetime data was acquired",
        title="Acquisition Datetime",
    )
    tasks: Dict[str, Union[Task, Dict[str, Task]]] = Field(
        ...,
        description=(
            "Dictionary of tasks to run with custom settings. The key must be "
            "the task_id and the value must be the task or list of tasks."
        ),
        title="Tasks",
    )

    @computed_field
    def s3_prefix(self) -> str:
        """
        Construct s3_prefix from configs.

        Returns
        -------
        str
        """
        if self.platform is not None:
            label = f"{self.platform.abbreviation}_{self.subject_id}"
        else:
            label = self.subject_id
        return build_data_name(
            label=label,
            creation_datetime=self.acq_datetime,
        )

    @field_validator("platform", mode="before")
    def validate_platform(cls, v: Any) -> Any:  # noqa: ANN401 - raw input before validation
        """
        Convert an aind-data-schema-models platform to a dict.

        For backwards compatibility, allow a user to input an
        aind-data-schema-model platform and then convert it.

        Parameters
        ----------
        v : Any
          Raw input for the platform field.

        Returns
        -------
        Any
        """
        if type(v).__module__ == "aind_data_schema_models.platforms":
            return v.model_dump()
        else:
            return v

    @field_validator("job_type", "project_name", mode="before")
    def validate_with_context(cls, v: str, info: ValidationInfo) -> str:
        """
        Validate certain fields against a list in the context.

        If a list of accepted values is provided in a context manager, then it
        will validate against the list. Otherwise, it won't raise any
        validation error.

        Parameters
        ----------
        v : str
          Value input into the field.
        info : ValidationInfo

        Returns
        -------
        str

        Raises
        ------
        ValueError
          If the value isn't in the list from the context.
        """
        if v is None:
            # An omitted optional field has nothing to check
            return v
        valid_list = (info.context or dict()).get(f"{info.field_name}s")
        if valid_list is not None and v not in valid_list:
            raise ValueError(f"{v} must be one of {valid_list}")
        else:
            return v

    @field_validator("tasks", mode="after")
    def validate_tasks(
        cls, v: Dict[str, Union[Task, Dict[str, Task]]]
    ) -> Dict[str, Union[Task, Dict[str, Task]]]:
        """
        Validate that modality-specific tasks are keyed by modality abbreviations.

        Parameters
        ----------
        v : Dict[str, Union[Task, Dict[str, Task]]]

        Returns
        -------
        Dict[str, Union[Task, Dict[str, Task]]]

        Raises
        ------
        ValueError
          If a modality task isn't keyed by valid modality abbreviations.
        """
        modality_tasks = [
            "modality_transformation_settings",
            "codeocean_pipeline_settings",
        ]
        for task_id, task_value in v.items():
            if task_id in modality_tasks:
                if isinstance(task_value, Task) and task_value.skip_task:
                    continue
                if not isinstance(task_value, dict):
                    raise ValueError(
                        f"{task_id} must be a dictionary of modality abbreviations to Task objects."
                    )
                for modality_key in task_value.keys():
                    if modality_key not in Modality.abbreviation_map:
                        raise ValueError(
                            f'Key {modality_key} in tasks["{task_id}"] is not '
                            f"a valid modality abbreviation."
                        )
        return v


class SubmitJobRequestV2(BaseSettings):
    """
    Main request that will be sent to the backend.

    Bundles jobs into a list and allows a user to add an email address to
    receive notifications.
    """

    # noinspection PyMissingConstructor
    def __init__(self, /, **data: Any) -> None:  # noqa: ANN401 - pydantic init signature
        """Add context manager to init for validating upload_jobs."""
        self.__pydantic_validator__.validate_python(
            data,
            self_instance=self,
            context=_validation_context.get(),
        )

    model_config = ConfigDict(use_enum_values=True, extra="ignore")

    dag_id: Literal["transform_and_upload_v2"] = "transform_and_upload_v2"
    user_email: Optional[EmailStr] = Field(
        default=None,
        description=("Email address to use if not set in individual job configs"),
    )
    email_notification_types: Set[Literal["begin", "end", "fail", "retry", "all"]] = Field(
        default={"fail"},
        description=("Types of job statuses to receive email notifications about"),
    )
    upload_jobs: List[UploadJobConfigsV2] = Field(
        ...,
        description="List of upload jobs to process. Max of 50 at a time.",
        min_length=1,
        max_length=50,
    )

    @model_validator(mode="after")
    def propagate_email_settings(self) -> "SubmitJobRequestV2":
        """
        Propagate email settings from global to individual jobs.

        Returns
        -------
        SubmitJobRequestV2

        Raises
        ------
        ValueError
          If a job has no user_email and no global user_email is set.
        """
        global_email_user = self.user_email
        global_email_notification_types = self.email_notification_types
        for upload_job in self.upload_jobs:
            if upload_job.user_email is None and global_email_user is None:
                raise ValueError(
                    f"No user_email set for job {upload_job.s3_prefix}. "
                    "Either set user_email in the job config or in the "
                    "SubmitJobRequestV2."
                )
            elif upload_job.user_email is None:
                upload_job.user_email = global_email_user
            if upload_job.email_notification_types is None:
                upload_job.email_notification_types = global_email_notification_types
        return self

    @model_validator(mode="after")
    def check_duplicate_upload_jobs(self, info: ValidationInfo) -> "SubmitJobRequestV2":
        """
        Validate that there are no duplicate upload jobs.

        If a list of current jobs is provided in a context manager, jobs are
        also checked against the list.

        Parameters
        ----------
        info : ValidationInfo

        Returns
        -------
        SubmitJobRequestV2

        Raises
        ------
        ValueError
          If there are duplicate jobs or a job is already running or queued.
        """
        jobs_map = dict()
        # check jobs with the same s3_prefix
        for job in self.upload_jobs:
            prefix = job.s3_prefix
            job_json = json.dumps(job.model_dump(mode="json", exclude_none=True), sort_keys=True)
            jobs_map.setdefault(prefix, set())
            if job_json in jobs_map[prefix]:
                raise ValueError(f"Duplicate jobs found for {prefix}")
            jobs_map[prefix].add(job_json)
        # check against any jobs in the context
        current_jobs = (info.context or dict()).get("current_jobs", list())
        for job in current_jobs:
            jobs_to_check = job.get("upload_jobs", [job])
            for j in jobs_to_check:
                prefix = j.get("s3_prefix")
                if (
                    prefix is not None
                    and prefix in jobs_map
                    and json.dumps(j, sort_keys=True) in jobs_map[prefix]
                ):
                    raise ValueError(f"Job is already running/queued for {prefix}")
        return self
