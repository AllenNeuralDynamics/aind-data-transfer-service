"""Tests routes.jobs_v3 module."""

import json
from unittest.mock import AsyncMock, MagicMock, patch

import pytest
from fastapi.testclient import TestClient
from httpx2 import Request, Response

from aind_data_transfer_service_server.errors import INTERNAL_ERROR_CONTENT
from aind_data_transfer_service_server.models.api import (
    ErrorResponse,
    SubmitJobsResponse,
    ValidateJsonResponse,
)

JOBS_V3 = "aind_data_transfer_service_server.routes.jobs_v3"
ENABLE_V3 = "aind_data_transfer_service_server.settings.settings.enable_v3_submissions"
DATA_ROOT = "/allen/aind/scratch/876201_2026-10-24T000534Z"
REQUEST = {
    "user_email": "user@example.org",
    "upload_jobs": [
        {
            "job_type": "vr_foraging",
            "data_root": DATA_ROOT,
            "tasks": {
                "processing": {"modalities": ["behavior"]},
                "trigger_pipelines": {"modalities": ["behavior"]},
            },
        }
    ],
}


@pytest.fixture()
def mock_context() -> dict:
    """
    Patch the Parameter Store and Airflow lookups used to validate v3 jobs.

    Yields
    ------
    dict
      The patched lookups.
    """
    with (
        patch(f"{JOBS_V3}.get_job_types", new=AsyncMock(return_value=["vr_foraging"])) as jt,
        patch(f"{JOBS_V3}.get_step_presets", new=AsyncMock(return_value={})) as sp,
        patch(f"{JOBS_V3}.get_current_jobs", new=AsyncMock(return_value=[])) as cj,
    ):
        yield {"job_types": jt, "step_presets": sp, "current_jobs": cj}


@pytest.mark.asyncio
class TestJobsV3:
    """Tests routes.jobs_v3."""

    async def test_validate_json_v3(self, mock_context: dict, client: TestClient) -> None:
        """Tests a valid request is returned with the dag_id and email settings."""
        response = client.post("/api/v3/validate_json", json=REQUEST)
        assert 200 == response.status_code
        ValidateJsonResponse.model_validate(response.json())
        validated = response.json()["data"]["validated_model_json"]
        assert "transform_and_upload_v3" == validated["dag_id"]
        assert "user@example.org" == validated["upload_jobs"][0]["user_email"]
        mock_context["job_types"].assert_awaited_once_with("v3")
        mock_context["step_presets"].assert_awaited_once_with("v3")

    async def test_validate_json_v3_invalid(self, mock_context: dict, client: TestClient) -> None:
        """Tests an unknown job type returns 406 with the errors as a list."""
        request = json.loads(json.dumps(REQUEST))
        request["upload_jobs"][0]["job_type"] = "nope"
        response = client.post("/api/v3/validate_json", json=request)
        assert 406 == response.status_code
        ErrorResponse.model_validate(response.json())
        assert request == response.json()["data"]["model_json"]
        assert "must be custom or one of" in response.json()["data"]["errors"][0]["msg"]

    @patch("aind_data_transfer_service_server.routes.jobs.get_airflow_jobs")
    @patch(f"{JOBS_V3}.get_step_presets", new=AsyncMock(return_value={}))
    @patch(f"{JOBS_V3}.get_job_types", new=AsyncMock(return_value=["vr_foraging"]))
    async def test_validate_json_v3_running_job(
        self, mock_get_airflow_jobs: MagicMock, client: TestClient
    ) -> None:
        """Tests a data_root with a running v3 job is rejected."""
        mock_get_airflow_jobs.return_value = (1, [{"data_root": DATA_ROOT}])
        response = client.post("/api/v3/validate_json", json=REQUEST)
        assert 406 == response.status_code
        assert "already running/queued" in response.json()["data"]["errors"][0]["msg"]
        dag_ids = mock_get_airflow_jobs.call_args.kwargs["dag_ids"]
        assert "transform_and_upload_v3" in dag_ids

    @patch("httpx2.AsyncClient.post")
    async def test_submit_jobs_v3_turned_off(
        self, mock_post: MagicMock, mock_context: dict, client: TestClient
    ) -> None:
        """Tests submissions return 403 when v3 is turned off."""
        response = client.post("/api/v3/submit_jobs", json=REQUEST)
        assert 403 == response.status_code
        ErrorResponse.model_validate(response.json())
        assert "v3 submissions are turned off" in response.json()["message"]
        mock_post.assert_not_called()

    @patch(ENABLE_V3, True)
    @patch("httpx2.AsyncClient.post")
    async def test_submit_jobs_v3(
        self,
        mock_post: MagicMock,
        mock_context: dict,
        client: TestClient,
        caplog: pytest.LogCaptureFixture,
    ) -> None:
        """Tests a valid request is sent to Airflow with the dag_id."""
        mock_post.return_value = Response(
            200, json={"dag_run_id": "run_1"}, request=Request("POST", "http://test")
        )
        response = client.post("/api/v3/submit_jobs", json=REQUEST)
        assert 200 == response.status_code
        SubmitJobsResponse.model_validate(response.json())
        assert [{"dag_run_id": "run_1"}] == response.json()["data"]["responses"]
        conf = mock_post.call_args.kwargs["json"]["conf"]
        assert "transform_and_upload_v3" == conf["dag_id"]
        assert DATA_ROOT == conf["upload_jobs"][0]["data_root"]
        assert "airflow_url" == mock_post.call_args.kwargs["url"]
        events = [r.event_type for r in caplog.records if hasattr(r, "event_type")]
        assert ["stage_start", "stage_complete"] == events

    @patch(ENABLE_V3, True)
    @patch("httpx2.AsyncClient.post")
    async def test_submit_jobs_v3_invalid(
        self,
        mock_post: MagicMock,
        mock_context: dict,
        client: TestClient,
        caplog: pytest.LogCaptureFixture,
    ) -> None:
        """Tests an invalid request returns 406 and isn't sent to Airflow."""
        request = json.loads(json.dumps(REQUEST))
        request["upload_jobs"][0]["tasks"].pop("processing")
        response = client.post("/api/v3/submit_jobs", json=request)
        assert 406 == response.status_code
        ErrorResponse.model_validate(response.json())
        assert [] == response.json()["data"]["responses"]
        assert ["upload_jobs", 0, "tasks", "processing"] == response.json()["data"]["errors"][0][
            "loc"
        ]
        mock_post.assert_not_called()
        events = [r.event_type for r in caplog.records if hasattr(r, "event_type")]
        assert ["stage_start", "stage_failure"] == events

    @patch(ENABLE_V3, True)
    @patch("httpx2.AsyncClient.post")
    async def test_submit_jobs_v3_airflow_error(
        self,
        mock_post: MagicMock,
        mock_context: dict,
        client: TestClient,
        caplog: pytest.LogCaptureFixture,
    ) -> None:
        """Tests an Airflow error returns the generic 500 and logs the failure."""
        mock_post.return_value = Response(500, request=Request("POST", "http://test"))
        response = client.post("/api/v3/submit_jobs", json=REQUEST)
        assert 500 == response.status_code
        assert INTERNAL_ERROR_CONTENT == response.json()
        events = [r.event_type for r in caplog.records if hasattr(r, "event_type")]
        assert ["stage_start", "stage_failure"] == events
