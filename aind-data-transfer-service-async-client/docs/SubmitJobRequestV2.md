# SubmitJobRequestV2

Main request that will be sent to the backend.  Bundles jobs into a list and allows a user to add an email address to receive notifications.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**dag_id** | **str** |  | [optional] [default to 'transform_and_upload_v2']
**user_email** | **str** | Email address to receive job status notifications. If not set, will use email from SubmitJobRequestV2. | [optional] 
**email_notification_types** | **List[str]** | Types of job statuses to receive email notifications about | [optional] [default to [fail]]
**upload_jobs** | [**List[UploadJobConfigsV2]**](UploadJobConfigsV2.md) | List of upload jobs to process. Max of 50 at a time. | 

## Example

```python
from aind_data_transfer_service_async_client.models.submit_job_request_v2 import SubmitJobRequestV2

# TODO update the JSON string below
json = "{}"
# create an instance of SubmitJobRequestV2 from a JSON string
submit_job_request_v2_instance = SubmitJobRequestV2.from_json(json)
# print the JSON string representation of the object
print(SubmitJobRequestV2.to_json())

# convert the object into a dict
submit_job_request_v2_dict = submit_job_request_v2_instance.to_dict()
# create an instance of SubmitJobRequestV2 from a dict
submit_job_request_v2_from_dict = SubmitJobRequestV2.from_dict(submit_job_request_v2_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


