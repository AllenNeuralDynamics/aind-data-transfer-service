"""Tests routes.pages module."""

import json
from unittest.mock import MagicMock, patch

import pytest
from fastapi.responses import JSONResponse
from fastapi.testclient import TestClient
from httpx2 import Request, Response

from aind_data_transfer_service_server.routes.pages import templates


@pytest.mark.asyncio
class TestPages:
    """Tests routes.pages."""

    async def test_index(self, client: TestClient, caplog: pytest.LogCaptureFixture) -> None:
        """Tests that form renders at startup as expected."""
        response = client.get("/")
        assert 0 == len(caplog.messages)
        assert response.status_code == 200
        assert "Submit Jobs" in response.text

    async def test_jobs(self, client: TestClient, caplog: pytest.LogCaptureFixture) -> None:
        """Tests that job status page renders at startup as expected."""
        response = client.get("/jobs")
        assert 0 == len(caplog.messages)
        assert response.status_code == 200
        assert "Jobs Submitted:" in response.text

    @patch("httpx2.AsyncClient.get")
    async def test_tasks_table_success(
        self,
        mock_get: MagicMock,
        client: TestClient,
        caplog: pytest.LogCaptureFixture,
        list_task_instances_response: dict,
    ) -> None:
        """Tests that job tasks table renders as expected."""
        mock_response = Response(
            200,
            content=json.dumps(list_task_instances_response).encode("utf-8"),
            request=Request("GET", "http://test"),
        )
        mock_get.return_value = mock_response

        response = client.get(
            "/job_tasks_table",
            params={"dag_id": "dag_id", "dag_run_id": "dag_run_id"},
        )
        assert 0 == len(caplog.messages)
        assert response.status_code == 200
        assert "Task ID" in response.text
        assert "Try Number" in response.text

    @patch("httpx2.AsyncClient.get")
    async def test_tasks_table_failure(
        self, mock_get: MagicMock, client: TestClient, caplog: pytest.LogCaptureFixture
    ) -> None:
        """Tests that job status table renders error message from airflow."""
        mock_response = Response(
            500,
            content=json.dumps({"message": "test airflow error"}).encode("utf-8"),
            request=Request("GET", "http://test"),
        )
        mock_get.return_value = mock_response
        response = client.get(
            "/job_tasks_table",
            params={
                "dag_id": "transform_and_upload",
                "dag_run_id": "dag_run_id",
            },
        )
        assert 0 == len(caplog.messages)
        assert response.status_code == 200
        assert "Task ID" in response.text
        assert "Try Number" in response.text
        assert "Error retrieving job tasks list from airflow" in response.text
        assert "test airflow error" in response.text

    @patch("httpx2.AsyncClient.get")
    async def test_tasks_table_airflow_unreachable(
        self, mock_get: MagicMock, client: TestClient, caplog: pytest.LogCaptureFixture
    ) -> None:
        """Tests the job tasks table renders an alert when Airflow can't be reached."""
        mock_get.side_effect = Exception("secret detail")
        response = client.get(
            "/job_tasks_table",
            params={"dag_id": "transform_and_upload", "dag_run_id": "dag_run_id"},
        )
        assert response.status_code == 200
        assert "Unable to retrieve job tasks list from airflow" in response.text
        assert "secret detail" not in response.text
        assert "secret detail" in caplog.text

    @patch("httpx2.AsyncClient.get")
    async def test_logs_success(
        self, mock_get: MagicMock, client: TestClient, caplog: pytest.LogCaptureFixture
    ) -> None:
        """Tests that task logs page renders as expected."""
        mock_response = Response(
            200, content=b"mock log content", request=Request("GET", "http://test")
        )
        mock_get.return_value = mock_response
        response = client.get(
            "/task_logs",
            params={
                "dag_id": "transform_and_upload",
                "dag_run_id": "dag_run_id",
                "task_id": "task_id",
                "try_number": 1,
                "map_index": -1,
            },
        )
        assert 0 == len(caplog.messages)
        assert response.status_code == 200
        assert "mock log content" in response.text

    @patch("httpx2.AsyncClient.get")
    async def test_logs_failure(
        self, mock_get: MagicMock, client: TestClient, caplog: pytest.LogCaptureFixture
    ) -> None:
        """Tests that task logs page renders error message from airflow."""
        mock_response = Response(
            500,
            content=json.dumps({"message": "test airflow error"}).encode("utf-8"),
            request=Request("GET", "http://test"),
        )
        mock_get.return_value = mock_response
        response = client.get(
            "/task_logs",
            params={
                "dag_id": "transform_and_upload",
                "dag_run_id": "dag_run_id",
                "task_id": "task_id",
                "try_number": 1,
                "map_index": -1,
            },
        )
        assert 0 == len(caplog.messages)
        assert response.status_code == 200
        assert "Error retrieving task logs from airflow" in response.text
        assert "test airflow error" in response.text

    async def test_job_params(self, client: TestClient, caplog: pytest.LogCaptureFixture) -> None:
        """Tests that job params page renders at startup as expected."""
        response = client.get("/job_params")
        assert 0 == len(caplog.messages)
        assert response.status_code == 200
        assert "Job Parameters" in response.text

    @patch("fastapi.Request.session")
    async def test_admin(
        self, mock_session: MagicMock, client: TestClient, caplog: pytest.LogCaptureFixture
    ) -> None:
        """Tests that the admin page renders when user is authenticated."""
        expected_user = {"name": "test_user", "email": "test_email"}
        mock_session.get.return_value = expected_user
        response = client.get("/admin")
        mock_session.get.assert_called_once_with("user")
        assert 0 == len(caplog.messages)
        assert response.status_code == 200
        assert "Admin" in response.text
        assert "test_user" in response.text

    @patch("aind_data_transfer_service_server.settings.settings.env_name", "local")
    async def test_admin_local(self, client: TestClient, caplog: pytest.LogCaptureFixture) -> None:
        """Tests that the admin page renders when user is authenticated."""
        response = client.get("/admin")
        assert 0 == len(caplog.messages)
        assert response.status_code == 200
        assert "Admin" in response.text
        assert "local user" in response.text

    @patch("fastapi.Request.session")
    @patch("aind_data_transfer_service_server.routes.pages.RedirectResponse")
    async def test_admin_unauthenticated(
        self,
        mock_redirect_response: MagicMock,
        mock_session: MagicMock,
        client: TestClient,
        caplog: pytest.LogCaptureFixture,
    ) -> None:
        """Tests that the admin page redirects to login if user is not authenticated."""
        expected_user = None
        mock_session.get.return_value = expected_user
        mock_redirect_response.return_value = JSONResponse(
            content={
                "message": "Redirecting to login page",
                "data": None,
            },
            status_code=307,
        )
        response = client.get("/admin")
        mock_redirect_response.assert_called_once_with(url="/login")
        assert 0 == len(caplog.messages)
        assert response.status_code == 307

    @patch("httpx2.AsyncClient.get")
    async def test_logs_airflow_unreachable(
        self, mock_get: MagicMock, client: TestClient, caplog: pytest.LogCaptureFixture
    ) -> None:
        """Tests the task logs page renders an alert when Airflow can't be reached."""
        mock_get.side_effect = Exception("secret detail")
        response = client.get(
            "/task_logs",
            params={
                "dag_id": "transform_and_upload",
                "dag_run_id": "dag_run_id",
                "task_id": "task_id",
                "try_number": 1,
                "map_index": -1,
            },
        )
        assert response.status_code == 200
        assert "Unable to retrieve task logs from airflow" in response.text
        assert "secret detail" not in response.text
        assert "secret detail" in caplog.text

    @pytest.mark.parametrize("page", ["/", "/jobs", "/job_params"])
    async def test_banner_message(self, page: str, client: TestClient) -> None:
        """Tests the banner is shown on each page only when a message is set."""
        alert = '<div class="alert alert-warning py-2 mb-2" role="alert">'
        assert alert not in client.get(page).text
        with patch.dict(templates.env.globals, {"banner_message": "Maintenance <b>today</b>"}):
            html = client.get(page).text
        assert f"{alert}Maintenance &lt;b&gt;today&lt;/b&gt;</div>" in html
