# Merfish

Model merfish

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] [default to 'Multiplexed error-robust fluorescence in situ hybridization']
**abbreviation** | **str** |  | [optional] [default to 'merfish']

## Example

```python
from aind_data_transfer_service_async_client.models.merfish import Merfish

# TODO update the JSON string below
json = "{}"
# create an instance of Merfish from a JSON string
merfish_instance = Merfish.from_json(json)
# print the JSON string representation of the object
print(Merfish.to_json())

# convert the object into a dict
merfish_dict = merfish_instance.to_dict()
# create an instance of Merfish from a dict
merfish_from_dict = Merfish.from_dict(merfish_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


