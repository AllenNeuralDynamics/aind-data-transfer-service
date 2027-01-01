# Emg

Model EMG

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] [default to 'Electromyography']
**abbreviation** | **str** |  | [optional] [default to 'EMG']

## Example

```python
from aind_data_transfer_service_async_client.models.emg import Emg

# TODO update the JSON string below
json = "{}"
# create an instance of Emg from a JSON string
emg_instance = Emg.from_json(json)
# print the JSON string representation of the object
print(Emg.to_json())

# convert the object into a dict
emg_dict = emg_instance.to_dict()
# create an instance of Emg from a dict
emg_from_dict = Emg.from_dict(emg_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


