# ValidateCsvResponse

Response from validating a csv or xlsx file.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**message** | **str** |  | 
**data** | [**ValidateCsvData**](ValidateCsvData.md) |  | 

## Example

```python
from aind_data_transfer_service_async_client.models.validate_csv_response import ValidateCsvResponse

# TODO update the JSON string below
json = "{}"
# create an instance of ValidateCsvResponse from a JSON string
validate_csv_response_instance = ValidateCsvResponse.from_json(json)
# print the JSON string representation of the object
print(ValidateCsvResponse.to_json())

# convert the object into a dict
validate_csv_response_dict = validate_csv_response_instance.to_dict()
# create an instance of ValidateCsvResponse from a dict
validate_csv_response_from_dict = ValidateCsvResponse.from_dict(validate_csv_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


