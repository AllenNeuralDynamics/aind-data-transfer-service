# Fib

Model fib

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] [default to 'Fiber photometry']
**abbreviation** | **str** |  | [optional] [default to 'fib']

## Example

```python
from aind_data_transfer_service_async_client.models.fib import Fib

# TODO update the JSON string below
json = "{}"
# create an instance of Fib from a JSON string
fib_instance = Fib.from_json(json)
# print the JSON string representation of the object
print(Fib.to_json())

# convert the object into a dict
fib_dict = fib_instance.to_dict()
# create an instance of Fib from a dict
fib_from_dict = Fib.from_dict(fib_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


