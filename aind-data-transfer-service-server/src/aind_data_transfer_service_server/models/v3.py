"""Request models for jobs run by the transform_and_upload_v3 DAG."""

from typing import Dict, List, Literal, Optional, Set

from aind_data_schema_models.modalities import Modality
from pydantic import (
    BaseModel,
    ConfigDict,
    EmailStr,
    Field,
    ValidationInfo,
    field_validator,
    model_validator,
)

from aind_data_transfer_service_server.models.core import Task

EmailNotificationType = Literal["begin", "end", "fail", "retry", "all"]


class TaskV3(Task):
    """Settings for one step of a v3 job. Unset fields come from the presets."""

    model_config = ConfigDict(extra="forbid")

    # Optional so it's only sent when set, and a preset's skip_task isn't overridden
    skip_task: Optional[bool] = Field(default=None, description="Skip running this step.")
    step_preset: Optional[str] = Field(
        default=None,
        description=(
            "Step preset to use as the base settings for this step, instead of the job type preset."
        ),
    )


class FanOutTaskV3(BaseModel):
    """
    Settings for a step that runs once for each modality.

    Settings for a modality go under its abbreviation, for example
    {"modalities": ["ecephys"], "ecephys": {"step_preset": "..."}}.
    """

    model_config = ConfigDict(extra="allow")
    __pydantic_extra__: Dict[str, TaskV3] = Field(init=False)

    skip_task: Optional[bool] = Field(
        default=None, description="Skip this step for every modality."
    )
    modalities: List[str] = Field(
        ..., min_length=1, description="Modality abbreviations to run this step for."
    )

    @field_validator("modalities", mode="after")
    def validate_modalities(cls, v: List[str]) -> List[str]:
        """
        Validate that the modalities are unique modality abbreviations.

        Parameters
        ----------
        v : List[str]

        Returns
        -------
        List[str]

        Raises
        ------
        ValueError
          If a modality isn't a modality abbreviation or is listed twice.
        """
        for modality in v:
            if modality not in Modality.abbreviation_map:
                raise ValueError(f"{modality} is not a valid modality abbreviation.")
        if len(set(v)) != len(v):
            raise ValueError("modalities can't have duplicates.")
        return v

    @model_validator(mode="after")
    def validate_modality_settings(self) -> "FanOutTaskV3":
        """
        Validate that settings are only given for listed modalities.

        Returns
        -------
        FanOutTaskV3

        Raises
        ------
        ValueError
          If settings are given for a modality that isn't listed.
        """
        for key in self.__pydantic_extra__:
            if key not in self.modalities:
                raise ValueError(f"Settings for {key} were given, but {key} isn't in modalities.")
        return self


class TasksV3(BaseModel):
    """Settings for each step. Steps that aren't set use the presets."""

    model_config = ConfigDict(extra="forbid")

    create_staging_folder: Optional[TaskV3] = None
    gather_metadata: Optional[TaskV3] = None
    preprocessing: Optional[TaskV3] = None
    sanity_check: Optional[TaskV3] = None
    processing: FanOutTaskV3
    post_processing: Optional[TaskV3] = None
    upload: Optional[TaskV3] = None
    post_upload: Optional[TaskV3] = None
    trigger_pipelines: FanOutTaskV3
    cleanup: Optional[TaskV3] = None

    @model_validator(mode="after")
    def validate_step_presets(self, info: ValidationInfo) -> "TasksV3":
        """
        Validate step_preset names against the step presets in the context.

        Parameters
        ----------
        info : ValidationInfo

        Returns
        -------
        TasksV3

        Raises
        ------
        ValueError
          If a step_preset isn't one of the presets for its step.
        """
        step_presets = (info.context or dict()).get("step_presets")
        if step_presets is None:
            return self
        for step in type(self).model_fields:
            value = getattr(self, step)
            if value is None:
                continue
            tasks = (
                value.__pydantic_extra__.values() if isinstance(value, FanOutTaskV3) else [value]
            )
            valid = sorted(step_presets.get(step, []))
            for task in tasks:
                if task.step_preset is not None and task.step_preset not in valid:
                    raise ValueError(
                        f"{task.step_preset} is not a step preset for {step}. "
                        f"Must be one of {valid}"
                    )
        return self


class UploadJobConfigsV3(BaseModel):
    """Configuration for one v3 upload job."""

    model_config = ConfigDict(extra="forbid")

    job_type: str = Field(
        ...,
        description=(
            "Job type whose presets fill in the step settings that aren't set. "
            "Use custom to skip the job type presets."
        ),
    )
    data_root: str = Field(
        ...,
        min_length=1,
        description="Folder with the data to upload. Only one job can run for a folder at a time.",
    )
    s3_bucket: Literal["private", "open", "default"] = Field(
        default="default", description="Bucket to upload the data to."
    )
    user_email: Optional[EmailStr] = Field(
        default=None, description="Email address for notifications about this job."
    )
    email_notification_types: Optional[Set[EmailNotificationType]] = Field(
        default=None, description="Job statuses to send emails about."
    )
    tasks: TasksV3

    @field_validator("job_type", mode="after")
    def validate_job_type(cls, v: str, info: ValidationInfo) -> str:
        """
        Validate job_type against the job types in the context.

        Parameters
        ----------
        v : str
        info : ValidationInfo

        Returns
        -------
        str

        Raises
        ------
        ValueError
          If job_type isn't custom or one of the job types in the context.
        """
        job_types = (info.context or dict()).get("job_types")
        if job_types is not None and v != "custom" and v not in job_types:
            raise ValueError(f"{v} must be custom or one of {sorted(job_types)}")
        return v


class SubmitJobRequestV3(BaseModel):
    """Request to run one or more jobs with the transform_and_upload_v3 DAG."""

    model_config = ConfigDict(extra="forbid")

    dag_id: Literal["transform_and_upload_v3"] = "transform_and_upload_v3"
    user_email: Optional[EmailStr] = Field(
        default=None, description="Email address to use if not set in a job."
    )
    email_notification_types: Set[EmailNotificationType] = Field(
        default={"fail"}, description="Job statuses to send emails about, if not set in a job."
    )
    upload_jobs: List[UploadJobConfigsV3] = Field(
        ..., min_length=1, max_length=50, description="Jobs to run. Max of 50 at a time."
    )

    @model_validator(mode="after")
    def propagate_email_settings(self) -> "SubmitJobRequestV3":
        """
        Copy the email settings to jobs that don't set them.

        Returns
        -------
        SubmitJobRequestV3

        Raises
        ------
        ValueError
          If a job has no user_email and the request has none.
        """
        for job in self.upload_jobs:
            if job.user_email is None:
                if self.user_email is None:
                    raise ValueError(
                        f"No user_email set for job {job.data_root}. Set user_email in the "
                        "job or in the request."
                    )
                job.user_email = self.user_email
            if job.email_notification_types is None:
                job.email_notification_types = self.email_notification_types
        return self

    @model_validator(mode="after")
    def check_duplicate_data_roots(self, info: ValidationInfo) -> "SubmitJobRequestV3":
        """
        Validate that each data_root is only in one job.

        If current jobs are given in the context, jobs are also checked against them.

        Parameters
        ----------
        info : ValidationInfo

        Returns
        -------
        SubmitJobRequestV3

        Raises
        ------
        ValueError
          If a data_root is repeated, or already has a queued or running job.
        """
        data_roots = set()
        for job in self.upload_jobs:
            data_root = job.data_root.rstrip("/")
            if data_root in data_roots:
                raise ValueError(f"Duplicate jobs found for {job.data_root}")
            data_roots.add(data_root)
        for current_job in (info.context or dict()).get("current_jobs", list()):
            for job in current_job.get("upload_jobs", [current_job]):
                data_root = job.get("data_root")
                if isinstance(data_root, str) and data_root.rstrip("/") in data_roots:
                    raise ValueError(f"Job is already running/queued for {data_root}")
        return self
