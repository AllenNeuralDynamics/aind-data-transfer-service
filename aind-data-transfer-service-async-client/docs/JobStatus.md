# JobStatus

Model for what we want to render to the user.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**dag_id** | **str** |  | [optional] 
**end_time** | **datetime** |  | [optional] 
**job_id** | **str** |  | [optional] 
**job_state** | **str** |  | [optional] 
**name** | **str** |  | [optional] 
**job_type** | **str** |  | [optional] 
**comment** | **str** |  | [optional] 
**start_time** | **datetime** |  | [optional] 
**submit_time** | **datetime** |  | [optional] 

## Example

```python
from aind_data_transfer_service_async_client.models.job_status import JobStatus

# TODO update the JSON string below
json = "{}"
# create an instance of JobStatus from a JSON string
job_status_instance = JobStatus.from_json(json)
# print the JSON string representation of the object
print(JobStatus.to_json())

# convert the object into a dict
job_status_dict = job_status_instance.to_dict()
# create an instance of JobStatus from a dict
job_status_from_dict = JobStatus.from_dict(job_status_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


