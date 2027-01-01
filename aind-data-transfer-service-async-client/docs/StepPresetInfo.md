# StepPresetInfo

Model for step preset info from AWS Parameter Store.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | 
**last_modified** | **datetime** |  | 
**step** | **str** |  | 
**preset** | **str** |  | 
**version** | **str** |  | 

## Example

```python
from aind_data_transfer_service_async_client.models.step_preset_info import StepPresetInfo

# TODO update the JSON string below
json = "{}"
# create an instance of StepPresetInfo from a JSON string
step_preset_info_instance = StepPresetInfo.from_json(json)
# print the JSON string representation of the object
print(StepPresetInfo.to_json())

# convert the object into a dict
step_preset_info_dict = step_preset_info_instance.to_dict()
# create an instance of StepPresetInfo from a dict
step_preset_info_from_dict = StepPresetInfo.from_dict(step_preset_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


