"""
This example demonstrates how to change the settings of a step in a v3 job,
such as requesting more Slurm resources or adding metadata tags. Settings set
here are merged on top of the job type or step preset.
"""

from aind_data_transfer_service_client import (
    ApiClient,
    Configuration,
    DefaultApi,
    SubmitJobRequestV3,
)

data_root = (
    "/allen/aind/scratch/svc_aind_upload/test_data_sets/"
    "ecephys/655019_2023-04-03_18-17-07"
)

upload_job = {
    "job_type": "ecephys",
    "data_root": data_root,
    "tasks": {
        "gather_metadata": {
            # job_settings are passed to the step's command, here the
            # aind-metadata-mapper GatherMetadataJob.
            "job_settings": {"data_description_settings": {"tags": ["test"]}}
        },
        "processing": {
            "modalities": ["ecephys"],
            # If a job needs more Slurm resources, they can be defined here.
            # For extra validation, you can pip install aind-slurm-rest-v2
            # and use aind_slurm_rest_v2.models.v0040_job_desc_msg.
            "ecephys": {
                "image_resources": {
                    "memory_per_cpu": {"set": True, "number": 6000},  # In MB
                    "minimum_cpus_per_node": 6,
                    "time_limit": {"set": True, "number": 240},  # In minutes
                }
            },
        },
        "trigger_pipelines": {"modalities": ["ecephys"]},
        # Skip a whole step.
        "post_processing": {"skip_task": True},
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
