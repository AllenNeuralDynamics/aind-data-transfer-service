# IsiPlatform

Model ISI.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] [default to 'Intrinsic signal imaging platform']
**abbreviation** | **str** |  | [optional] [default to 'ISI']

## Example

```python
from aind_data_transfer_service_async_client.models.isi_platform import IsiPlatform

# TODO update the JSON string below
json = "{}"
# create an instance of IsiPlatform from a JSON string
isi_platform_instance = IsiPlatform.from_json(json)
# print the JSON string representation of the object
print(IsiPlatform.to_json())

# convert the object into a dict
isi_platform_dict = isi_platform_instance.to_dict()
# create an instance of IsiPlatform from a dict
isi_platform_from_dict = IsiPlatform.from_dict(isi_platform_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


