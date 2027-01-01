# ConfocalPlatform

Model confocal.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] [default to 'Confocal microscopy platform']
**abbreviation** | **str** |  | [optional] [default to 'confocal']

## Example

```python
from aind_data_transfer_service_async_client.models.confocal_platform import ConfocalPlatform

# TODO update the JSON string below
json = "{}"
# create an instance of ConfocalPlatform from a JSON string
confocal_platform_instance = ConfocalPlatform.from_json(json)
# print the JSON string representation of the object
print(ConfocalPlatform.to_json())

# convert the object into a dict
confocal_platform_dict = confocal_platform_instance.to_dict()
# create an instance of ConfocalPlatform from a dict
confocal_platform_from_dict = ConfocalPlatform.from_dict(confocal_platform_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


