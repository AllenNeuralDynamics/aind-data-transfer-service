# Isi

Model ISI

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] [default to 'Intrinsic signal imaging']
**abbreviation** | **str** |  | [optional] [default to 'ISI']

## Example

```python
from aind_data_transfer_service_async_client.models.isi import Isi

# TODO update the JSON string below
json = "{}"
# create an instance of Isi from a JSON string
isi_instance = Isi.from_json(json)
# print the JSON string representation of the object
print(Isi.to_json())

# convert the object into a dict
isi_dict = isi_instance.to_dict()
# create an instance of Isi from a dict
isi_from_dict = Isi.from_dict(isi_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


