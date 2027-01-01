# SinglePlaneOphysPlatform

Model single-plane-ophys.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] [default to 'Single-plane optical physiology platform']
**abbreviation** | **str** |  | [optional] [default to 'single-plane-ophys']

## Example

```python
from aind_data_transfer_service_async_client.models.single_plane_ophys_platform import SinglePlaneOphysPlatform

# TODO update the JSON string below
json = "{}"
# create an instance of SinglePlaneOphysPlatform from a JSON string
single_plane_ophys_platform_instance = SinglePlaneOphysPlatform.from_json(json)
# print the JSON string representation of the object
print(SinglePlaneOphysPlatform.to_json())

# convert the object into a dict
single_plane_ophys_platform_dict = single_plane_ophys_platform_instance.to_dict()
# create an instance of SinglePlaneOphysPlatform from a dict
single_plane_ophys_platform_from_dict = SinglePlaneOphysPlatform.from_dict(single_plane_ophys_platform_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


