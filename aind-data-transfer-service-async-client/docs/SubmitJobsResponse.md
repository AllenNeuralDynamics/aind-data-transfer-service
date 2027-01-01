# SubmitJobsResponse

Response from submitting a job request.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**message** | **str** |  | 
**data** | [**SubmitJobsData**](SubmitJobsData.md) |  | 

## Example

```python
from aind_data_transfer_service_async_client.models.submit_jobs_response import SubmitJobsResponse

# TODO update the JSON string below
json = "{}"
# create an instance of SubmitJobsResponse from a JSON string
submit_jobs_response_instance = SubmitJobsResponse.from_json(json)
# print the JSON string representation of the object
print(SubmitJobsResponse.to_json())

# convert the object into a dict
submit_jobs_response_dict = submit_jobs_response_instance.to_dict()
# create an instance of SubmitJobsResponse from a dict
submit_jobs_response_from_dict = SubmitJobsResponse.from_dict(submit_jobs_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


