# Spim

Model SPIM

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] [default to 'Selective plane illumination microscopy']
**abbreviation** | **str** |  | [optional] [default to 'SPIM']

## Example

```python
from aind_data_transfer_service_async_client.models.spim import Spim

# TODO update the JSON string below
json = "{}"
# create an instance of Spim from a JSON string
spim_instance = Spim.from_json(json)
# print the JSON string representation of the object
print(Spim.to_json())

# convert the object into a dict
spim_dict = spim_instance.to_dict()
# create an instance of Spim from a dict
spim_from_dict = Spim.from_dict(spim_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


