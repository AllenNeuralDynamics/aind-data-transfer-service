"""
This example demonstrates how to set custom Slurm settings to request
additional time for the compression step and additional memory.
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

# If a job is special and requires more slurm resources, then they can be
# defined here. For extra validation, you can pip install aind-slurm-rest-v2
# and import it as:
# from aind_slurm_rest_v2.models.v0040_job_desc_msg import V0040JobDescMsg

ecephys_task = dict(
    image_resources={
        "memory_per_cpu": {"set": True, "number": 6000},  # In MB
        "minimum_cpus_per_node": 6,
        "time_limit": {"set": True, "number": 240},  # In minutes
    },
    job_settings={
        "input_source": (
            "/allen/aind/scratch/svc_aind_upload/test_data_sets/"
            "ecephys/655019_2023-04-03_18-17-07"
        )
    },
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
