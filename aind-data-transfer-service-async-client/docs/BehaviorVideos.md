# BehaviorVideos

Model behavior-videos

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] [default to 'Behavior videos']
**abbreviation** | **str** |  | [optional] [default to 'behavior-videos']

## Example

```python
from aind_data_transfer_service_async_client.models.behavior_videos import BehaviorVideos

# TODO update the JSON string below
json = "{}"
# create an instance of BehaviorVideos from a JSON string
behavior_videos_instance = BehaviorVideos.from_json(json)
# print the JSON string representation of the object
print(BehaviorVideos.to_json())

# convert the object into a dict
behavior_videos_dict = behavior_videos_instance.to_dict()
# create an instance of BehaviorVideos from a dict
behavior_videos_from_dict = BehaviorVideos.from_dict(behavior_videos_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


