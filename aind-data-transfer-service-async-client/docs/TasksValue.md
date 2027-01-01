# TasksValue


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**skip_task** | **bool** | Skip running this task. If true, only task_id and skip_step are required. | [optional] [default to False]
**image** | **str** | Name of docker image to run | [optional] 
**image_version** | **str** | Version of docker image to run | [optional] 
**image_resources** | **Dict[str, object]** | Slurm environment. Must be json serializable. | [optional] 
**job_settings** | **Dict[str, object]** | Slurm environment. Must be json serializable. | [optional] 
**command_script** | **str** |              Command script to run. A few strings may be replaced:             %JOB_SETTINGS: This will be replaced with json.dumps(job_settings)             %OUTPUT_LOCATION: Output location such as a local directory             %S3_LOCATION: Location of S3 where to upload data to             %INPUT_SOURCE: If a job requires a dynamic input source,              then this may be replaced.             %IMAGE: The containerized image.             %IMAGE_VERSION: The image version.             %ENV_FILE: An environment file location, such as aws configs.              | [optional] 

## Example

```python
from aind_data_transfer_service_async_client.models.tasks_value import TasksValue

# TODO update the JSON string below
json = "{}"
# create an instance of TasksValue from a JSON string
tasks_value_instance = TasksValue.from_json(json)
# print the JSON string representation of the object
print(TasksValue.to_json())

# convert the object into a dict
tasks_value_dict = tasks_value_instance.to_dict()
# create an instance of TasksValue from a dict
tasks_value_from_dict = TasksValue.from_dict(tasks_value_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


