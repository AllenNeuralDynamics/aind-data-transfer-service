# Stpt

Model STPT

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] [default to 'Serial two-photon tomogrophy']
**abbreviation** | **str** |  | [optional] [default to 'STPT']

## Example

```python
from aind_data_transfer_service_async_client.models.stpt import Stpt

# TODO update the JSON string below
json = "{}"
# create an instance of Stpt from a JSON string
stpt_instance = Stpt.from_json(json)
# print the JSON string representation of the object
print(Stpt.to_json())

# convert the object into a dict
stpt_dict = stpt_instance.to_dict()
# create an instance of Stpt from a dict
stpt_from_dict = Stpt.from_dict(stpt_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


