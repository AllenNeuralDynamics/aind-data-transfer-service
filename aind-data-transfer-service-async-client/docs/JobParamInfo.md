# JobParamInfo

Model for job parameter info from AWS Parameter Store.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | 
**last_modified** | **datetime** |  | 
**job_type** | **str** |  | 
**task_id** | **str** |  | 
**modality** | **str** |  | 
**version** | **str** |  | 

## Example

```python
from aind_data_transfer_service_async_client.models.job_param_info import JobParamInfo

# TODO update the JSON string below
json = "{}"
# create an instance of JobParamInfo from a JSON string
job_param_info_instance = JobParamInfo.from_json(json)
# print the JSON string representation of the object
print(JobParamInfo.to_json())

# convert the object into a dict
job_param_info_dict = job_param_info_instance.to_dict()
# create an instance of JobParamInfo from a dict
job_param_info_from_dict = JobParamInfo.from_dict(job_param_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


