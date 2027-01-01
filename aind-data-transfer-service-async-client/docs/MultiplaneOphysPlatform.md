# MultiplaneOphysPlatform

Model multiplane-ophys.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] [default to 'Multiplane optical physiology platform']
**abbreviation** | **str** |  | [optional] [default to 'multiplane-ophys']

## Example

```python
from aind_data_transfer_service_async_client.models.multiplane_ophys_platform import MultiplaneOphysPlatform

# TODO update the JSON string below
json = "{}"
# create an instance of MultiplaneOphysPlatform from a JSON string
multiplane_ophys_platform_instance = MultiplaneOphysPlatform.from_json(json)
# print the JSON string representation of the object
print(MultiplaneOphysPlatform.to_json())

# convert the object into a dict
multiplane_ophys_platform_dict = multiplane_ophys_platform_instance.to_dict()
# create an instance of MultiplaneOphysPlatform from a dict
multiplane_ophys_platform_from_dict = MultiplaneOphysPlatform.from_dict(multiplane_ophys_platform_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


