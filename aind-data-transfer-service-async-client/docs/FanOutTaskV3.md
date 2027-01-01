# FanOutTaskV3

Settings for a step that runs once for each modality.  Settings for a modality go under its abbreviation, for example {\"modalities\": [\"ecephys\"], \"ecephys\": {\"step_preset\": \"...\"}}.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**skip_task** | **bool** | Skip this step for every modality. | [optional] 
**modalities** | **List[str]** | Modality abbreviations to run this step for. | 

## Example

```python
from aind_data_transfer_service_async_client.models.fan_out_task_v3 import FanOutTaskV3

# TODO update the JSON string below
json = "{}"
# create an instance of FanOutTaskV3 from a JSON string
fan_out_task_v3_instance = FanOutTaskV3.from_json(json)
# print the JSON string representation of the object
print(FanOutTaskV3.to_json())

# convert the object into a dict
fan_out_task_v3_dict = fan_out_task_v3_instance.to_dict()
# create an instance of FanOutTaskV3 from a dict
fan_out_task_v3_from_dict = FanOutTaskV3.from_dict(fan_out_task_v3_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


