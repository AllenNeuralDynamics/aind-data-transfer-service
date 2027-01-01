# CancelJobResponse

Response from canceling a job.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**message** | **str** |  | 
**data** | **Dict[str, object]** |  | 

## Example

```python
from aind_data_transfer_service_async_client.models.cancel_job_response import CancelJobResponse

# TODO update the JSON string below
json = "{}"
# create an instance of CancelJobResponse from a JSON string
cancel_job_response_instance = CancelJobResponse.from_json(json)
# print the JSON string representation of the object
print(CancelJobResponse.to_json())

# convert the object into a dict
cancel_job_response_dict = cancel_job_response_instance.to_dict()
# create an instance of CancelJobResponse from a dict
cancel_job_response_from_dict = CancelJobResponse.from_dict(cancel_job_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


