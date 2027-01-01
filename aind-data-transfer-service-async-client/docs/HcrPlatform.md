# HcrPlatform

Model HCR.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] [default to 'Hybridization chain reaction platform']
**abbreviation** | **str** |  | [optional] [default to 'HCR']

## Example

```python
from aind_data_transfer_service_async_client.models.hcr_platform import HcrPlatform

# TODO update the JSON string below
json = "{}"
# create an instance of HcrPlatform from a JSON string
hcr_platform_instance = HcrPlatform.from_json(json)
# print the JSON string representation of the object
print(HcrPlatform.to_json())

# convert the object into a dict
hcr_platform_dict = hcr_platform_instance.to_dict()
# create an instance of HcrPlatform from a dict
hcr_platform_from_dict = HcrPlatform.from_dict(hcr_platform_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


