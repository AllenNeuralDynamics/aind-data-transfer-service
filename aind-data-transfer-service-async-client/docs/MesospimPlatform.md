# MesospimPlatform

Model mesoSPIM.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] [default to 'MesoSPIM platform']
**abbreviation** | **str** |  | [optional] [default to 'mesoSPIM']

## Example

```python
from aind_data_transfer_service_async_client.models.mesospim_platform import MesospimPlatform

# TODO update the JSON string below
json = "{}"
# create an instance of MesospimPlatform from a JSON string
mesospim_platform_instance = MesospimPlatform.from_json(json)
# print the JSON string representation of the object
print(MesospimPlatform.to_json())

# convert the object into a dict
mesospim_platform_dict = mesospim_platform_instance.to_dict()
# create an instance of MesospimPlatform from a dict
mesospim_platform_from_dict = MesospimPlatform.from_dict(mesospim_platform_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


