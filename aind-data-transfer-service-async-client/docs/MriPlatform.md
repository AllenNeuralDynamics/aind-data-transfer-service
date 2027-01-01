# MriPlatform

Model MRI.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] [default to 'Magnetic resonance imaging platform']
**abbreviation** | **str** |  | [optional] [default to 'MRI']

## Example

```python
from aind_data_transfer_service_async_client.models.mri_platform import MriPlatform

# TODO update the JSON string below
json = "{}"
# create an instance of MriPlatform from a JSON string
mri_platform_instance = MriPlatform.from_json(json)
# print the JSON string representation of the object
print(MriPlatform.to_json())

# convert the object into a dict
mri_platform_dict = mri_platform_instance.to_dict()
# create an instance of MriPlatform from a dict
mri_platform_from_dict = MriPlatform.from_dict(mri_platform_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


