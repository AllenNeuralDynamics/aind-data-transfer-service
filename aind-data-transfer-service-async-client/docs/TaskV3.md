# TaskV3

Settings for one step of a v3 job. Unset fields come from the presets.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**skip_task** | **bool** | Skip this step for every modality. | [optional] 
**image** | **str** | Name of docker image to run | [optional] 
**image_version** | **str** | Version of docker image to run | [optional] 
**image_resources** | **Dict[str, object]** | Slurm environment. Must be json serializable. | [optional] 
**job_settings** | **Dict[str, object]** | Settings for the job. | [optional] 
**command_script** | **str** |              Command script to run. A few strings may be replaced:             %JOB_SETTINGS: This will be replaced with json.dumps(job_settings)             %OUTPUT_LOCATION: Output location such as a local directory             %S3_LOCATION: Location of S3 where to upload data to             %INPUT_SOURCE: If a job requires a dynamic input source,              then this may be replaced.             %IMAGE: The containerized image.             %IMAGE_VERSION: The image version.             %ENV_FILE: An environment file location, such as aws configs.              | [optional] 
**step_preset** | **str** | Name of project | [optional] 

## Example

```python
from aind_data_transfer_service_async_client.models.task_v3 import TaskV3

# TODO update the JSON string below
json = "{}"
# create an instance of TaskV3 from a JSON string
task_v3_instance = TaskV3.from_json(json)
# print the JSON string representation of the object
print(TaskV3.to_json())

# convert the object into a dict
task_v3_dict = task_v3_instance.to_dict()
# create an instance of TaskV3 from a dict
task_v3_from_dict = TaskV3.from_dict(task_v3_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


