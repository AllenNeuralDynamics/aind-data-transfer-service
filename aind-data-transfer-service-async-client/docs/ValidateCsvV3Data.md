# ValidateCsvV3Data

v2 or v3 jobs parsed from a csv or xlsx file, and any errors.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**transfer_version** | **str** | Version of the jobs. Null if the file type or transfer_version is invalid. | 
**jobs** | **List[Dict[str, object]]** |  | 
**errors** | **List[str]** |  | 

## Example

```python
from aind_data_transfer_service_async_client.models.validate_csv_v3_data import ValidateCsvV3Data

# TODO update the JSON string below
json = "{}"
# create an instance of ValidateCsvV3Data from a JSON string
validate_csv_v3_data_instance = ValidateCsvV3Data.from_json(json)
# print the JSON string representation of the object
print(ValidateCsvV3Data.to_json())

# convert the object into a dict
validate_csv_v3_data_dict = validate_csv_v3_data_instance.to_dict()
# create an instance of ValidateCsvV3Data from a dict
validate_csv_v3_data_from_dict = ValidateCsvV3Data.from_dict(validate_csv_v3_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


