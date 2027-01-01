"""Settings for the service."""

from typing import Optional

from aind_settings_utils.aws import SecretsManagerBaseSettings
from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class LoggingSettings(BaseSettings):
    """Logging settings, read from env vars when the package is imported."""

    model_config = SettingsConfigDict(extra="ignore")

    logging_config_file: str = Field(
        default="log_config.yaml", description="Path to a logging config yaml file"
    )
    log_level: str = Field(default="INFO", description="Log level if there's no config file")


class Settings(SecretsManagerBaseSettings):
    """
    Settings for the service.

    Values are read from env vars. If AWS_SECRETS_MANAGER_SECRET_ID is set,
    values are also read from that secret, and env vars take precedence.
    """

    model_config = SettingsConfigDict(case_sensitive=False, extra="ignore")

    app_secret_key: SecretStr = Field(..., description="Key used to sign session cookies")
    env_name: Optional[str] = Field(
        default=None, description="Environment name. If local, login is skipped."
    )
    aind_airflow_service_url: str = Field(..., description="Airflow url to trigger jobs")
    aind_airflow_service_jobs_url: str = Field(..., description="Airflow url for DAGs")
    aind_airflow_service_user: str = Field(..., description="Airflow user")
    aind_airflow_service_password: SecretStr = Field(..., description="Airflow password")
    aind_airflow_service_cancel_jobs_dag_id: str = Field(
        default="cancel_slurm_jobs", description="DAG that cancels Slurm jobs"
    )
    aind_airflow_param_prefix: str = Field(
        ..., description="Parameter Store prefix for job type parameters"
    )
    aind_metadata_service_project_names_url: str = Field(
        ..., description="Metadata service url for project names"
    )
    redis_url: Optional[str] = Field(
        default=None, description="Redis url for caching. Uses memory if not set."
    )
    job_status_list_semaphore: int = Field(
        default=2, description="Max concurrent job status list requests to Airflow"
    )
    validate_airflow_semaphore: int = Field(
        default=2, description="Max concurrent validation requests to Airflow"
    )
    client_id: Optional[str] = Field(default=None, description="SSO client id")
    client_secret: Optional[SecretStr] = Field(default=None, description="SSO client secret")
    authority: Optional[str] = Field(default=None, description="SSO server metadata url")
