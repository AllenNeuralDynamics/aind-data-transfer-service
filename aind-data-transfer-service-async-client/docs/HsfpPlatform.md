# HsfpPlatform

Model HSFP.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] [default to 'Hyperspectral fiber photometry platform']
**abbreviation** | **str** |  | [optional] [default to 'HSFP']

## Example

```python
from aind_data_transfer_service_async_client.models.hsfp_platform import HsfpPlatform

# TODO update the JSON string below
json = "{}"
# create an instance of HsfpPlatform from a JSON string
hsfp_platform_instance = HsfpPlatform.from_json(json)
# print the JSON string representation of the object
print(HsfpPlatform.to_json())

# convert the object into a dict
hsfp_platform_dict = hsfp_platform_instance.to_dict()
# create an instance of HsfpPlatform from a dict
hsfp_platform_from_dict = HsfpPlatform.from_dict(hsfp_platform_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


