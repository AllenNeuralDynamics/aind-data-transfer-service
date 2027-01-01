# ValidateCsvData

Jobs parsed from a csv or xlsx file, and any errors.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**jobs** | **List[Optional[Dict[str, object]]]** |  | 
**errors** | **List[str]** |  | 

## Example

```python
from aind_data_transfer_service_async_client.models.validate_csv_data import ValidateCsvData

# TODO update the JSON string below
json = "{}"
# create an instance of ValidateCsvData from a JSON string
validate_csv_data_instance = ValidateCsvData.from_json(json)
# print the JSON string representation of the object
print(ValidateCsvData.to_json())

# convert the object into a dict
validate_csv_data_dict = validate_csv_data_instance.to_dict()
# create an instance of ValidateCsvData from a dict
validate_csv_data_from_dict = ValidateCsvData.from_dict(validate_csv_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


