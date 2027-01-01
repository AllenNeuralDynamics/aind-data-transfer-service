# JobStatusListData

Jobs matching the query parameters.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**params** | **Dict[str, object]** |  | 
**total_entries** | **int** |  | 
**job_status_list** | [**List[JobStatus]**](JobStatus.md) |  | 

## Example

```python
from aind_data_transfer_service_async_client.models.job_status_list_data import JobStatusListData

# TODO update the JSON string below
json = "{}"
# create an instance of JobStatusListData from a JSON string
job_status_list_data_instance = JobStatusListData.from_json(json)
# print the JSON string representation of the object
print(JobStatusListData.to_json())

# convert the object into a dict
job_status_list_data_dict = job_status_list_data_instance.to_dict()
# create an instance of JobStatusListData from a dict
job_status_list_data_from_dict = JobStatusListData.from_dict(job_status_list_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


