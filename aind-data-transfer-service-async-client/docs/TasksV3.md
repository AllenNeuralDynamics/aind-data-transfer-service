# TasksV3

Settings for each step. Steps that aren't set use the presets.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**create_staging_folder** | [**TaskV3**](TaskV3.md) |  | [optional] 
**gather_metadata** | [**TaskV3**](TaskV3.md) |  | [optional] 
**preprocessing** | [**TaskV3**](TaskV3.md) |  | [optional] 
**sanity_check** | [**TaskV3**](TaskV3.md) |  | [optional] 
**processing** | [**FanOutTaskV3**](FanOutTaskV3.md) |  | 
**post_processing** | [**TaskV3**](TaskV3.md) |  | [optional] 
**upload** | [**TaskV3**](TaskV3.md) |  | [optional] 
**post_upload** | [**TaskV3**](TaskV3.md) |  | [optional] 
**trigger_pipelines** | [**FanOutTaskV3**](FanOutTaskV3.md) |  | 
**cleanup** | [**TaskV3**](TaskV3.md) |  | [optional] 

## Example

```python
from aind_data_transfer_service_async_client.models.tasks_v3 import TasksV3

# TODO update the JSON string below
json = "{}"
# create an instance of TasksV3 from a JSON string
tasks_v3_instance = TasksV3.from_json(json)
# print the JSON string representation of the object
print(TasksV3.to_json())

# convert the object into a dict
tasks_v3_dict = tasks_v3_instance.to_dict()
# create an instance of TasksV3 from a dict
tasks_v3_from_dict = TasksV3.from_dict(tasks_v3_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


