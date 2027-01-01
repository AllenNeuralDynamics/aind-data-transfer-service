"""
This example demonstrates how to upload a v3 job. The job_type presets fill in
the settings for each step, so only the data_root and modalities are needed.
"""

from aind_data_transfer_service_client import (
    ApiClient,
    Configuration,
    DefaultApi,
    SubmitJobRequestV3,
)

# Use a v3 job type from the Job Parameters page, or "custom" to set every
# step yourself.
job_type = "ecephys"

# The folder with the data to upload. Only one job can run for a folder at a
# time.
data_root = (
    "/allen/aind/scratch/svc_aind_upload/test_data_sets/"
    "ecephys/655019_2023-04-03_18-17-07"
)

upload_job = {
    "job_type": job_type,
    "data_root": data_root,
    "tasks": {
        # processing and trigger_pipelines run once for each modality listed.
        "processing": {"modalities": ["ecephys"]},
        "trigger_pipelines": {"modalities": ["ecephys"]},
    },
}

# Please provide your email to receive notifications about the job status.
# Notification types include: ["begin", "end", "fail", "retry", "all"]
# or provide an empty list to opt out.
submit_request = SubmitJobRequestV3.from_dict(
    {
        "user_email": "user@example.com",
        "email_notification_types": ["fail"],
        "upload_jobs": [upload_job],
    }
)

# Please use the production server for submitting jobs and the dev server
# for running tests. The client uses the production server by default.
# configuration = Configuration()
configuration = Configuration(server_index=1)  # For testing

with ApiClient(configuration) as api_client:
    api = DefaultApi(api_client)
    # Optionally, check the request first. Raises an ApiException with the
    # validation errors if the request is invalid.
    print(api.validate_json_v3(submit_request))
    submit_job_response = api.submit_jobs_v3(submit_request)
    print(submit_job_response)
