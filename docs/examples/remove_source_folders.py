"""
WARNING: This deletes raw data. Please use caution.
This example demonstrates how to remove the source folders after the data
has been uploaded to S3.
"""

from datetime import datetime

from aind_data_schema_models.modalities import Modality
from aind_data_transfer_service_client import (
    ApiClient,
    Configuration,
    DefaultApi,
    SubmitJobRequestV2,
)

# The job_type contains the default settings for compression and Code Ocean
# pipelines.
job_type = "ecephys"

acq_datetime = datetime(2023, 4, 3, 18, 17, 7)

remove_source_folders = dict(skip_task=False)

ecephys_task = dict(
    job_settings={
        "input_source": (
            "/allen/aind/scratch/svc_aind_upload/test_data_sets/"
            "ecephys/655019_2023-04-03_18-17-07"
        )
    }
)

modality_transformation_settings = {"ecephys": ecephys_task}

gather_preliminary_metadata = dict(
    job_settings={
        "metadata_dir": (
            "/allen/aind/scratch/svc_aind_upload/test_data_sets/"
            "ecephys/655019_2023-04-03_18-17-07"
        )
    }
)


upload_job_configs_v2 = dict(
    job_type=job_type,
    project_name="Ephys Platform",
    modalities=[Modality.ECEPHYS.model_dump(mode="json")],
    subject_id="655019",
    acq_datetime=acq_datetime,
    tasks={
        "modality_transformation_settings": modality_transformation_settings,
        "gather_preliminary_metadata": gather_preliminary_metadata,
        "remove_source_folders": remove_source_folders,
    },
)

# Please provide your email to receive notifications about the job status.
user_email = "user@example.com"

submit_request_v2 = SubmitJobRequestV2.from_dict(
    dict(
        user_email=user_email,
        upload_jobs=[upload_job_configs_v2],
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
    submit_job_response = api.submit_jobs(submit_request_v2)
    print(submit_job_response)
