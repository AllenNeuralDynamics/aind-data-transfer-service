# ExaspimPlatform

Model exaSPIM.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] [default to 'ExaSPIM platform']
**abbreviation** | **str** |  | [optional] [default to 'exaSPIM']

## Example

```python
from aind_data_transfer_service_async_client.models.exaspim_platform import ExaspimPlatform

# TODO update the JSON string below
json = "{}"
# create an instance of ExaspimPlatform from a JSON string
exaspim_platform_instance = ExaspimPlatform.from_json(json)
# print the JSON string representation of the object
print(ExaspimPlatform.to_json())

# convert the object into a dict
exaspim_platform_dict = exaspim_platform_instance.to_dict()
# create an instance of ExaspimPlatform from a dict
exaspim_platform_from_dict = ExaspimPlatform.from_dict(exaspim_platform_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


