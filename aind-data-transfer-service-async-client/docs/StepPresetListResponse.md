# StepPresetListResponse

Response from listing step presets.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**message** | **str** |  | 
**data** | [**List[StepPresetInfo]**](StepPresetInfo.md) |  | 

## Example

```python
from aind_data_transfer_service_async_client.models.step_preset_list_response import StepPresetListResponse

# TODO update the JSON string below
json = "{}"
# create an instance of StepPresetListResponse from a JSON string
step_preset_list_response_instance = StepPresetListResponse.from_json(json)
# print the JSON string representation of the object
print(StepPresetListResponse.to_json())

# convert the object into a dict
step_preset_list_response_dict = step_preset_list_response_instance.to_dict()
# create an instance of StepPresetListResponse from a dict
step_preset_list_response_from_dict = StepPresetListResponse.from_dict(step_preset_list_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


