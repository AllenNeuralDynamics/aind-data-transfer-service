# SubmitJobRequestV3

Request to run one or more jobs with the transform_and_upload_v3 DAG.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**dag_id** | **str** |  | [optional] [default to 'transform_and_upload_v3']
**user_email** | **str** | Email address to receive job status notifications. If not set, will use email from SubmitJobRequestV2. | [optional] 
**email_notification_types** | **List[str]** | Job statuses to send emails about, if not set in a job. | [optional] [default to [fail]]
**upload_jobs** | [**List[UploadJobConfigsV3]**](UploadJobConfigsV3.md) | Jobs to run. Max of 50 at a time. | 

## Example

```python
from aind_data_transfer_service_async_client.models.submit_job_request_v3 import SubmitJobRequestV3

# TODO update the JSON string below
json = "{}"
# create an instance of SubmitJobRequestV3 from a JSON string
submit_job_request_v3_instance = SubmitJobRequestV3.from_json(json)
# print the JSON string representation of the object
print(SubmitJobRequestV3.to_json())

# convert the object into a dict
submit_job_request_v3_dict = submit_job_request_v3_instance.to_dict()
# create an instance of SubmitJobRequestV3 from a dict
submit_job_request_v3_from_dict = SubmitJobRequestV3.from_dict(submit_job_request_v3_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


