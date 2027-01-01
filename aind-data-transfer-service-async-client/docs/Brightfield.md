# Brightfield

Model brightfield

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] [default to 'Brightfield microscopy']
**abbreviation** | **str** |  | [optional] [default to 'brightfield']

## Example

```python
from aind_data_transfer_service_async_client.models.brightfield import Brightfield

# TODO update the JSON string below
json = "{}"
# create an instance of Brightfield from a JSON string
brightfield_instance = Brightfield.from_json(json)
# print the JSON string representation of the object
print(Brightfield.to_json())

# convert the object into a dict
brightfield_dict = brightfield_instance.to_dict()
# create an instance of Brightfield from a dict
brightfield_from_dict = Brightfield.from_dict(brightfield_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


