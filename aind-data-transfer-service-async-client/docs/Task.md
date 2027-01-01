# Task

Configuration for a task run during a data transfer upload job.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**skip_task** | **bool** | Skip running this task. If true, only task_id and skip_step are required. | [optional] [default to False]
**image** | **str** | Name of docker image to run | [optional] 
**image_version** | **str** | Name of docker image to run | [optional] 
**image_resources** | **Dict[str, object]** | Slurm environment. Must be json serializable. | [optional] 
**job_settings** | **Dict[str, object]** | Slurm environment. Must be json serializable. | [optional] 
**command_script** | **str** | Name of docker image to run | [optional] 

## Example

```python
from aind_data_transfer_service_async_client.models.task import Task

# TODO update the JSON string below
json = "{}"
# create an instance of Task from a JSON string
task_instance = Task.from_json(json)
# print the JSON string representation of the object
print(Task.to_json())

# convert the object into a dict
task_dict = task_instance.to_dict()
# create an instance of Task from a dict
task_from_dict = Task.from_dict(task_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


