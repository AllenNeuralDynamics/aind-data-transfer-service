# Icephys

Model icephys

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] [default to 'Intracellular electrophysiology']
**abbreviation** | **str** |  | [optional] [default to 'icephys']

## Example

```python
from aind_data_transfer_service_async_client.models.icephys import Icephys

# TODO update the JSON string below
json = "{}"
# create an instance of Icephys from a JSON string
icephys_instance = Icephys.from_json(json)
# print the JSON string representation of the object
print(Icephys.to_json())

# convert the object into a dict
icephys_dict = icephys_instance.to_dict()
# create an instance of Icephys from a dict
icephys_from_dict = Icephys.from_dict(icephys_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


