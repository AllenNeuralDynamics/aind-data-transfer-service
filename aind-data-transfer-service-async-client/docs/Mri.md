# Mri

Model MRI

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] [default to 'Magnetic resonance imaging']
**abbreviation** | **str** |  | [optional] [default to 'MRI']

## Example

```python
from aind_data_transfer_service_async_client.models.mri import Mri

# TODO update the JSON string below
json = "{}"
# create an instance of Mri from a JSON string
mri_instance = Mri.from_json(json)
# print the JSON string representation of the object
print(Mri.to_json())

# convert the object into a dict
mri_dict = mri_instance.to_dict()
# create an instance of Mri from a dict
mri_from_dict = Mri.from_dict(mri_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


