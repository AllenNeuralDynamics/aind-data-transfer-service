# SubmitJobsData

Responses from Airflow.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**responses** | **List[Optional[Dict[str, object]]]** |  | 
**errors** | **List[object]** |  | 

## Example

```python
from aind_data_transfer_service_async_client.models.submit_jobs_data import SubmitJobsData

# TODO update the JSON string below
json = "{}"
# create an instance of SubmitJobsData from a JSON string
submit_jobs_data_instance = SubmitJobsData.from_json(json)
# print the JSON string representation of the object
print(SubmitJobsData.to_json())

# convert the object into a dict
submit_jobs_data_dict = submit_jobs_data_instance.to_dict()
# create an instance of SubmitJobsData from a dict
submit_jobs_data_from_dict = SubmitJobsData.from_dict(submit_jobs_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


