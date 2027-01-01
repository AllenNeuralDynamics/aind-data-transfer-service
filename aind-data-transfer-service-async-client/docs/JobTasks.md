# JobTasks

Model for what is rendered to the user for each task.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**dag_id** | **str** |  | [optional] 
**job_id** | **str** |  | [optional] 
**task_id** | **str** |  | [optional] 
**try_number** | **int** |  | [optional] 
**task_state** | **str** |  | [optional] 
**priority_weight** | **int** |  | [optional] 
**map_index** | **int** |  | [optional] 
**submit_time** | **datetime** |  | [optional] 
**start_time** | **datetime** |  | [optional] 
**end_time** | **datetime** |  | [optional] 
**duration** | [**Duration**](Duration.md) |  | [optional] 
**comment** | **str** |  | [optional] 

## Example

```python
from aind_data_transfer_service_async_client.models.job_tasks import JobTasks

# TODO update the JSON string below
json = "{}"
# create an instance of JobTasks from a JSON string
job_tasks_instance = JobTasks.from_json(json)
# print the JSON string representation of the object
print(JobTasks.to_json())

# convert the object into a dict
job_tasks_dict = job_tasks_instance.to_dict()
# create an instance of JobTasks from a dict
job_tasks_from_dict = JobTasks.from_dict(job_tasks_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


