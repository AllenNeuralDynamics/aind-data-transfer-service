# UploadJobConfigsV3

Configuration for one v3 upload job.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**job_type** | **str** | Job type whose presets fill in the step settings that aren&#39;t set. Use custom to skip the job type presets. | 
**data_root** | **str** | Folder with the data to upload. Only one job can run for a folder at a time. | 
**s3_bucket** | **str** | Bucket to upload the data to. | [optional] [default to 'default']
**user_email** | **str** | Email address to receive job status notifications. If not set, will use email from SubmitJobRequestV2. | [optional] 
**email_notification_types** | **List[str]** | Job statuses to send emails about. | [optional] 
**tasks** | [**TasksV3**](TasksV3.md) |  | 

## Example

```python
from aind_data_transfer_service_async_client.models.upload_job_configs_v3 import UploadJobConfigsV3

# TODO update the JSON string below
json = "{}"
# create an instance of UploadJobConfigsV3 from a JSON string
upload_job_configs_v3_instance = UploadJobConfigsV3.from_json(json)
# print the JSON string representation of the object
print(UploadJobConfigsV3.to_json())

# convert the object into a dict
upload_job_configs_v3_dict = upload_job_configs_v3_instance.to_dict()
# create an instance of UploadJobConfigsV3 from a dict
upload_job_configs_v3_from_dict = UploadJobConfigsV3.from_dict(upload_job_configs_v3_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


