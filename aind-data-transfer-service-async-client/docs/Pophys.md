# Pophys

Model pophys

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] [default to 'Planar optical physiology']
**abbreviation** | **str** |  | [optional] [default to 'pophys']

## Example

```python
from aind_data_transfer_service_async_client.models.pophys import Pophys

# TODO update the JSON string below
json = "{}"
# create an instance of Pophys from a JSON string
pophys_instance = Pophys.from_json(json)
# print the JSON string representation of the object
print(Pophys.to_json())

# convert the object into a dict
pophys_dict = pophys_instance.to_dict()
# create an instance of Pophys from a dict
pophys_from_dict = Pophys.from_dict(pophys_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


