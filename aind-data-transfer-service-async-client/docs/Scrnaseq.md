# Scrnaseq

Model scRNAseq

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] [default to 'Single cell RNA sequencing']
**abbreviation** | **str** |  | [optional] [default to 'scRNAseq']

## Example

```python
from aind_data_transfer_service_async_client.models.scrnaseq import Scrnaseq

# TODO update the JSON string below
json = "{}"
# create an instance of Scrnaseq from a JSON string
scrnaseq_instance = Scrnaseq.from_json(json)
# print the JSON string representation of the object
print(Scrnaseq.to_json())

# convert the object into a dict
scrnaseq_dict = scrnaseq_instance.to_dict()
# create an instance of Scrnaseq from a dict
scrnaseq_from_dict = Scrnaseq.from_dict(scrnaseq_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


