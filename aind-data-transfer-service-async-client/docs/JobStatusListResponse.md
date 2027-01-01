# JobStatusListResponse

Response from listing job statuses.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**message** | **str** |  | 
**data** | [**JobStatusListData**](JobStatusListData.md) |  | 

## Example

```python
from aind_data_transfer_service_async_client.models.job_status_list_response import JobStatusListResponse

# TODO update the JSON string below
json = "{}"
# create an instance of JobStatusListResponse from a JSON string
job_status_list_response_instance = JobStatusListResponse.from_json(json)
# print the JSON string representation of the object
print(JobStatusListResponse.to_json())

# convert the object into a dict
job_status_list_response_dict = job_status_list_response_instance.to_dict()
# create an instance of JobStatusListResponse from a dict
job_status_list_response_from_dict = JobStatusListResponse.from_dict(job_status_list_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


