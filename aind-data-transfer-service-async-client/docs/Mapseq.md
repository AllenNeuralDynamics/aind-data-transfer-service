# Mapseq

Model MAPseq

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] [default to 'Multiplexed analysis of projections by sequencing']
**abbreviation** | **str** |  | [optional] [default to 'MAPseq']

## Example

```python
from aind_data_transfer_service_async_client.models.mapseq import Mapseq

# TODO update the JSON string below
json = "{}"
# create an instance of Mapseq from a JSON string
mapseq_instance = Mapseq.from_json(json)
# print the JSON string representation of the object
print(Mapseq.to_json())

# convert the object into a dict
mapseq_dict = mapseq_instance.to_dict()
# create an instance of Mapseq from a dict
mapseq_from_dict = Mapseq.from_dict(mapseq_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


