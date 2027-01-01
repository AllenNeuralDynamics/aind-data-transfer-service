# UploadJobConfigsV2Platform

Legacy field required for aind-data-schema v1. Will be removed in future versions.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] [default to 'SmartSPIM platform']
**abbreviation** | **str** |  | [optional] [default to 'SmartSPIM']

## Example

```python
from aind_data_transfer_service_async_client.models.upload_job_configs_v2_platform import UploadJobConfigsV2Platform

# TODO update the JSON string below
json = "{}"
# create an instance of UploadJobConfigsV2Platform from a JSON string
upload_job_configs_v2_platform_instance = UploadJobConfigsV2Platform.from_json(json)
# print the JSON string representation of the object
print(UploadJobConfigsV2Platform.to_json())

# convert the object into a dict
upload_job_configs_v2_platform_dict = upload_job_configs_v2_platform_instance.to_dict()
# create an instance of UploadJobConfigsV2Platform from a dict
upload_job_configs_v2_platform_from_dict = UploadJobConfigsV2Platform.from_dict(upload_job_configs_v2_platform_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


