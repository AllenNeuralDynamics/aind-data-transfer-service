"""
This example demonstrates how to pass in custom job_settings into the metadata
mapper package. It assumes a user has pip installed the aind-metadata-mapper
package. If there are dependency conflicts it may also be possible to use raw
dictionaries.
"""

from datetime import datetime

from aind_data_schema_models.modalities import Modality
from aind_data_transfer_service_client import (
    ApiClient,
    Configuration,
    DefaultApi,
    SubmitJobRequestV2,
)
from aind_metadata_mapper.bergamo.models import (
    JobSettings as BergamoSessionSettings,
)
from aind_metadata_mapper.models import (
    JobSettings as GatherMetadataJobSettings,
)
from aind_metadata_mapper.models import (
    SessionSettings,
)

# This job_type contains the default settings for compression and Code Ocean
# pipelines. We recommend creating a custom one for your experiments. Reach
# out to Scientific Computing for more information.
job_type = "default"

# acq_datetime = datetime(2025, 4, 25, 16, 41, 23)
acq_datetime = datetime(2020, 4, 25, 16, 41, 0)

# Compression settings. As job_type default, no compression will be performed.
pophys_task = dict(
    job_settings={
        "input_source": (
            "/allen/aind/scratch/svc_aind_upload/test_data_sets/bci/"
            "042525/042525/pophys"
        )
    }
)

modality_transformation_settings = {"pophys": pophys_task}

# 1. Define the JobSettings for the GatherMetadataJob in aind-metadata-mapper
bergamo_session_settings = BergamoSessionSettings(
    input_source=(
        "/allen/aind/scratch/svc_aind_upload/test_data_sets/bci/"
        "042525/042525/pophys"
    ),
    experimenter_full_name=["John Apple"],
    subject_id="784746",
    imaging_laser_wavelength=920,
    fov_imaging_depth=100,
    fov_targeted_structure="Primary Motor Cortex",
    notes="test upload",
)

# 2. Define SessionSettings object with defined job settings
session_settings = SessionSettings(job_settings=bergamo_session_settings)

# 3. Define GatherMetadataJobSettings with session_settings.
# %OUTPUT_LOCATION is a special string that will be replaced by the service
# with the correct staging location.
metadata_job_settings = GatherMetadataJobSettings(
    directory_to_write_to="%OUTPUT_LOCATION",
    session_settings=session_settings,
    metadata_dir=(
        "/allen/aind/scratch/svc_aind_upload/test_data_sets/bci/042525/042525"
    ),
)

gather_preliminary_metadata = dict(
    job_settings=metadata_job_settings.model_dump(
        mode="json", exclude_none=True
    )
)


upload_job_configs_v2 = dict(
    job_type=job_type,
    project_name="Brain Computer Interface",
    modalities=[Modality.POPHYS.model_dump(mode="json")],
    subject_id="784746",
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
