# SmartspimPlatform

Model SmartSPIM.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] [default to 'SmartSPIM platform']
**abbreviation** | **str** |  | [optional] [default to 'SmartSPIM']

## Example

```python
from aind_data_transfer_service_async_client.models.smartspim_platform import SmartspimPlatform

# TODO update the JSON string below
json = "{}"
# create an instance of SmartspimPlatform from a JSON string
smartspim_platform_instance = SmartspimPlatform.from_json(json)
# print the JSON string representation of the object
print(SmartspimPlatform.to_json())

# convert the object into a dict
smartspim_platform_dict = smartspim_platform_instance.to_dict()
# create an instance of SmartspimPlatform from a dict
smartspim_platform_from_dict = SmartspimPlatform.from_dict(smartspim_platform_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


