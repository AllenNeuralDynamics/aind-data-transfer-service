"""Tests metadata_service module."""

import json
from unittest.mock import MagicMock, patch

import pytest
from requests import Response

from aind_data_transfer_service_server.metadata_service import get_project_names


@pytest.mark.asyncio
class TestMetadataService:
    """Tests metadata_service."""

    @patch("httpx.AsyncClient.get")
    async def test_get_project_names(self, mock_get: MagicMock) -> None:
        """Tests get_project_names method."""
        mock_response = Response()
        mock_response.status_code = 200
        mock_response._content = json.dumps({"data": ["project_name_0", "project_name_1"]}).encode(
            "utf-8"
        )
        mock_get.return_value = mock_response
        project_names = await get_project_names()
        assert ["project_name_0", "project_name_1"] == project_names
