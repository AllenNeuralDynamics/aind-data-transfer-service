# TaskV3

Settings for one step of a v3 job. Unset fields come from the presets.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**skip_task** | **bool** | Skip this step for every modality. | [optional] 
**image** | **str** | Name of docker image to run | [optional] 
**image_version** | **str** | Name of docker image to run | [optional] 
**image_resources** | **Dict[str, object]** | Slurm environment. Must be json serializable. | [optional] 
**job_settings** | **Dict[str, object]** | Slurm environment. Must be json serializable. | [optional] 
**command_script** | **str** | Name of docker image to run | [optional] 
**step_preset** | **str** | Name of docker image to run | [optional] 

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


