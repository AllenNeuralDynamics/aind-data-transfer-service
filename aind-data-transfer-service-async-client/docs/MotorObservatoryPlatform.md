# MotorObservatoryPlatform

Model motor-observatory.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] [default to 'Motor observatory platform']
**abbreviation** | **str** |  | [optional] [default to 'motor-observatory']

## Example

```python
from aind_data_transfer_service_async_client.models.motor_observatory_platform import MotorObservatoryPlatform

# TODO update the JSON string below
json = "{}"
# create an instance of MotorObservatoryPlatform from a JSON string
motor_observatory_platform_instance = MotorObservatoryPlatform.from_json(json)
# print the JSON string representation of the object
print(MotorObservatoryPlatform.to_json())

# convert the object into a dict
motor_observatory_platform_dict = motor_observatory_platform_instance.to_dict()
# create an instance of MotorObservatoryPlatform from a dict
motor_observatory_platform_from_dict = MotorObservatoryPlatform.from_dict(motor_observatory_platform_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


