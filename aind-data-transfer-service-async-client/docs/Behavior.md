# Behavior

Model behavior

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] [default to 'Behavior']
**abbreviation** | **str** |  | [optional] [default to 'behavior']

## Example

```python
from aind_data_transfer_service_async_client.models.behavior import Behavior

# TODO update the JSON string below
json = "{}"
# create an instance of Behavior from a JSON string
behavior_instance = Behavior.from_json(json)
# print the JSON string representation of the object
print(Behavior.to_json())

# convert the object into a dict
behavior_dict = behavior_instance.to_dict()
# create an instance of Behavior from a dict
behavior_from_dict = Behavior.from_dict(behavior_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


