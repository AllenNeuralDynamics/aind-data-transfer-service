# ValidateCsvV3Response

Response from validating a csv or xlsx file of v2 or v3 jobs.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**message** | **str** |  | 
**data** | [**ValidateCsvV3Data**](ValidateCsvV3Data.md) |  | 

## Example

```python
from aind_data_transfer_service_async_client.models.validate_csv_v3_response import ValidateCsvV3Response

# TODO update the JSON string below
json = "{}"
# create an instance of ValidateCsvV3Response from a JSON string
validate_csv_v3_response_instance = ValidateCsvV3Response.from_json(json)
# print the JSON string representation of the object
print(ValidateCsvV3Response.to_json())

# convert the object into a dict
validate_csv_v3_response_dict = validate_csv_v3_response_instance.to_dict()
# create an instance of ValidateCsvV3Response from a dict
validate_csv_v3_response_from_dict = ValidateCsvV3Response.from_dict(validate_csv_v3_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


