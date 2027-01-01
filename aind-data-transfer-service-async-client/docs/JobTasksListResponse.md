# JobTasksListResponse

Response from listing the tasks of a job.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**message** | **str** |  | 
**data** | [**JobTasksListData**](JobTasksListData.md) |  | 

## Example

```python
from aind_data_transfer_service_async_client.models.job_tasks_list_response import JobTasksListResponse

# TODO update the JSON string below
json = "{}"
# create an instance of JobTasksListResponse from a JSON string
job_tasks_list_response_instance = JobTasksListResponse.from_json(json)
# print the JSON string representation of the object
print(JobTasksListResponse.to_json())

# convert the object into a dict
job_tasks_list_response_dict = job_tasks_list_response_instance.to_dict()
# create an instance of JobTasksListResponse from a dict
job_tasks_list_response_from_dict = JobTasksListResponse.from_dict(job_tasks_list_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


