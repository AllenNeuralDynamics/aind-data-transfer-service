"""Tests methods in csv_handler module."""

import csv
import os
import unittest
from datetime import datetime
from pathlib import Path

from aind_data_schema_models.modalities import Modality

from aind_data_transfer_service_server.configs.csv_handler import (
    create_nested_dict,
    map_csv_row_to_job,
    map_csv_row_to_job_v3,
    nested_update,
)
from aind_data_transfer_service_server.configs.platforms_v1 import Platform
from aind_data_transfer_service_server.models.core import Task, UploadJobConfigsV2
from aind_data_transfer_service_server.models.v3 import UploadJobConfigsV3

RESOURCES_DIR = Path(os.path.dirname(os.path.realpath(__file__))) / "resources"
SAMPLE_FILE = RESOURCES_DIR / "new_sample.csv"
NESTED_SAMPLE_FILE = RESOURCES_DIR / "nested_sample.csv"
LEGACY_FILE = RESOURCES_DIR / "legacy_sample.csv"
LEGACY_FILE_2 = RESOURCES_DIR / "legacy_sample2.csv"


class TestCsvHandler(unittest.TestCase):
    """Tests methods in csv_handler module."""

    def test_create_nested_dict(self) -> None:
        """Tests create_nested_dict method."""
        key = "abc.def.ghi"
        value = "my_val"
        nested_dict = dict()
        create_nested_dict(dict_to_update=nested_dict, key_string=key, value=value)
        expected_dict = {"abc": {"def": {"ghi": "my_val"}}}
        self.assertEqual(expected_dict, nested_dict)

    def test_nested_update(self) -> None:
        """Tests nested_update method."""
        current_dict = {"abc": {"def": {"ghi": "my_val"}}}
        updates = {"abc": {"def": {"jkl": 123}}}
        nested_update(current_dict, updates)
        expected_dict = {"abc": {"def": {"ghi": "my_val", "jkl": 123}}}
        self.assertEqual(expected_dict, current_dict)

    def test_map_csv_row_to_job(self) -> None:
        """Tests map_csv_row_to_job method."""
        jobs = []
        with open(SAMPLE_FILE, newline="") as csvfile:
            reader = csv.DictReader(csvfile, skipinitialspace=True)
            for row in reader:
                jobs.append(map_csv_row_to_job(row))

        expected_jobs = [
            UploadJobConfigsV2(
                project_name="Ephys Platform",
                user_email="test@example.com",
                s3_bucket="default",
                platform=Platform.ECEPHYS,
                modalities=[Modality.ECEPHYS],
                tasks={
                    "gather_preliminary_metadata": Task(
                        job_settings={"metadata_dir": "dir/metadata"}
                    ),
                    "modality_transformation_settings": {
                        Modality.ECEPHYS.abbreviation: Task(
                            job_settings={"input_source": "dir/data_set_1"}
                        )
                    },
                },
                subject_id="123454",
                acq_datetime=datetime(2020, 10, 10, 14, 10, 10),
                job_type="ecephys",
            ),
            UploadJobConfigsV2(
                project_name="Behavior Platform",
                user_email="test@example.com",
                s3_bucket="open",
                platform=Platform.BEHAVIOR,
                modalities=[Modality.BEHAVIOR_VIDEOS, Modality.MRI],
                tasks={
                    "modality_transformation_settings": {
                        Modality.BEHAVIOR_VIDEOS.abbreviation: Task(
                            job_settings={"input_source": "dir/data_set_2"}
                        ),
                        Modality.MRI.abbreviation: Task(
                            job_settings={"input_source": "dir/data_set_3"}
                        ),
                    }
                },
                subject_id="123456",
                acq_datetime=datetime(2020, 10, 13, 13, 10, 10),
                job_type="custom",
            ),
            UploadJobConfigsV2(
                project_name="Behavior Platform",
                user_email="test@example.com",
                platform=Platform.BEHAVIOR,
                modalities=[Modality.BEHAVIOR_VIDEOS],
                tasks={
                    "modality_transformation_settings": {
                        Modality.BEHAVIOR_VIDEOS.abbreviation: Task(
                            job_settings={"input_source": "dir/data_set_2"}
                        )
                    }
                },
                subject_id="123456",
                acq_datetime=datetime(2020, 10, 13, 13, 10, 10),
                job_type="default",
            ),
        ]
        self.assertEqual(expected_jobs, jobs)

    def test_map_nested_csv_row_to_job(self) -> None:
        """Tests map_csv_row_to_job method with nested keys."""
        jobs = []
        with open(NESTED_SAMPLE_FILE, newline="") as csvfile:
            reader = csv.DictReader(csvfile, skipinitialspace=True)
            for row in reader:
                jobs.append(map_csv_row_to_job(row))
        expected_jobs = [
            UploadJobConfigsV2(
                job_type="ecephys",
                user_email="test@example.com",
                s3_bucket="default",
                project_name="Ephys Platform",
                platform=Platform.ECEPHYS,
                modalities=[Modality.ECEPHYS],
                subject_id="123454",
                acq_datetime=datetime(2020, 10, 10, 14, 10, 10),
                tasks={
                    "modality_transformation_settings": {
                        "ecephys": Task(
                            skip_task=False,
                            job_settings={
                                "input_source": "dir/data_set_1",
                                "compression_requested": {
                                    "compression_enum": "gamma fix colorspace"
                                },
                            },
                        )
                    }
                },
                s3_prefix="ecephys_123454_2020-10-10_14-10-10",
            )
        ]

        self.assertEqual(expected_jobs, jobs)

    def test_map_legacy_csv_row_to_job(self) -> None:
        """Tests map_csv_row_to_job method."""
        jobs = []
        with open(LEGACY_FILE, newline="") as csvfile:
            reader = csv.DictReader(csvfile, skipinitialspace=True)
            for row in reader:
                jobs.append(map_csv_row_to_job(row))
        expected_jobs = [
            UploadJobConfigsV2(
                job_type="default",
                user_email="test@example.com",
                s3_bucket="private",
                project_name="Ephys Platform",
                platform=Platform.ECEPHYS,
                modalities=[Modality.ECEPHYS],
                subject_id="123454",
                acq_datetime=datetime(2020, 10, 10, 14, 10, 10),
                tasks={
                    "check_s3_folder_exists": Task(
                        skip_task=True,
                    ),
                    "modality_transformation_settings": {
                        "ecephys": Task(
                            skip_task=False,
                            job_settings={"input_source": "dir/data_set_1"},
                        )
                    },
                },
                s3_prefix="ecephys_123454_2020-10-10_14-10-10",
            ),
            UploadJobConfigsV2(
                job_type="default",
                user_email="test@example.com",
                s3_bucket="open",
                project_name="Behavior Platform",
                platform=Platform.BEHAVIOR,
                modalities=[Modality.BEHAVIOR_VIDEOS, Modality.MRI],
                subject_id="123456",
                acq_datetime=datetime(2020, 10, 13, 13, 10, 10),
                tasks={
                    "modality_transformation_settings": {
                        "behavior-videos": Task(
                            skip_task=False,
                            job_settings={"input_source": "dir/data_set_2"},
                        ),
                        "MRI": Task(
                            skip_task=False,
                            job_settings={"input_source": "dir/data_set_3"},
                        ),
                    },
                    "codeocean_pipeline_settings": {
                        "behavior-videos": Task(
                            skip_task=False,
                            job_settings={
                                "pipeline_monitor_settings": {
                                    "run_params": {
                                        "capsule_id": ("1f999652-00a0-4c4b-99b5-64c2985ad070")
                                    }
                                }
                            },
                        )
                    },
                },
                s3_prefix="behavior_123456_2020-10-13_13-10-10",
            ),
            UploadJobConfigsV2(
                job_type="default",
                user_email="test@example.com",
                s3_bucket="default",
                project_name="Behavior Platform",
                platform=Platform.BEHAVIOR,
                modalities=[Modality.BEHAVIOR_VIDEOS],
                subject_id="123456",
                acq_datetime=datetime(2020, 10, 13, 13, 10, 10),
                tasks={
                    "modality_transformation_settings": {
                        "behavior-videos": Task(
                            skip_task=False,
                            job_settings={"input_source": "dir/data_set_3"},
                        )
                    }
                },
                s3_prefix="behavior_123456_2020-10-13_13-10-10",
            ),
        ]

        self.assertEqual(expected_jobs, jobs)

    def test_map_old_csv_row_to_job(self) -> None:
        """Tests map_csv_row_to_job method."""
        jobs = []
        with open(LEGACY_FILE_2, newline="") as csvfile:
            reader = csv.DictReader(csvfile, skipinitialspace=True)
            for row in reader:
                jobs.append(map_csv_row_to_job(row))
        expected_jobs = [
            UploadJobConfigsV2(
                job_type="default",
                user_email="test@example.com",
                s3_bucket="open",
                project_name="Behavior Platform",
                platform=Platform.BEHAVIOR,
                modalities=[
                    Modality.BEHAVIOR_VIDEOS,
                    Modality.MRI,
                ],
                subject_id="123456",
                acq_datetime=datetime(2020, 10, 13, 13, 10, 10),
                tasks={
                    "modality_transformation_settings": {
                        "behavior-videos": Task(
                            skip_task=False,
                            job_settings={"input_source": "dir/data_set_2"},
                        ),
                        "MRI": Task(
                            skip_task=False,
                            job_settings={"input_source": "dir/data_set_3"},
                        ),
                    },
                    "codeocean_pipeline_settings": {
                        "behavior-videos": Task(
                            skip_task=False,
                            job_settings={
                                "pipeline_monitor_settings": {
                                    "run_params": {
                                        "pipeline_id": ("1f999652-00a0-4c4b-99b5-64c2985ad070")
                                    }
                                }
                            },
                        )
                    },
                },
                s3_prefix="behavior_123456_2020-10-13_13-10-10",
            )
        ]

        self.assertEqual(expected_jobs, jobs)

    def test_map_csv_row_to_job_v3(self) -> None:
        """Tests modalities fill the fan-out steps and gather_metadata."""
        row = {
            " job_type ": " custom ",
            "data_root": "/allen/aind/scratch/ecephys_1",
            "s3_bucket": "",
            "user_email": None,
            "modalities": "ecephys; behavior-videos;",
            "processing.ecephys.step_preset": "ephys",
            "upload.skip_task": "TRUE",
        }
        job = map_csv_row_to_job_v3(row)
        self.assertIsInstance(job, UploadJobConfigsV3)
        self.assertEqual(
            {
                "job_type": "custom",
                "data_root": "/allen/aind/scratch/ecephys_1",
                "s3_bucket": "default",
                "tasks": {
                    "gather_metadata": {
                        "job_settings": {
                            "data_description_settings": {
                                "modalities": [
                                    Modality.ECEPHYS.model_dump(mode="json"),
                                    Modality.BEHAVIOR_VIDEOS.model_dump(mode="json"),
                                ]
                            }
                        }
                    },
                    "processing": {
                        "modalities": ["ecephys", "behavior-videos"],
                        "ecephys": {"step_preset": "ephys"},
                    },
                    "upload": {"skip_task": True},
                    "trigger_pipelines": {"modalities": ["ecephys", "behavior-videos"]},
                },
            },
            job.model_dump(mode="json", exclude_none=True),
        )

    def test_map_csv_row_to_job_v3_overrides(self) -> None:
        """Tests step columns take precedence over the modalities column."""
        row = {
            "job_type": "custom",
            "data_root": "/allen/aind/scratch/behavior_1",
            "modalities": "behavior;behavior-videos",
            "trigger_pipelines.modalities": "behavior",
            "gather_metadata.job_settings.data_description_settings.modalities": "preset",
        }
        tasks = map_csv_row_to_job_v3(row).tasks
        self.assertEqual(["behavior", "behavior-videos"], tasks.processing.modalities)
        self.assertEqual(["behavior"], tasks.trigger_pipelines.modalities)
        self.assertEqual(
            {"data_description_settings": {"modalities": "preset"}},
            tasks.gather_metadata.job_settings,
        )


if __name__ == "__main__":
    unittest.main()
