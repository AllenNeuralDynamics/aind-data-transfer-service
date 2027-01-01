# ValidateJsonResponse

Response from validating a job request.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**message** | **str** |  | 
**data** | [**ValidateJsonData**](ValidateJsonData.md) |  | 

## Example

```python
from aind_data_transfer_service_async_client.models.validate_json_response import ValidateJsonResponse

# TODO update the JSON string below
json = "{}"
# create an instance of ValidateJsonResponse from a JSON string
validate_json_response_instance = ValidateJsonResponse.from_json(json)
# print the JSON string representation of the object
print(ValidateJsonResponse.to_json())

# convert the object into a dict
validate_json_response_dict = validate_json_response_instance.to_dict()
# create an instance of ValidateJsonResponse from a dict
validate_json_response_from_dict = ValidateJsonResponse.from_dict(validate_json_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


