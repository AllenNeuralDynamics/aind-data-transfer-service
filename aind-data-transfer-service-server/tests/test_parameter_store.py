"""Tests parameter_store module."""

from unittest.mock import MagicMock, patch

import pytest

from aind_data_transfer_service_server.models.internal import (
    JobParamInfo,
)
from aind_data_transfer_service_server.parameter_store import (
    get_job_types,
    get_step_preset_parameter_name,
    get_step_presets,
)


@pytest.mark.asyncio
class TestParameterStore:
    """Tests parameter_store."""

    @patch("aind_data_transfer_service_server.parameter_store.get_parameter_infos")
    async def test_get_job_types(self, mock_get_parameter_infos: MagicMock) -> None:
        """Tests get_job_types method."""
        tasks = [
            ("job1", "task1", None),
            ("job1", "task2", None),
            ("job2", "modality_transformation_settings", "ecephys"),
        ]
        mock_get_parameter_infos.return_value = [
            JobParamInfo(
                name=f"/param_prefix/v2/{t[0]}/tasks/{t[1]}",
                job_type=t[0],
                task_id=t[1],
                modality=t[2],
                last_modified=None,
                version="v2",
            )
            for t in tasks
        ]
        job_types = await get_job_types("v2")
        mock_get_parameter_infos.assert_called_once_with("v2")
        assert {"job1", "job2"} == set(job_types)

    @patch("boto3.client")
    async def test_get_step_presets(self, mock_client: MagicMock) -> None:
        """Tests get_step_presets groups preset names by step."""
        names = [
            "/step_presets/v3/processing/video",
            "/step_presets/v3/processing/ephys",
            "/step_presets/v3/trigger_pipelines/video",
            "/step_presets/v3/processing/video/extra",
        ]
        mock_client.return_value.get_paginator.return_value.paginate.return_value = [
            {"Parameters": [{"Name": n} for n in names]}
        ]
        step_presets = await get_step_presets("v3")
        assert {"processing": ["video", "ephys"], "trigger_pipelines": ["video"]} == step_presets
        paginate = mock_client.return_value.get_paginator.return_value.paginate
        paginate.assert_called_once_with(
            ParameterFilters=[
                {"Key": "Path", "Option": "Recursive", "Values": ["/step_presets/v3"]}
            ]
        )

    async def test_get_step_preset_parameter_name(self) -> None:
        """Tests the step preset parameter name uses the step preset prefix."""
        assert "/step_presets/v3/processing/video" == get_step_preset_parameter_name(
            "v3", "processing", "video"
        )
