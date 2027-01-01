# BehaviorPlatform

Model behavior.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] [default to 'Behavior platform']
**abbreviation** | **str** |  | [optional] [default to 'behavior']

## Example

```python
from aind_data_transfer_service_async_client.models.behavior_platform import BehaviorPlatform

# TODO update the JSON string below
json = "{}"
# create an instance of BehaviorPlatform from a JSON string
behavior_platform_instance = BehaviorPlatform.from_json(json)
# print the JSON string representation of the object
print(BehaviorPlatform.to_json())

# convert the object into a dict
behavior_platform_dict = behavior_platform_instance.to_dict()
# create an instance of BehaviorPlatform from a dict
behavior_platform_from_dict = BehaviorPlatform.from_dict(behavior_platform_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


