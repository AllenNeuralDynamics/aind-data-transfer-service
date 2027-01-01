# aind_data_transfer_service_async_client.DefaultApi

All URIs are relative to *https://aind-data-transfer-service*

Method | HTTP request | Description
------------- | ------------- | -------------
[**cancel_job**](DefaultApi.md#cancel_job) | **POST** /api/v2/cancel_job | Cancel Job
[**get_job_status_list**](DefaultApi.md#get_job_status_list) | **GET** /api/v1/get_job_status_list | Get Job Status List
[**get_job_upload_template**](DefaultApi.md#get_job_upload_template) | **GET** /api/job_upload_template | Download Job Template
[**get_job_upload_template_v3**](DefaultApi.md#get_job_upload_template_v3) | **GET** /api/v3/job_upload_template | Download Job Template V3
[**get_modality_parameter**](DefaultApi.md#get_modality_parameter) | **GET** /api/v2/parameters/job_types/{job_type}/tasks/{task_id}/{modality} | Get Parameter V2
[**get_modality_parameter_v3**](DefaultApi.md#get_modality_parameter_v3) | **GET** /api/v3/parameters/job_types/{job_type}/tasks/{task_id}/{modality} | Get Parameter V3
[**get_parameter**](DefaultApi.md#get_parameter) | **GET** /api/v2/parameters/job_types/{job_type}/tasks/{task_id} | Get Parameter V2
[**get_parameter_v3**](DefaultApi.md#get_parameter_v3) | **GET** /api/v3/parameters/job_types/{job_type}/tasks/{task_id} | Get Parameter V3
[**get_step_preset_v3**](DefaultApi.md#get_step_preset_v3) | **GET** /api/v3/step_presets/{step}/{preset} | Get Step Preset V3
[**get_task_logs**](DefaultApi.md#get_task_logs) | **GET** /api/v1/get_task_logs | Get Task Logs
[**get_tasks_list**](DefaultApi.md#get_tasks_list) | **GET** /api/v1/get_tasks_list | Get Tasks List
[**list_parameters**](DefaultApi.md#list_parameters) | **GET** /api/v2/parameters | List Parameters V2
[**list_parameters_v3**](DefaultApi.md#list_parameters_v3) | **GET** /api/v3/parameters | List Parameters V3
[**list_step_presets_v3**](DefaultApi.md#list_step_presets_v3) | **GET** /api/v3/step_presets | List Step Presets V3
[**put_modality_parameter**](DefaultApi.md#put_modality_parameter) | **PUT** /api/{version}/parameters/job_types/{job_type}/tasks/{task_id}/{modality} | Put Parameter
[**put_parameter**](DefaultApi.md#put_parameter) | **PUT** /api/{version}/parameters/job_types/{job_type}/tasks/{task_id} | Put Parameter
[**put_step_preset_v3**](DefaultApi.md#put_step_preset_v3) | **PUT** /api/v3/step_presets/{step}/{preset} | Put Step Preset V3
[**submit_jobs**](DefaultApi.md#submit_jobs) | **POST** /api/v2/submit_jobs | Submit Jobs V2
[**submit_jobs_v3**](DefaultApi.md#submit_jobs_v3) | **POST** /api/v3/submit_jobs | Submit Jobs V3
[**validate_csv**](DefaultApi.md#validate_csv) | **POST** /api/v2/validate_csv | Validate Csv
[**validate_csv_v3**](DefaultApi.md#validate_csv_v3) | **POST** /api/v3/validate_csv | Validate Csv V3
[**validate_json**](DefaultApi.md#validate_json) | **POST** /api/v2/validate_json | Validate Json V2
[**validate_json_v3**](DefaultApi.md#validate_json_v3) | **POST** /api/v3/validate_json | Validate Json V3


# **cancel_job**
> CancelJobResponse cancel_job(cancel_job_request)

Cancel Job

Cancel a running job.

Returns
-------
JSONResponse

### Example


```python
import aind_data_transfer_service_async_client
from aind_data_transfer_service_async_client.models.cancel_job_request import CancelJobRequest
from aind_data_transfer_service_async_client.models.cancel_job_response import CancelJobResponse
from aind_data_transfer_service_async_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://aind-data-transfer-service
# See configuration.py for a list of all supported configuration parameters.
configuration = aind_data_transfer_service_async_client.Configuration(
    host = "https://aind-data-transfer-service"
)


# Enter a context with an instance of the API client
async with aind_data_transfer_service_async_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = aind_data_transfer_service_async_client.DefaultApi(api_client)
    cancel_job_request = aind_data_transfer_service_async_client.CancelJobRequest() # CancelJobRequest | 

    try:
        # Cancel Job
        api_response = await api_instance.cancel_job(cancel_job_request)
        print("The response of DefaultApi->cancel_job:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DefaultApi->cancel_job: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **cancel_job_request** | [**CancelJobRequest**](CancelJobRequest.md)|  | 

### Return type

[**CancelJobResponse**](CancelJobResponse.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**500** | Internal error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_job_status_list**
> JobStatusListResponse get_job_status_list(page_limit=page_limit, page_offset=page_offset, states=states, execution_date_gte=execution_date_gte, execution_date_lte=execution_date_lte, order_by=order_by)

Get Job Status List

Get status of jobs using input query params.

Returns
-------
JSONResponse

### Example


```python
import aind_data_transfer_service_async_client
from aind_data_transfer_service_async_client.models.job_status_list_response import JobStatusListResponse
from aind_data_transfer_service_async_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://aind-data-transfer-service
# See configuration.py for a list of all supported configuration parameters.
configuration = aind_data_transfer_service_async_client.Configuration(
    host = "https://aind-data-transfer-service"
)


# Enter a context with an instance of the API client
async with aind_data_transfer_service_async_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = aind_data_transfer_service_async_client.DefaultApi(api_client)
    page_limit = 56 # int |  (optional)
    page_offset = 56 # int |  (optional)
    states = 'states_example' # str | Python list literal, for example ['running', 'queued'] (optional)
    execution_date_gte = 'execution_date_gte_example' # str |  (optional)
    execution_date_lte = 'execution_date_lte_example' # str |  (optional)
    order_by = 'order_by_example' # str |  (optional)

    try:
        # Get Job Status List
        api_response = await api_instance.get_job_status_list(page_limit=page_limit, page_offset=page_offset, states=states, execution_date_gte=execution_date_gte, execution_date_lte=execution_date_lte, order_by=order_by)
        print("The response of DefaultApi->get_job_status_list:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DefaultApi->get_job_status_list: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **page_limit** | **int**|  | [optional] 
 **page_offset** | **int**|  | [optional] 
 **states** | **str**| Python list literal, for example [&#39;running&#39;, &#39;queued&#39;] | [optional] 
 **execution_date_gte** | **str**|  | [optional] 
 **execution_date_lte** | **str**|  | [optional] 
 **order_by** | **str**|  | [optional] 

### Return type

[**JobStatusListResponse**](JobStatusListResponse.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**406** | Invalid request |  -  |
**500** | Internal error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_job_upload_template**
> bytes get_job_upload_template()

Download Job Template

Get job template as xlsx filestream for download.

Returns
-------
Response

### Example


```python
import aind_data_transfer_service_async_client
from aind_data_transfer_service_async_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://aind-data-transfer-service
# See configuration.py for a list of all supported configuration parameters.
configuration = aind_data_transfer_service_async_client.Configuration(
    host = "https://aind-data-transfer-service"
)


# Enter a context with an instance of the API client
async with aind_data_transfer_service_async_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = aind_data_transfer_service_async_client.DefaultApi(api_client)

    try:
        # Download Job Template
        api_response = await api_instance.get_job_upload_template()
        print("The response of DefaultApi->get_job_upload_template:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DefaultApi->get_job_upload_template: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

**bytes**

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/vnd.openxmlformats-officedocument.spreadsheetml.sheet, application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The job template as an xlsx file |  -  |
**500** | Internal error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_job_upload_template_v3**
> bytes get_job_upload_template_v3()

Download Job Template V3

Get v3 job template as xlsx filestream for download.

Returns
-------
StreamingResponse

### Example


```python
import aind_data_transfer_service_async_client
from aind_data_transfer_service_async_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://aind-data-transfer-service
# See configuration.py for a list of all supported configuration parameters.
configuration = aind_data_transfer_service_async_client.Configuration(
    host = "https://aind-data-transfer-service"
)


# Enter a context with an instance of the API client
async with aind_data_transfer_service_async_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = aind_data_transfer_service_async_client.DefaultApi(api_client)

    try:
        # Download Job Template V3
        api_response = await api_instance.get_job_upload_template_v3()
        print("The response of DefaultApi->get_job_upload_template_v3:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DefaultApi->get_job_upload_template_v3: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

**bytes**

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/vnd.openxmlformats-officedocument.spreadsheetml.sheet, application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The job template as an xlsx file |  -  |
**500** | Internal error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_modality_parameter**
> ParameterResponse get_modality_parameter(job_type, task_id, modality)

Get Parameter V2

Get v2 parameter from AWS param store based on job_type and task_id.

Returns
-------
JSONResponse

### Example


```python
import aind_data_transfer_service_async_client
from aind_data_transfer_service_async_client.models.parameter_response import ParameterResponse
from aind_data_transfer_service_async_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://aind-data-transfer-service
# See configuration.py for a list of all supported configuration parameters.
configuration = aind_data_transfer_service_async_client.Configuration(
    host = "https://aind-data-transfer-service"
)


# Enter a context with an instance of the API client
async with aind_data_transfer_service_async_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = aind_data_transfer_service_async_client.DefaultApi(api_client)
    job_type = 'job_type_example' # str | 
    task_id = 'task_id_example' # str | 
    modality = 'modality_example' # str | 

    try:
        # Get Parameter V2
        api_response = await api_instance.get_modality_parameter(job_type, task_id, modality)
        print("The response of DefaultApi->get_modality_parameter:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DefaultApi->get_modality_parameter: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **job_type** | **str**|  | 
 **task_id** | **str**|  | 
 **modality** | **str**|  | 

### Return type

[**ParameterResponse**](ParameterResponse.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**500** | Internal error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_modality_parameter_v3**
> ParameterResponse get_modality_parameter_v3(job_type, task_id, modality)

Get Parameter V3

Get v3 parameter from AWS param store based on job_type and task_id.

Returns
-------
JSONResponse

### Example


```python
import aind_data_transfer_service_async_client
from aind_data_transfer_service_async_client.models.parameter_response import ParameterResponse
from aind_data_transfer_service_async_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://aind-data-transfer-service
# See configuration.py for a list of all supported configuration parameters.
configuration = aind_data_transfer_service_async_client.Configuration(
    host = "https://aind-data-transfer-service"
)


# Enter a context with an instance of the API client
async with aind_data_transfer_service_async_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = aind_data_transfer_service_async_client.DefaultApi(api_client)
    job_type = 'job_type_example' # str | 
    task_id = 'task_id_example' # str | 
    modality = 'modality_example' # str | 

    try:
        # Get Parameter V3
        api_response = await api_instance.get_modality_parameter_v3(job_type, task_id, modality)
        print("The response of DefaultApi->get_modality_parameter_v3:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DefaultApi->get_modality_parameter_v3: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **job_type** | **str**|  | 
 **task_id** | **str**|  | 
 **modality** | **str**|  | 

### Return type

[**ParameterResponse**](ParameterResponse.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**500** | Internal error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_parameter**
> ParameterResponse get_parameter(job_type, task_id)

Get Parameter V2

Get v2 parameter from AWS param store based on job_type and task_id.

Returns
-------
JSONResponse

### Example


```python
import aind_data_transfer_service_async_client
from aind_data_transfer_service_async_client.models.parameter_response import ParameterResponse
from aind_data_transfer_service_async_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://aind-data-transfer-service
# See configuration.py for a list of all supported configuration parameters.
configuration = aind_data_transfer_service_async_client.Configuration(
    host = "https://aind-data-transfer-service"
)


# Enter a context with an instance of the API client
async with aind_data_transfer_service_async_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = aind_data_transfer_service_async_client.DefaultApi(api_client)
    job_type = 'job_type_example' # str | 
    task_id = 'task_id_example' # str | 

    try:
        # Get Parameter V2
        api_response = await api_instance.get_parameter(job_type, task_id)
        print("The response of DefaultApi->get_parameter:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DefaultApi->get_parameter: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **job_type** | **str**|  | 
 **task_id** | **str**|  | 

### Return type

[**ParameterResponse**](ParameterResponse.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**500** | Internal error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_parameter_v3**
> ParameterResponse get_parameter_v3(job_type, task_id)

Get Parameter V3

Get v3 parameter from AWS param store based on job_type and task_id.

Returns
-------
JSONResponse

### Example


```python
import aind_data_transfer_service_async_client
from aind_data_transfer_service_async_client.models.parameter_response import ParameterResponse
from aind_data_transfer_service_async_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://aind-data-transfer-service
# See configuration.py for a list of all supported configuration parameters.
configuration = aind_data_transfer_service_async_client.Configuration(
    host = "https://aind-data-transfer-service"
)


# Enter a context with an instance of the API client
async with aind_data_transfer_service_async_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = aind_data_transfer_service_async_client.DefaultApi(api_client)
    job_type = 'job_type_example' # str | 
    task_id = 'task_id_example' # str | 

    try:
        # Get Parameter V3
        api_response = await api_instance.get_parameter_v3(job_type, task_id)
        print("The response of DefaultApi->get_parameter_v3:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DefaultApi->get_parameter_v3: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **job_type** | **str**|  | 
 **task_id** | **str**|  | 

### Return type

[**ParameterResponse**](ParameterResponse.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**500** | Internal error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_step_preset_v3**
> ParameterResponse get_step_preset_v3(step, preset)

Get Step Preset V3

Get a v3 step preset from AWS param store based on step and preset name.

Returns
-------
JSONResponse

### Example


```python
import aind_data_transfer_service_async_client
from aind_data_transfer_service_async_client.models.parameter_response import ParameterResponse
from aind_data_transfer_service_async_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://aind-data-transfer-service
# See configuration.py for a list of all supported configuration parameters.
configuration = aind_data_transfer_service_async_client.Configuration(
    host = "https://aind-data-transfer-service"
)


# Enter a context with an instance of the API client
async with aind_data_transfer_service_async_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = aind_data_transfer_service_async_client.DefaultApi(api_client)
    step = 'step_example' # str | 
    preset = 'preset_example' # str | 

    try:
        # Get Step Preset V3
        api_response = await api_instance.get_step_preset_v3(step, preset)
        print("The response of DefaultApi->get_step_preset_v3:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DefaultApi->get_step_preset_v3: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **step** | **str**|  | 
 **preset** | **str**|  | 

### Return type

[**ParameterResponse**](ParameterResponse.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**500** | Internal error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_task_logs**
> TaskLogsResponse get_task_logs(dag_id, dag_run_id, task_id, try_number, map_index, full_content=full_content)

Get Task Logs

Get task logs given dag id, job id, task id, and task try number.

Returns
-------
JSONResponse

### Example


```python
import aind_data_transfer_service_async_client
from aind_data_transfer_service_async_client.models.task_logs_response import TaskLogsResponse
from aind_data_transfer_service_async_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://aind-data-transfer-service
# See configuration.py for a list of all supported configuration parameters.
configuration = aind_data_transfer_service_async_client.Configuration(
    host = "https://aind-data-transfer-service"
)


# Enter a context with an instance of the API client
async with aind_data_transfer_service_async_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = aind_data_transfer_service_async_client.DefaultApi(api_client)
    dag_id = 'dag_id_example' # str | 
    dag_run_id = 'dag_run_id_example' # str | 
    task_id = 'task_id_example' # str | 
    try_number = 56 # int | 
    map_index = 56 # int | 
    full_content = True # bool |  (optional)

    try:
        # Get Task Logs
        api_response = await api_instance.get_task_logs(dag_id, dag_run_id, task_id, try_number, map_index, full_content=full_content)
        print("The response of DefaultApi->get_task_logs:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DefaultApi->get_task_logs: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **dag_id** | **str**|  | 
 **dag_run_id** | **str**|  | 
 **task_id** | **str**|  | 
 **try_number** | **int**|  | 
 **map_index** | **int**|  | 
 **full_content** | **bool**|  | [optional] 

### Return type

[**TaskLogsResponse**](TaskLogsResponse.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**406** | Invalid request |  -  |
**500** | Internal error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_tasks_list**
> JobTasksListResponse get_tasks_list(dag_id, dag_run_id)

Get Tasks List

Get list of task instances given dag id and job id.

Returns
-------
JSONResponse

### Example


```python
import aind_data_transfer_service_async_client
from aind_data_transfer_service_async_client.models.job_tasks_list_response import JobTasksListResponse
from aind_data_transfer_service_async_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://aind-data-transfer-service
# See configuration.py for a list of all supported configuration parameters.
configuration = aind_data_transfer_service_async_client.Configuration(
    host = "https://aind-data-transfer-service"
)


# Enter a context with an instance of the API client
async with aind_data_transfer_service_async_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = aind_data_transfer_service_async_client.DefaultApi(api_client)
    dag_id = 'dag_id_example' # str | 
    dag_run_id = 'dag_run_id_example' # str | 

    try:
        # Get Tasks List
        api_response = await api_instance.get_tasks_list(dag_id, dag_run_id)
        print("The response of DefaultApi->get_tasks_list:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DefaultApi->get_tasks_list: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **dag_id** | **str**|  | 
 **dag_run_id** | **str**|  | 

### Return type

[**JobTasksListResponse**](JobTasksListResponse.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**406** | Invalid request |  -  |
**500** | Internal error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_parameters**
> ParameterListResponse list_parameters()

List Parameters V2

List v2 job type parameters.

Returns
-------
JSONResponse

### Example


```python
import aind_data_transfer_service_async_client
from aind_data_transfer_service_async_client.models.parameter_list_response import ParameterListResponse
from aind_data_transfer_service_async_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://aind-data-transfer-service
# See configuration.py for a list of all supported configuration parameters.
configuration = aind_data_transfer_service_async_client.Configuration(
    host = "https://aind-data-transfer-service"
)


# Enter a context with an instance of the API client
async with aind_data_transfer_service_async_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = aind_data_transfer_service_async_client.DefaultApi(api_client)

    try:
        # List Parameters V2
        api_response = await api_instance.list_parameters()
        print("The response of DefaultApi->list_parameters:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DefaultApi->list_parameters: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**ParameterListResponse**](ParameterListResponse.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_parameters_v3**
> ParameterListResponse list_parameters_v3()

List Parameters V3

List v3 job type parameters.

Returns
-------
JSONResponse

### Example


```python
import aind_data_transfer_service_async_client
from aind_data_transfer_service_async_client.models.parameter_list_response import ParameterListResponse
from aind_data_transfer_service_async_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://aind-data-transfer-service
# See configuration.py for a list of all supported configuration parameters.
configuration = aind_data_transfer_service_async_client.Configuration(
    host = "https://aind-data-transfer-service"
)


# Enter a context with an instance of the API client
async with aind_data_transfer_service_async_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = aind_data_transfer_service_async_client.DefaultApi(api_client)

    try:
        # List Parameters V3
        api_response = await api_instance.list_parameters_v3()
        print("The response of DefaultApi->list_parameters_v3:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DefaultApi->list_parameters_v3: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**ParameterListResponse**](ParameterListResponse.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_step_presets_v3**
> StepPresetListResponse list_step_presets_v3()

List Step Presets V3

List v3 step presets.

Returns
-------
JSONResponse

### Example


```python
import aind_data_transfer_service_async_client
from aind_data_transfer_service_async_client.models.step_preset_list_response import StepPresetListResponse
from aind_data_transfer_service_async_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://aind-data-transfer-service
# See configuration.py for a list of all supported configuration parameters.
configuration = aind_data_transfer_service_async_client.Configuration(
    host = "https://aind-data-transfer-service"
)


# Enter a context with an instance of the API client
async with aind_data_transfer_service_async_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = aind_data_transfer_service_async_client.DefaultApi(api_client)

    try:
        # List Step Presets V3
        api_response = await api_instance.list_step_presets_v3()
        print("The response of DefaultApi->list_step_presets_v3:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DefaultApi->list_step_presets_v3: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**StepPresetListResponse**](StepPresetListResponse.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **put_modality_parameter**
> ParameterResponse put_modality_parameter(version, job_type, task_id, modality, request_body)

Put Parameter

Set parameter in AWS param store based on job_type and task_id.

Returns
-------
JSONResponse

### Example


```python
import aind_data_transfer_service_async_client
from aind_data_transfer_service_async_client.models.parameter_response import ParameterResponse
from aind_data_transfer_service_async_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://aind-data-transfer-service
# See configuration.py for a list of all supported configuration parameters.
configuration = aind_data_transfer_service_async_client.Configuration(
    host = "https://aind-data-transfer-service"
)


# Enter a context with an instance of the API client
async with aind_data_transfer_service_async_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = aind_data_transfer_service_async_client.DefaultApi(api_client)
    version = 'version_example' # str | 
    job_type = 'job_type_example' # str | 
    task_id = 'task_id_example' # str | 
    modality = 'modality_example' # str | 
    request_body = None # Dict[str, object] | 

    try:
        # Put Parameter
        api_response = await api_instance.put_modality_parameter(version, job_type, task_id, modality, request_body)
        print("The response of DefaultApi->put_modality_parameter:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DefaultApi->put_modality_parameter: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **version** | **str**|  | 
 **job_type** | **str**|  | 
 **task_id** | **str**|  | 
 **modality** | **str**|  | 
 **request_body** | [**Dict[str, object]**](object.md)|  | 

### Return type

[**ParameterResponse**](ParameterResponse.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**400** | Invalid parameter |  -  |
**401** | User not signed in |  -  |
**500** | Internal error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **put_parameter**
> ParameterResponse put_parameter(version, job_type, task_id, request_body)

Put Parameter

Set parameter in AWS param store based on job_type and task_id.

Returns
-------
JSONResponse

### Example


```python
import aind_data_transfer_service_async_client
from aind_data_transfer_service_async_client.models.parameter_response import ParameterResponse
from aind_data_transfer_service_async_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://aind-data-transfer-service
# See configuration.py for a list of all supported configuration parameters.
configuration = aind_data_transfer_service_async_client.Configuration(
    host = "https://aind-data-transfer-service"
)


# Enter a context with an instance of the API client
async with aind_data_transfer_service_async_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = aind_data_transfer_service_async_client.DefaultApi(api_client)
    version = 'version_example' # str | 
    job_type = 'job_type_example' # str | 
    task_id = 'task_id_example' # str | 
    request_body = None # Dict[str, object] | 

    try:
        # Put Parameter
        api_response = await api_instance.put_parameter(version, job_type, task_id, request_body)
        print("The response of DefaultApi->put_parameter:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DefaultApi->put_parameter: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **version** | **str**|  | 
 **job_type** | **str**|  | 
 **task_id** | **str**|  | 
 **request_body** | [**Dict[str, object]**](object.md)|  | 

### Return type

[**ParameterResponse**](ParameterResponse.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**400** | Invalid parameter |  -  |
**401** | User not signed in |  -  |
**500** | Internal error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **put_step_preset_v3**
> ParameterResponse put_step_preset_v3(step, preset, request_body)

Put Step Preset V3

Set a v3 step preset in AWS param store based on step and preset name.

Returns
-------
JSONResponse

### Example


```python
import aind_data_transfer_service_async_client
from aind_data_transfer_service_async_client.models.parameter_response import ParameterResponse
from aind_data_transfer_service_async_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://aind-data-transfer-service
# See configuration.py for a list of all supported configuration parameters.
configuration = aind_data_transfer_service_async_client.Configuration(
    host = "https://aind-data-transfer-service"
)


# Enter a context with an instance of the API client
async with aind_data_transfer_service_async_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = aind_data_transfer_service_async_client.DefaultApi(api_client)
    step = 'step_example' # str | 
    preset = 'preset_example' # str | 
    request_body = None # Dict[str, Optional[object]] | 

    try:
        # Put Step Preset V3
        api_response = await api_instance.put_step_preset_v3(step, preset, request_body)
        print("The response of DefaultApi->put_step_preset_v3:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DefaultApi->put_step_preset_v3: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **step** | **str**|  | 
 **preset** | **str**|  | 
 **request_body** | [**Dict[str, Optional[object]]**](object.md)|  | 

### Return type

[**ParameterResponse**](ParameterResponse.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**400** | Invalid parameter |  -  |
**401** | User not signed in |  -  |
**500** | Internal error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **submit_jobs**
> SubmitJobsResponse submit_jobs(submit_job_request_v2)

Submit Jobs V2

Post SubmitJobRequestV2 raw json to Airflow to process.

Returns
-------
JSONResponse

### Example


```python
import aind_data_transfer_service_async_client
from aind_data_transfer_service_async_client.models.submit_job_request_v2 import SubmitJobRequestV2
from aind_data_transfer_service_async_client.models.submit_jobs_response import SubmitJobsResponse
from aind_data_transfer_service_async_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://aind-data-transfer-service
# See configuration.py for a list of all supported configuration parameters.
configuration = aind_data_transfer_service_async_client.Configuration(
    host = "https://aind-data-transfer-service"
)


# Enter a context with an instance of the API client
async with aind_data_transfer_service_async_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = aind_data_transfer_service_async_client.DefaultApi(api_client)
    submit_job_request_v2 = aind_data_transfer_service_async_client.SubmitJobRequestV2() # SubmitJobRequestV2 | 

    try:
        # Submit Jobs V2
        api_response = await api_instance.submit_jobs(submit_job_request_v2)
        print("The response of DefaultApi->submit_jobs:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DefaultApi->submit_jobs: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **submit_job_request_v2** | [**SubmitJobRequestV2**](SubmitJobRequestV2.md)|  | 

### Return type

[**SubmitJobsResponse**](SubmitJobsResponse.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**406** | Invalid request |  -  |
**500** | Internal error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **submit_jobs_v3**
> SubmitJobsResponse submit_jobs_v3(submit_job_request_v3)

Submit Jobs V3

Send a v3 job request to Airflow.

Returns
-------
JSONResponse

### Example


```python
import aind_data_transfer_service_async_client
from aind_data_transfer_service_async_client.models.submit_job_request_v3 import SubmitJobRequestV3
from aind_data_transfer_service_async_client.models.submit_jobs_response import SubmitJobsResponse
from aind_data_transfer_service_async_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://aind-data-transfer-service
# See configuration.py for a list of all supported configuration parameters.
configuration = aind_data_transfer_service_async_client.Configuration(
    host = "https://aind-data-transfer-service"
)


# Enter a context with an instance of the API client
async with aind_data_transfer_service_async_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = aind_data_transfer_service_async_client.DefaultApi(api_client)
    submit_job_request_v3 = aind_data_transfer_service_async_client.SubmitJobRequestV3() # SubmitJobRequestV3 | 

    try:
        # Submit Jobs V3
        api_response = await api_instance.submit_jobs_v3(submit_job_request_v3)
        print("The response of DefaultApi->submit_jobs_v3:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DefaultApi->submit_jobs_v3: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **submit_job_request_v3** | [**SubmitJobRequestV3**](SubmitJobRequestV3.md)|  | 

### Return type

[**SubmitJobsResponse**](SubmitJobsResponse.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**406** | Invalid request |  -  |
**500** | Internal error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **validate_csv**
> ValidateCsvResponse validate_csv(file)

Validate Csv

Validate a csv or xlsx file. Return parsed contents as json.

Returns
-------
JSONResponse

### Example


```python
import aind_data_transfer_service_async_client
from aind_data_transfer_service_async_client.models.validate_csv_response import ValidateCsvResponse
from aind_data_transfer_service_async_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://aind-data-transfer-service
# See configuration.py for a list of all supported configuration parameters.
configuration = aind_data_transfer_service_async_client.Configuration(
    host = "https://aind-data-transfer-service"
)


# Enter a context with an instance of the API client
async with aind_data_transfer_service_async_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = aind_data_transfer_service_async_client.DefaultApi(api_client)
    file = None # bytes | 

    try:
        # Validate Csv
        api_response = await api_instance.validate_csv(file)
        print("The response of DefaultApi->validate_csv:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DefaultApi->validate_csv: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **file** | **bytes**|  | 

### Return type

[**ValidateCsvResponse**](ValidateCsvResponse.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: multipart/form-data
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**406** | Invalid file |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **validate_csv_v3**
> ValidateCsvV3Response validate_csv_v3(file, transfer_version=transfer_version)

Validate Csv V3

Validate a csv or xlsx file of v2 or v3 jobs. Return parsed contents as json.

The transfer_version form field sets whether the rows are v2 or v3 jobs. If it isn't
set, files with a data_root column are v3 and other files are v2.

Returns
-------
JSONResponse

### Example


```python
import aind_data_transfer_service_async_client
from aind_data_transfer_service_async_client.models.validate_csv_v3_response import ValidateCsvV3Response
from aind_data_transfer_service_async_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://aind-data-transfer-service
# See configuration.py for a list of all supported configuration parameters.
configuration = aind_data_transfer_service_async_client.Configuration(
    host = "https://aind-data-transfer-service"
)


# Enter a context with an instance of the API client
async with aind_data_transfer_service_async_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = aind_data_transfer_service_async_client.DefaultApi(api_client)
    file = None # bytes | 
    transfer_version = 'transfer_version_example' # str | Version of the jobs in the file. If not set, files with a data_root column are v3 and other files are v2. (optional)

    try:
        # Validate Csv V3
        api_response = await api_instance.validate_csv_v3(file, transfer_version=transfer_version)
        print("The response of DefaultApi->validate_csv_v3:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DefaultApi->validate_csv_v3: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **file** | **bytes**|  | 
 **transfer_version** | **str**| Version of the jobs in the file. If not set, files with a data_root column are v3 and other files are v2. | [optional] 

### Return type

[**ValidateCsvV3Response**](ValidateCsvV3Response.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: multipart/form-data
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**406** | Invalid file |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **validate_json**
> ValidateJsonResponse validate_json(submit_job_request_v2)

Validate Json V2

Validate raw json against data transfer models.

Returns validated json or errors if request is invalid.

Returns
-------
JSONResponse

### Example


```python
import aind_data_transfer_service_async_client
from aind_data_transfer_service_async_client.models.submit_job_request_v2 import SubmitJobRequestV2
from aind_data_transfer_service_async_client.models.validate_json_response import ValidateJsonResponse
from aind_data_transfer_service_async_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://aind-data-transfer-service
# See configuration.py for a list of all supported configuration parameters.
configuration = aind_data_transfer_service_async_client.Configuration(
    host = "https://aind-data-transfer-service"
)


# Enter a context with an instance of the API client
async with aind_data_transfer_service_async_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = aind_data_transfer_service_async_client.DefaultApi(api_client)
    submit_job_request_v2 = aind_data_transfer_service_async_client.SubmitJobRequestV2() # SubmitJobRequestV2 | 

    try:
        # Validate Json V2
        api_response = await api_instance.validate_json(submit_job_request_v2)
        print("The response of DefaultApi->validate_json:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DefaultApi->validate_json: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **submit_job_request_v2** | [**SubmitJobRequestV2**](SubmitJobRequestV2.md)|  | 

### Return type

[**ValidateJsonResponse**](ValidateJsonResponse.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**406** | Invalid request |  -  |
**500** | Internal error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **validate_json_v3**
> ValidateJsonResponse validate_json_v3(submit_job_request_v3)

Validate Json V3

Validate a v3 job request.

Returns
-------
JSONResponse

### Example


```python
import aind_data_transfer_service_async_client
from aind_data_transfer_service_async_client.models.submit_job_request_v3 import SubmitJobRequestV3
from aind_data_transfer_service_async_client.models.validate_json_response import ValidateJsonResponse
from aind_data_transfer_service_async_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://aind-data-transfer-service
# See configuration.py for a list of all supported configuration parameters.
configuration = aind_data_transfer_service_async_client.Configuration(
    host = "https://aind-data-transfer-service"
)


# Enter a context with an instance of the API client
async with aind_data_transfer_service_async_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = aind_data_transfer_service_async_client.DefaultApi(api_client)
    submit_job_request_v3 = aind_data_transfer_service_async_client.SubmitJobRequestV3() # SubmitJobRequestV3 | 

    try:
        # Validate Json V3
        api_response = await api_instance.validate_json_v3(submit_job_request_v3)
        print("The response of DefaultApi->validate_json_v3:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DefaultApi->validate_json_v3: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **submit_job_request_v3** | [**SubmitJobRequestV3**](SubmitJobRequestV3.md)|  | 

### Return type

[**ValidateJsonResponse**](ValidateJsonResponse.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**406** | Invalid request |  -  |
**500** | Internal error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

