# FipPlatform

Model FIP.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] [default to 'Frame-projected independent-fiber photometry platform']
**abbreviation** | **str** |  | [optional] [default to 'FIP']

## Example

```python
from aind_data_transfer_service_async_client.models.fip_platform import FipPlatform

# TODO update the JSON string below
json = "{}"
# create an instance of FipPlatform from a JSON string
fip_platform_instance = FipPlatform.from_json(json)
# print the JSON string representation of the object
print(FipPlatform.to_json())

# convert the object into a dict
fip_platform_dict = fip_platform_instance.to_dict()
# create an instance of FipPlatform from a dict
fip_platform_from_dict = FipPlatform.from_dict(fip_platform_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


