# ModalitiesInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] [default to 'Single cell RNA sequencing']
**abbreviation** | **str** |  | [optional] [default to 'scRNAseq']

## Example

```python
from aind_data_transfer_service_async_client.models.modalities_inner import ModalitiesInner

# TODO update the JSON string below
json = "{}"
# create an instance of ModalitiesInner from a JSON string
modalities_inner_instance = ModalitiesInner.from_json(json)
# print the JSON string representation of the object
print(ModalitiesInner.to_json())

# convert the object into a dict
modalities_inner_dict = modalities_inner_instance.to_dict()
# create an instance of ModalitiesInner from a dict
modalities_inner_from_dict = ModalitiesInner.from_dict(modalities_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


