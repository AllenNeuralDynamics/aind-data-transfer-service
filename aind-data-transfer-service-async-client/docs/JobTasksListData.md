# JobTasksListData

Tasks of a job.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**params** | **Dict[str, object]** |  | 
**total_entries** | **int** |  | 
**job_tasks_list** | [**List[JobTasks]**](JobTasks.md) |  | 

## Example

```python
from aind_data_transfer_service_async_client.models.job_tasks_list_data import JobTasksListData

# TODO update the JSON string below
json = "{}"
# create an instance of JobTasksListData from a JSON string
job_tasks_list_data_instance = JobTasksListData.from_json(json)
# print the JSON string representation of the object
print(JobTasksListData.to_json())

# convert the object into a dict
job_tasks_list_data_dict = job_tasks_list_data_instance.to_dict()
# create an instance of JobTasksListData from a dict
job_tasks_list_data_from_dict = JobTasksListData.from_dict(job_tasks_list_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


