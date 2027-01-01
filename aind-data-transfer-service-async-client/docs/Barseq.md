# Barseq

Model BARseq

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] [default to 'Barcoded anatomy resolved by sequencing']
**abbreviation** | **str** |  | [optional] [default to 'BARseq']

## Example

```python
from aind_data_transfer_service_async_client.models.barseq import Barseq

# TODO update the JSON string below
json = "{}"
# create an instance of Barseq from a JSON string
barseq_instance = Barseq.from_json(json)
# print the JSON string representation of the object
print(Barseq.to_json())

# convert the object into a dict
barseq_dict = barseq_instance.to_dict()
# create an instance of Barseq from a dict
barseq_from_dict = Barseq.from_dict(barseq_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


