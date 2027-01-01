"""Tests errors module."""

from unittest.mock import MagicMock, patch

import pytest
from fastapi.testclient import TestClient

from aind_data_transfer_service_server.errors import INTERNAL_ERROR_CONTENT


@patch("httpx2.AsyncClient.post")
def test_internal_error_hides_details(
    mock_post: MagicMock, client: TestClient, caplog: pytest.LogCaptureFixture
) -> None:
    """Tests a 500 has a generic body and CORS headers, and the details are logged."""
    mock_post.side_effect = Exception("secret detail")
    response = client.get("/api/v1/get_job_status_list", headers={"Origin": "http://example.com"})
    assert 500 == response.status_code
    assert INTERNAL_ERROR_CONTENT == response.json()
    assert "secret detail" not in response.text
    assert "*" == response.headers["access-control-allow-origin"]
    assert "Unexpected error in GET /api/v1/get_job_status_list" in caplog.text
    assert "secret detail" in caplog.text
