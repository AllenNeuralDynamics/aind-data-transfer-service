# Ecephys

Model ecephys

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] [default to 'Extracellular electrophysiology']
**abbreviation** | **str** |  | [optional] [default to 'ecephys']

## Example

```python
from aind_data_transfer_service_async_client.models.ecephys import Ecephys

# TODO update the JSON string below
json = "{}"
# create an instance of Ecephys from a JSON string
ecephys_instance = Ecephys.from_json(json)
# print the JSON string representation of the object
print(Ecephys.to_json())

# convert the object into a dict
ecephys_dict = ecephys_instance.to_dict()
# create an instance of Ecephys from a dict
ecephys_from_dict = Ecephys.from_dict(ecephys_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


