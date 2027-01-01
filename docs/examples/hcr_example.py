"""This example demonstrates how to submit an HCR job."""

from datetime import datetime

from aind_data_schema_models.modalities import Modality
from aind_data_transfer_service_client import (
    ApiClient,
    Configuration,
    DefaultApi,
    SubmitJobRequestV2,
)

job_type = "HCR"

acq_datetime = datetime(2025, 3, 10, 12, 0, 9)

num_of_partitions: int = 4

# Add custom job_settings for the hcr image python command.
spim_task = dict(
    image_resources={"array": f"0-{num_of_partitions - 1}"},
    job_settings={
        "input_source": (
            "/allen/aind/scratch/svc_aind_upload/test_data_sets/"
            "HCR_772646_2025-03-10_12-00-00"
        ),
        "num_of_partitions": num_of_partitions,
    },
)

modality_settings = {
    Modality.SPIM.abbreviation: spim_task,
}

gather_preliminary_metadata = dict(
    job_settings={
        "metadata_dir": (
            "/allen/aind/scratch/svc_aind_upload/test_data_sets/"
            "HCR_772646_2025-03-10_12-00-00"
        )
    }
)

# The job_type loads defaults settings from AWS Parameter Store
upload_job_configs_v2 = dict(
    job_type=job_type,
    s3_bucket="open",
    project_name="MSMA Platform",
    modalities=[Modality.SPIM.model_dump(mode="json")],
    subject_id="772646",
    acq_datetime=acq_datetime,
    tasks={
        "modality_transformation_settings": modality_settings,
        "gather_preliminary_metadata": gather_preliminary_metadata,
    },
)

upload_jobs = [upload_job_configs_v2]

# Please provide your email to receive notifications about the job status.
user_email = "user@example.com"

submit_request = SubmitJobRequestV2.from_dict(
    dict(
        user_email=user_email,
        upload_jobs=upload_jobs,
    )
)

# Please use the production server for submitting jobs and the dev server
# for running tests. The client uses the production server by default.
# configuration = Configuration()
configuration = Configuration(server_index=1)  # For testing

with ApiClient(configuration) as api_client:
    api = DefaultApi(api_client)
    # Raises an ApiException with the validation errors if the request is
    # invalid.
    submit_job_response = api.submit_jobs(submit_request)
    print(submit_job_response)
