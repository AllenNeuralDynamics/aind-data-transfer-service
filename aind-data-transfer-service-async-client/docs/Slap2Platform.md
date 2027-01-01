# Slap2Platform

Model SLAP2.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] [default to 'SLAP2 platform']
**abbreviation** | **str** |  | [optional] [default to 'SLAP2']

## Example

```python
from aind_data_transfer_service_async_client.models.slap2_platform import Slap2Platform

# TODO update the JSON string below
json = "{}"
# create an instance of Slap2Platform from a JSON string
slap2_platform_instance = Slap2Platform.from_json(json)
# print the JSON string representation of the object
print(Slap2Platform.to_json())

# convert the object into a dict
slap2_platform_dict = slap2_platform_instance.to_dict()
# create an instance of Slap2Platform from a dict
slap2_platform_from_dict = Slap2Platform.from_dict(slap2_platform_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


