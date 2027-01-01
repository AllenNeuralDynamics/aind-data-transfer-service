# EcephysPlatform

Model ecephys.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] [default to 'Electrophysiology platform']
**abbreviation** | **str** |  | [optional] [default to 'ecephys']

## Example

```python
from aind_data_transfer_service_async_client.models.ecephys_platform import EcephysPlatform

# TODO update the JSON string below
json = "{}"
# create an instance of EcephysPlatform from a JSON string
ecephys_platform_instance = EcephysPlatform.from_json(json)
# print the JSON string representation of the object
print(EcephysPlatform.to_json())

# convert the object into a dict
ecephys_platform_dict = ecephys_platform_instance.to_dict()
# create an instance of EcephysPlatform from a dict
ecephys_platform_from_dict = EcephysPlatform.from_dict(ecephys_platform_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


