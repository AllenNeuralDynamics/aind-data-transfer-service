"""Tests for the service settings."""

import json
from unittest.mock import MagicMock, patch

import pytest
from pydantic import ValidationError

from aind_data_transfer_service_server.settings import Settings


def test_settings_require_app_secret_key(monkeypatch: pytest.MonkeyPatch) -> None:
    """Tests the settings fail to load without a session signing key."""
    monkeypatch.delenv("APP_SECRET_KEY")
    with pytest.raises(ValidationError) as e:
        Settings()
    assert "app_secret_key" in str(e.value)


def test_settings_semaphores_are_ints(monkeypatch: pytest.MonkeyPatch) -> None:
    """Tests semaphore limits set as env vars are parsed as integers."""
    monkeypatch.setenv("JOB_STATUS_LIST_SEMAPHORE", "5")
    settings = Settings()
    assert 5 == settings.job_status_list_semaphore
    assert 2 == settings.validate_airflow_semaphore


@patch("boto3.client")
def test_settings_from_secrets_manager(
    mock_client: MagicMock, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Tests values are read from the secret, and env vars take precedence."""
    secret = {
        "APP_SECRET_KEY": "secret_key_from_aws",
        "AIND_AIRFLOW_SERVICE_USER": "user_from_aws",
        "CLIENT_ID": "client_id_from_aws",
    }
    mock_client.return_value.get_secret_value.return_value = {"SecretString": json.dumps(secret)}
    monkeypatch.setenv("AWS_SECRETS_MANAGER_SECRET_ID", "/aind/test/configs")
    monkeypatch.delenv("APP_SECRET_KEY")
    settings = Settings()
    mock_client.return_value.get_secret_value.assert_called_once_with(SecretId="/aind/test/configs")
    assert "secret_key_from_aws" == settings.app_secret_key.get_secret_value()
    assert "client_id_from_aws" == settings.client_id
    # AIND_AIRFLOW_SERVICE_USER is also set as an env var in the test env
    assert "airflow_user" == settings.aind_airflow_service_user


def test_settings_step_preset_prefix_default(monkeypatch: pytest.MonkeyPatch) -> None:
    """Tests the step preset prefix defaults to step_presets next to the job types."""
    monkeypatch.setenv("AIND_AIRFLOW_PARAM_PREFIX", "/aind/dev/airflow/variables/job_types/")
    settings = Settings()
    assert "/aind/dev/airflow/variables/step_presets" == settings.aind_airflow_step_preset_prefix


def test_settings_step_preset_prefix_set(monkeypatch: pytest.MonkeyPatch) -> None:
    """Tests a step preset prefix set as an env var is used as is."""
    monkeypatch.setenv("AIND_AIRFLOW_STEP_PRESET_PREFIX", "/other/step_presets")
    settings = Settings()
    assert "/other/step_presets" == settings.aind_airflow_step_preset_prefix


def test_settings_banner_and_session(monkeypatch: pytest.MonkeyPatch) -> None:
    """Tests the banner message and session max age are read from env vars."""
    assert Settings().banner_message is None
    monkeypatch.setenv("BANNER_MESSAGE", "Maintenance on Friday")
    monkeypatch.setenv("SESSION_MAX_AGE", "3600")
    settings = Settings()
    assert "Maintenance on Friday" == settings.banner_message
    assert 3600 == settings.session_max_age
