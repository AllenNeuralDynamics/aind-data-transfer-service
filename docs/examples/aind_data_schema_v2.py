"""
This example demonstrates how to upload a dataset that uses
aind-data-schema v2 metadata. This includes:
- custom configs for registering the raw asset to DocDB and Code Ocean
- custom configs for the Code Ocean pipeline monitor capsule

It is recommended to specify a job_type to set these configs.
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
job_type = "default"

acq_datetime = datetime(2023, 4, 3, 18, 17, 7)

# As default, compression won't be run.
ecephys_task = dict(
    job_settings={
        "input_source": (
            "/allen/aind/scratch/svc_aind_upload/test_data_sets/"
            "ecephys/655019_2023-04-03_18-17-07"
        )
    }
)

modality_transformation_settings = {"ecephys": ecephys_task}

# Please specify the release of the aind_metadata_mapper to use
aind_metadata_mapper_version = "1.1.0"

# Runs the aind_metadata_mapper.gather_metadata module
gather_preliminary_metadata = dict(
    image_version=aind_metadata_mapper_version,
    job_settings={
        "metadata_dir": (
            "/allen/aind/scratch/svc_aind_upload/test_data_sets/"
            "ecephys/655019_2023-04-03_18-17-07"
        ),
        # Optionally specify any additional aind-metadata-mapper job settings
        # Ideally, these are set in a custom job_type.
        # "data_description_settings": {
        #     "tags": ["foo"]
        # },
        # "instrument_settings": {
        #     "instrument_id": "13A"
        # },
    },
)

# Runs the aind_metadata_mapper.gather_processing_job module
gather_final_metadata = dict(
    image_version=aind_metadata_mapper_version,
    command_script=(
        "#!/bin/bash \nsingularity exec --cleanenv "
        "docker://%IMAGE:%IMAGE_VERSION "
        "python -m aind_metadata_mapper.gather_processing_job "
        "--job-settings ' %JOB_SETTINGS '"
    ),
)

# Set docdb_version to register assets to the v2 docdb metadata collection
docdb_version = "v2"

register_data_asset = dict(job_settings={"docdb_version": docdb_version})
get_codeocean_asset_id = dict(job_settings={"docdb_version": docdb_version})

# For extra validation on the pipeline_monitor_settings field, you can import
# the pydantic model by pip installing aind-codeocean-pipeline-monitor
# and importing aind_codeocean_pipeline_monitor.models.PipelineMonitorSettings.
# We provide a default pipeline monitor capsule id, but you can
# override it by uncommenting the pipeline_monitor_capsule_id key.

target = None
# For capturing results to external bucket, set target.
# target = {"aws": {"bucket": "aind-open-data-dev-u5u0i5"}}  # For testing
# target = {"aws": {"bucket": "aind-open-data"}}  # For production

# To register captured results to the v2 docdb collection:
# docdb_settings = {
#     "docdb_api_gateway": "api.allenneuraldynamics-test.org",
#     "docdb_version": "v2",
#     "results_bucket": "codeocean-s3datasetsbucket-eg0euwi4ez6z",
# }
docdb_settings = {
    "docdb_api_gateway": "api.allenneuraldynamics.org",
    "docdb_version": docdb_version,
    "results_bucket": "codeocean-s3datasetsbucket-1u41qdg42ur9",
}

ecephys_codeocean_pipeline_settings = dict(
    skip_task=False,
    job_settings={
        # "pipeline_monitor_capsule_id": ...,
        "pipeline_monitor_settings": {
            "run_params": {
                "capsule_id": "87cbe6ce-9b38-4266-8d4a-62f0e23ba2d6",
            },
            "capture_settings": {
                "target": target,
                "permissions": {"everyone": "viewer"},
                "tags": ["derived", "test"],
                "custom_metadata": {
                    "data level": "derived",
                },
                "process_name_suffix": "test",
                "docdb_settings": docdb_settings,
            },
        },
    },
)

# You can specify one pipeline per modality:
codeocean_pipeline_settings = {"ecephys": ecephys_codeocean_pipeline_settings}


upload_job_configs_v2 = dict(
    job_type=job_type,
    project_name="Ephys Platform",
    modalities=[Modality.ECEPHYS.model_dump(mode="json")],
    subject_id="655019",
    acq_datetime=acq_datetime,
    tasks={
        "modality_transformation_settings": modality_transformation_settings,
        "gather_preliminary_metadata": gather_preliminary_metadata,
        "gather_final_metadata": gather_final_metadata,
        "register_data_asset": register_data_asset,
        "get_codeocean_asset_id": get_codeocean_asset_id,
        "codeocean_pipeline_settings": codeocean_pipeline_settings,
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
