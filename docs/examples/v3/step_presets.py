"""
This example demonstrates how to use step presets and per-modality settings in
a v3 job. Step presets are listed on the Job Parameters page when v3 is
selected.
"""

from aind_data_transfer_service_client import (
    ApiClient,
    Configuration,
    DefaultApi,
    SubmitJobRequestV3,
)

data_root = (
    "/allen/aind/scratch/svc_aind_upload/test_data_sets/"
    "behavior/123456_2024-06-19_10-00-00"
)

upload_job = {
    "job_type": "behavior",
    "data_root": data_root,
    # Upload to the open bucket instead of the default bucket.
    "s3_bucket": "open",
    "tasks": {
        # A step_preset replaces the job type preset for that step.
        "gather_metadata": {"step_preset": "behavior_metadata"},
        "processing": {
            "modalities": ["behavior", "behavior-videos"],
            # Settings for one modality go under its abbreviation.
            "behavior-videos": {"step_preset": "video_compression"},
        },
        "trigger_pipelines": {
            "modalities": ["behavior", "behavior-videos"],
            # Skip the Code Ocean pipeline for behavior-videos only. To skip
            # it for every modality, set "skip_task": True next to
            # "modalities".
            "behavior-videos": {"skip_task": True},
        },
    },
}

submit_request = SubmitJobRequestV3.from_dict(
    {"user_email": "user@example.com", "upload_jobs": [upload_job]}
)

# Please use the production server for submitting jobs and the dev server
# for running tests. The client uses the production server by default.
# configuration = Configuration()
configuration = Configuration(server_index=1)  # For testing

with ApiClient(configuration) as api_client:
    api = DefaultApi(api_client)
    # Raises an ApiException with the validation errors if the request is
    # invalid.
    submit_job_response = api.submit_jobs_v3(submit_request)
    print(submit_job_response)
