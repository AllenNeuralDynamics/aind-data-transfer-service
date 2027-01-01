# ParameterResponse

Response with a job type parameter value.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**message** | **str** |  | 
**data** | **Dict[str, object]** | The parameter value | 

## Example

```python
from aind_data_transfer_service_async_client.models.parameter_response import ParameterResponse

# TODO update the JSON string below
json = "{}"
# create an instance of ParameterResponse from a JSON string
parameter_response_instance = ParameterResponse.from_json(json)
# print the JSON string representation of the object
print(ParameterResponse.to_json())

# convert the object into a dict
parameter_response_dict = parameter_response_instance.to_dict()
# create an instance of ParameterResponse from a dict
parameter_response_from_dict = ParameterResponse.from_dict(parameter_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


