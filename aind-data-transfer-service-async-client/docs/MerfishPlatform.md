# MerfishPlatform

Model MERFISH.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] [default to 'MERFISH platform']
**abbreviation** | **str** |  | [optional] [default to 'MERFISH']

## Example

```python
from aind_data_transfer_service_async_client.models.merfish_platform import MerfishPlatform

# TODO update the JSON string below
json = "{}"
# create an instance of MerfishPlatform from a JSON string
merfish_platform_instance = MerfishPlatform.from_json(json)
# print the JSON string representation of the object
print(MerfishPlatform.to_json())

# convert the object into a dict
merfish_platform_dict = merfish_platform_instance.to_dict()
# create an instance of MerfishPlatform from a dict
merfish_platform_from_dict = MerfishPlatform.from_dict(merfish_platform_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


