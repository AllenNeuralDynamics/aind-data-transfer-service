# ValidateJsonData

Submitted and validated job request.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**version** | **str** |  | 
**model_json** | **Dict[str, object]** |  | 
**validated_model_json** | **Dict[str, object]** |  | 

## Example

```python
from aind_data_transfer_service_async_client.models.validate_json_data import ValidateJsonData

# TODO update the JSON string below
json = "{}"
# create an instance of ValidateJsonData from a JSON string
validate_json_data_instance = ValidateJsonData.from_json(json)
# print the JSON string representation of the object
print(ValidateJsonData.to_json())

# convert the object into a dict
validate_json_data_dict = validate_json_data_instance.to_dict()
# create an instance of ValidateJsonData from a dict
validate_json_data_from_dict = ValidateJsonData.from_dict(validate_json_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


