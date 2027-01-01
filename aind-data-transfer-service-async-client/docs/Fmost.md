# Fmost

Model fMOST

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] [default to 'Fluorescence micro-optical sectioning tomography']
**abbreviation** | **str** |  | [optional] [default to 'fMOST']

## Example

```python
from aind_data_transfer_service_async_client.models.fmost import Fmost

# TODO update the JSON string below
json = "{}"
# create an instance of Fmost from a JSON string
fmost_instance = Fmost.from_json(json)
# print the JSON string representation of the object
print(Fmost.to_json())

# convert the object into a dict
fmost_dict = fmost_instance.to_dict()
# create an instance of Fmost from a dict
fmost_from_dict = Fmost.from_dict(fmost_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


