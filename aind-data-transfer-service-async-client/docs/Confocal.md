# Confocal

Model confocal

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] [default to 'Confocal microscopy']
**abbreviation** | **str** |  | [optional] [default to 'confocal']

## Example

```python
from aind_data_transfer_service_async_client.models.confocal import Confocal

# TODO update the JSON string below
json = "{}"
# create an instance of Confocal from a JSON string
confocal_instance = Confocal.from_json(json)
# print the JSON string representation of the object
print(Confocal.to_json())

# convert the object into a dict
confocal_dict = confocal_instance.to_dict()
# create an instance of Confocal from a dict
confocal_from_dict = Confocal.from_dict(confocal_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


