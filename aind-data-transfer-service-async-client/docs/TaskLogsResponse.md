# TaskLogsResponse

Response from getting the logs of a task.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**message** | **str** |  | 
**data** | [**TaskLogsData**](TaskLogsData.md) |  | 

## Example

```python
from aind_data_transfer_service_async_client.models.task_logs_response import TaskLogsResponse

# TODO update the JSON string below
json = "{}"
# create an instance of TaskLogsResponse from a JSON string
task_logs_response_instance = TaskLogsResponse.from_json(json)
# print the JSON string representation of the object
print(TaskLogsResponse.to_json())

# convert the object into a dict
task_logs_response_dict = task_logs_response_instance.to_dict()
# create an instance of TaskLogsResponse from a dict
task_logs_response_from_dict = TaskLogsResponse.from_dict(task_logs_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


