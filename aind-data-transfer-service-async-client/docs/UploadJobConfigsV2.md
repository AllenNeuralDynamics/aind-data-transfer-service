# UploadJobConfigsV2

Configuration for a data transfer upload job.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**job_type** | **str** | Job type for the upload job. Tasks will be run based on the job_type unless otherwise specified in task_overrides. | 
**user_email** | **str** | Email address to receive job status notifications. If not set, will use email from SubmitJobRequestV2. | [optional] 
**email_notification_types** | **List[str]** | Types of job statuses to receive email notifications about | [optional] 
**s3_bucket** | **str** | Bucket where data will be uploaded. If not provided, will upload to default bucket. | [optional] [default to 'default']
**project_name** | **str** | Name of project | [optional] 
**platform** | [**UploadJobConfigsV2Platform**](UploadJobConfigsV2Platform.md) |  | [optional] 
**modalities** | [**List[ModalitiesInner]**](ModalitiesInner.md) | Data collection modalities | 
**subject_id** | **str** | Subject ID | 
**acq_datetime** | **datetime** | Datetime data was acquired | 
**tasks** | [**Dict[str, TasksValue]**](TasksValue.md) | Dictionary of tasks to run with custom settings. The key must be the task_id and the value must be the task or list of tasks. | 

## Example

```python
from aind_data_transfer_service_async_client.models.upload_job_configs_v2 import UploadJobConfigsV2

# TODO update the JSON string below
json = "{}"
# create an instance of UploadJobConfigsV2 from a JSON string
upload_job_configs_v2_instance = UploadJobConfigsV2.from_json(json)
# print the JSON string representation of the object
print(UploadJobConfigsV2.to_json())

# convert the object into a dict
upload_job_configs_v2_dict = upload_job_configs_v2_instance.to_dict()
# create an instance of UploadJobConfigsV2 from a dict
upload_job_configs_v2_from_dict = UploadJobConfigsV2.from_dict(upload_job_configs_v2_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


