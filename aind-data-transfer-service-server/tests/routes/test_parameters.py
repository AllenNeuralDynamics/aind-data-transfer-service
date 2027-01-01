"""Tests routes.parameters module."""

import json
from unittest.mock import AsyncMock, MagicMock, patch

import pytest
from botocore.exceptions import ClientError
from fastapi.testclient import TestClient

from aind_data_transfer_service_server.errors import INTERNAL_ERROR_CONTENT
from aind_data_transfer_service_server.models.api import (
    ErrorResponse,
    ParameterListResponse,
    ParameterResponse,
    StepPresetListResponse,
)


@pytest.mark.asyncio
class TestParameters:
    """Tests routes.parameters."""

    @patch("boto3.client")
    async def test_list_parameters(
        self,
        mock_ssm_client: MagicMock,
        client: TestClient,
        caplog: pytest.LogCaptureFixture,
        describe_parameters_response: dict,
    ) -> None:
        """Tests list_parameters gets parameter info from aws param store."""
        mock_paginator = MagicMock()
        mock_paginator.paginate.return_value = describe_parameters_response
        mock_ssm_client.return_value.get_paginator.return_value = mock_paginator
        expected_params = {
            "v2": [
                {
                    "job_type": "job1",
                    "last_modified": "2025-01-23T11:50:04.605000-08:00",
                    "name": "/param_prefix/v2/job1/tasks/task1",
                    "task_id": "task1",
                    "modality": None,
                    "version": "v2",
                },
                {
                    "job_type": "job1",
                    "last_modified": "2025-01-23T11:50:04.605000-08:00",
                    "name": (
                        "/param_prefix/v2/job1/tasks/modality_transformation_settings/ecephys"
                    ),
                    "task_id": "modality_transformation_settings",
                    "modality": "ecephys",
                    "version": "v2",
                },
            ],
        }

        for version, params_list in expected_params.items():
            response = client.get(f"/api/{version}/parameters")
            mock_ssm_client.assert_called_with("ssm")
            (mock_ssm_client.return_value.get_paginator).assert_called_with("describe_parameters")
            expected_filter = f"/param_prefix/{version}"
            mock_paginator.paginate.assert_called_with(
                ParameterFilters=[
                    {
                        "Key": "Path",
                        "Option": "Recursive",
                        "Values": [expected_filter],
                    }
                ]
            )
            response_content = response.json()
            ParameterListResponse.model_validate(response.json())
            assert response.status_code == 200
            assert response_content == {
                "message": "Retrieved job parameters",
                "data": params_list,
            }
        assert 3 == len(caplog.messages)

    @patch("boto3.client")
    async def test_get_parameter(
        self,
        mock_ssm_client: MagicMock,
        client: TestClient,
        caplog: pytest.LogCaptureFixture,
        get_parameter_response: dict,
    ) -> None:
        """Tests get_parameter retrieves values from aws param store."""
        mock_ssm_client.return_value.get_parameter.return_value = get_parameter_response
        expected_params = {
            "v2": "/param_prefix/v2/ecephys/tasks/task1",
            "v3": "/param_prefix/v3/ecephys/tasks/task1",
        }

        for version, param_name in expected_params.items():
            response = client.get(f"/api/{version}/parameters/job_types/ecephys/tasks/task1")
            mock_ssm_client.assert_called_with("ssm")
            (mock_ssm_client.return_value.get_parameter).assert_called_with(
                Name=param_name, WithDecryption=True
            )
            response_content = response.json()
            ParameterResponse.model_validate(response.json())
            assert response.status_code == 200
            assert response_content == {
                "message": f"Retrieved parameter for {param_name}",
                "data": {"foo": "bar"},
            }
        assert 0 == len(caplog.messages)

    @patch("boto3.client")
    async def test_list_parameters_v3(self, mock_ssm_client: MagicMock, client: TestClient) -> None:
        """Tests list_parameters_v3 lists v3 job type parameters."""
        paginate = mock_ssm_client.return_value.get_paginator.return_value.paginate
        paginate.return_value = [
            {
                "Parameters": [
                    {"Name": "/param_prefix/v3/job1/tasks/processing/ecephys"},
                    {"Name": "/param_prefix/v2/job1/tasks/task1"},
                ]
            }
        ]
        response = client.get("/api/v3/parameters")
        assert 200 == response.status_code
        ParameterListResponse.model_validate(response.json())
        assert [
            {
                "name": "/param_prefix/v3/job1/tasks/processing/ecephys",
                "last_modified": None,
                "job_type": "job1",
                "task_id": "processing",
                "modality": "ecephys",
                "version": "v3",
            }
        ] == response.json()["data"]

    @patch("boto3.client")
    async def test_get_modality_parameter_v3(
        self, mock_ssm_client: MagicMock, client: TestClient, get_parameter_response: dict
    ) -> None:
        """Tests get_parameter_v3 reads a modality parameter."""
        mock_ssm_client.return_value.get_parameter.return_value = get_parameter_response
        response = client.get("/api/v3/parameters/job_types/job1/tasks/processing/ecephys")
        assert 200 == response.status_code
        mock_ssm_client.return_value.get_parameter.assert_called_with(
            Name="/param_prefix/v3/job1/tasks/processing/ecephys", WithDecryption=True
        )

    @patch("boto3.client")
    async def test_list_step_presets_v3(
        self, mock_ssm_client: MagicMock, client: TestClient
    ) -> None:
        """Tests list_step_presets_v3 lists step presets."""
        paginate = mock_ssm_client.return_value.get_paginator.return_value.paginate
        paginate.return_value = [
            {
                "Parameters": [
                    {
                        "Name": "/step_presets/v3/processing/video",
                        "LastModifiedDate": "2025-01-23 11:50:04.605000-08:00",
                    }
                ]
            }
        ]
        response = client.get("/api/v3/step_presets")
        assert 200 == response.status_code
        StepPresetListResponse.model_validate(response.json())
        assert [
            {
                "name": "/step_presets/v3/processing/video",
                "last_modified": "2025-01-23T11:50:04.605000-08:00",
                "step": "processing",
                "preset": "video",
                "version": "v3",
            }
        ] == response.json()["data"]

    @patch("boto3.client")
    async def test_get_step_preset_v3(
        self, mock_ssm_client: MagicMock, client: TestClient, get_parameter_response: dict
    ) -> None:
        """Tests get_step_preset_v3 reads a step preset."""
        mock_ssm_client.return_value.get_parameter.return_value = get_parameter_response
        response = client.get("/api/v3/step_presets/processing/video")
        assert 200 == response.status_code
        ParameterResponse.model_validate(response.json())
        assert {
            "message": "Retrieved parameter for /step_presets/v3/processing/video",
            "data": {"foo": "bar"},
        } == response.json()
        mock_ssm_client.return_value.get_parameter.assert_called_with(
            Name="/step_presets/v3/processing/video", WithDecryption=True
        )

    @patch("boto3.client")
    async def test_get_parameter_error(
        self, mock_ssm_client: MagicMock, client: TestClient, caplog: pytest.LogCaptureFixture
    ) -> None:
        """Tests get_parameter when there is a client error."""
        mock_ssm_client.return_value.get_parameter.side_effect = ClientError(
            {
                "Error": {
                    "Code": "ParameterNotFound",
                    "Message": "Parameter not found",
                }
            },
            "GetParameter",
        )
        expected_params = {
            "v2": "/param_prefix/v2/foo/tasks/bar",
        }

        for version, param_name in expected_params.items():
            response = client.get(f"/api/{version}/parameters/job_types/foo/tasks/bar")
            response_content = response.json()
            ErrorResponse.model_validate(response.json())
            assert response.status_code == 500
            assert response_content == INTERNAL_ERROR_CONTENT
        assert "Parameter not found" in caplog.text

    @patch("aind_data_transfer_service_server.routes.parameters.clear_parameters_cache")
    @patch("boto3.client")
    @patch("fastapi.Request.session")
    async def test_put_parameter(
        self,
        mock_session: MagicMock,
        mock_ssm_client: MagicMock,
        mock_clear_cache: AsyncMock,
        client: TestClient,
        caplog: pytest.LogCaptureFixture,
        put_parameter_response: dict,
    ) -> None:
        """Tests put_parameter sets values in aws param store."""
        mock_user = {"name": "test_user", "email": "test_email"}
        mock_param_name = "/param_prefix/v2/ecephys/tasks/task1"
        mock_param_value = {"foo": "bar"}
        mock_session.get.return_value = mock_user
        mock_ssm_client.return_value.put_parameter.return_value = put_parameter_response
        response = client.put(
            "/api/v2/parameters/job_types/ecephys/tasks/task1",
            json=mock_param_value,
        )
        mock_session.get.assert_called_with("user")
        mock_ssm_client.assert_called_with("ssm")
        mock_ssm_client.return_value.put_parameter.assert_called_with(
            Name=mock_param_name,
            Value=json.dumps(mock_param_value),
            Type="String",
            Overwrite=True,
        )
        ParameterResponse.model_validate(response.json())
        assert response.status_code == 200
        assert response.json() == {
            "message": f"Set parameter for {mock_param_name}",
            "data": mock_param_value,
        }
        assert 3 == len(caplog.messages)
        mock_clear_cache.assert_awaited_once()

    @patch("boto3.client")
    @patch("fastapi.Request.session")
    async def test_put_parameter_modality(
        self,
        mock_session: MagicMock,
        mock_ssm_client: MagicMock,
        client: TestClient,
        caplog: pytest.LogCaptureFixture,
        put_parameter_response: dict,
    ) -> None:
        """Tests put_parameter sets values in aws param store when modality is provided."""
        task = "modality_transformation_settings"
        mock_user = {"name": "test_user", "email": "test_email"}
        mock_param_name = f"/param_prefix/v2/ecephys/tasks/{task}/ecephys"
        mock_param_value = {"foo": "bar"}
        mock_session.get.return_value = mock_user
        mock_ssm_client.return_value.put_parameter.return_value = put_parameter_response
        response = client.put(
            f"/api/v2/parameters/job_types/ecephys/tasks/{task}/ecephys",
            json=mock_param_value,
        )
        mock_session.get.assert_called_with("user")
        mock_ssm_client.assert_called_with("ssm")
        mock_ssm_client.return_value.put_parameter.assert_called_with(
            Name=mock_param_name,
            Value=json.dumps(mock_param_value),
            Type="String",
            Overwrite=True,
        )
        assert 3 == len(caplog.messages)
        assert response.status_code == 200
        assert response.json() == {
            "message": f"Set parameter for {mock_param_name}",
            "data": mock_param_value,
        }

    @patch("boto3.client")
    @patch("fastapi.Request.session")
    async def test_put_parameter_unauthenticated(
        self,
        mock_session: MagicMock,
        mock_ssm_client: MagicMock,
        client: TestClient,
        caplog: pytest.LogCaptureFixture,
    ) -> None:
        """Tests put_parameter returns 401 Unauthorized error when user is not signed in."""
        mock_session.get.return_value = None
        response = client.put(
            "/api/v2/parameters/job_types/ecephys/tasks/task1",
            json={"foo": "bar"},
        )
        mock_ssm_client.assert_not_called()
        ErrorResponse.model_validate(response.json())
        assert response.status_code == 401
        assert response.json()["message"] == "User not authenticated"
        assert 0 == len(caplog.messages)

    @patch("boto3.client")
    @patch("fastapi.Request.session")
    async def test_put_parameter_invalid_params(
        self,
        mock_session: MagicMock,
        mock_ssm_client: MagicMock,
        client: TestClient,
        caplog: pytest.LogCaptureFixture,
    ) -> None:
        """Tests put_parameter is not allowed for invalid param components."""
        mock_session.get.return_value = {"name": "test", "email": "test"}
        request_urls = [
            "/api/v1/parameters/job_types/ecephys/tasks/task1",
            "/api/v4/parameters/job_types/ecephys/tasks/task1",
            "/api/v2/parameters/job_types/new job/tasks/task1",
            "/api/v2/parameters/job_types/new_job/tasks/new task",
        ]
        for url in request_urls:
            response = client.put(url, json={"foo": "bar"})
            mock_ssm_client.assert_not_called()
            assert response.status_code == 400
            response_content = response.json()
            assert "Invalid parameter" == response_content["message"]
        assert 0 == len(caplog.messages)

    @patch("boto3.client")
    @patch("fastapi.Request.session")
    async def test_put_parameter_error(
        self,
        mock_session: MagicMock,
        mock_ssm_client: MagicMock,
        client: TestClient,
        caplog: pytest.LogCaptureFixture,
        put_parameter_response: dict,
    ) -> None:
        """Tests put_parameter when there is a client error."""
        mock_params = {
            "v2": "/param_prefix/v2/ecephys/tasks/task1",
        }
        mock_param_value = {"foo": "bar"}
        mock_session.get.return_value = {"name": "test", "email": "test"}
        mock_ssm_client.return_value.put_parameter.return_value = put_parameter_response
        mock_ssm_client.return_value.put_parameter.side_effect = ClientError(
            {
                "Error": {
                    "Code": "ParameterMaxVersionLimitExceeded",
                    "Message": "Parameter max version limit exceeded",
                }
            },
            "PutParameter",
        )
        for version, param_name in mock_params.items():
            response = client.put(
                f"/api/{version}/parameters/job_types/ecephys/tasks/task1",
                json=mock_param_value,
            )
            assert response.status_code == 500
            assert response.json() == INTERNAL_ERROR_CONTENT
        assert (
            "An error occurred"
            " (ParameterMaxVersionLimitExceeded) when calling the"
            " PutParameter operation: Parameter max version limit exceeded"
        ) in caplog.text

    @patch("aind_data_transfer_service_server.routes.parameters.clear_parameters_cache")
    @patch("boto3.client")
    @patch("fastapi.Request.session")
    async def test_put_step_preset_v3(
        self,
        mock_session: MagicMock,
        mock_ssm_client: MagicMock,
        mock_clear_cache: AsyncMock,
        client: TestClient,
        put_parameter_response: dict,
    ) -> None:
        """Tests put_step_preset_v3 sets a step preset in aws param store."""
        mock_session.get.return_value = {"name": "test_user"}
        mock_ssm_client.return_value.put_parameter.return_value = put_parameter_response
        response = client.put("/api/v3/step_presets/processing/video", json={"foo": "bar"})
        assert 200 == response.status_code
        ParameterResponse.model_validate(response.json())
        assert {
            "message": "Set parameter for /step_presets/v3/processing/video",
            "data": {"foo": "bar"},
        } == response.json()
        mock_ssm_client.return_value.put_parameter.assert_called_with(
            Name="/step_presets/v3/processing/video",
            Value=json.dumps({"foo": "bar"}),
            Type="String",
            Overwrite=True,
        )
        mock_clear_cache.assert_awaited_once()

    @patch("boto3.client")
    async def test_put_step_preset_v3_unauthenticated(
        self, mock_ssm_client: MagicMock, client: TestClient
    ) -> None:
        """Tests put_step_preset_v3 requires a signed in user."""
        response = client.put("/api/v3/step_presets/processing/video", json={"foo": "bar"})
        assert 401 == response.status_code
        ErrorResponse.model_validate(response.json())
        mock_ssm_client.return_value.put_parameter.assert_not_called()

    @pytest.mark.parametrize(
        "url, body, error",
        [
            ("/api/v3/step_presets/nope/video", {}, "step must be one of"),
            ("/api/v3/step_presets/processing/my video", {}, "can't contain spaces"),
            ("/api/v3/step_presets/processing/video", {"step_preset": "a"}, "json object"),
            ("/api/v3/step_presets/processing/video", ["a"], "json object"),
        ],
    )
    @patch("boto3.client")
    @patch("fastapi.Request.session")
    async def test_put_step_preset_v3_invalid(
        self,
        mock_session: MagicMock,
        mock_ssm_client: MagicMock,
        url: str,
        body: object,
        error: str,
        client: TestClient,
    ) -> None:
        """Tests put_step_preset_v3 rejects unknown steps and invalid names or values."""
        mock_session.get.return_value = {"name": "test_user"}
        response = client.put(url, json=body)
        assert 400 == response.status_code
        ErrorResponse.model_validate(response.json())
        assert error in response.json()["data"]["errors"][0]
        mock_ssm_client.return_value.put_parameter.assert_not_called()
