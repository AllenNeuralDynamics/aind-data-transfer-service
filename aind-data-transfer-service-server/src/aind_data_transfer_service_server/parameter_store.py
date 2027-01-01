"""Calls to AWS Parameter Store for job type parameters."""

import asyncio
import json
import logging
import re
from typing import TYPE_CHECKING, Dict, List

import boto3
from fastapi_cache.decorator import cache

from aind_data_transfer_service_server.models.internal import (
    JobParamInfo,
)
from aind_data_transfer_service_server.settings import settings

if TYPE_CHECKING:
    from mypy_boto3_ssm.type_defs import PutParameterResultTypeDef


@cache(300)
async def get_job_types(version: str) -> List[str]:
    """
    Get a list of job_types.

    Parameters
    ----------
    version : str

    Returns
    -------
    List[str]
    """
    params = await asyncio.to_thread(get_parameter_infos, version)
    job_types = list(set([p.job_type for p in params]))
    return job_types


@cache(300)
async def get_step_presets(version: str) -> Dict[str, List[str]]:
    """
    Get the step preset names for each step.

    Parameters
    ----------
    version : str

    Returns
    -------
    Dict[str, List[str]]
      Step names mapped to their preset names.
    """
    return await asyncio.to_thread(_list_step_presets, version)


def _list_step_presets(version: str) -> Dict[str, List[str]]:
    """
    List step presets, stored as {step_preset_prefix}/{version}/{step}/{name}.

    Parameters
    ----------
    version : str

    Returns
    -------
    Dict[str, List[str]]
    """
    prefix = f"{settings.aind_airflow_step_preset_prefix}/{version}"
    ssm_client = boto3.client("ssm")
    paginator = ssm_client.get_paginator("describe_parameters")
    params_iterator = paginator.paginate(
        ParameterFilters=[{"Key": "Path", "Option": "Recursive", "Values": [prefix]}]
    )
    step_presets: Dict[str, List[str]] = dict()
    param_regex = f"{re.escape(prefix)}/(?P<step>[^/]+)/(?P<name>[^/]+)$"
    for page in params_iterator:
        for param in page["Parameters"]:
            if match := re.match(param_regex, param.get("Name")):
                step_presets.setdefault(match.group("step"), []).append(match.group("name"))
            else:
                logging.info(f"Ignoring {param.get('Name')}")
    return step_presets


def get_parameter_infos(version: str) -> List[JobParamInfo]:
    """
    Get a list of job_type parameters.

    Parameters
    ----------
    version : str

    Returns
    -------
    List[JobParamInfo]
    """
    ssm_client = boto3.client("ssm")
    paginator = ssm_client.get_paginator("describe_parameters")
    params_iterator = paginator.paginate(
        ParameterFilters=[
            {
                "Key": "Path",
                "Option": "Recursive",
                "Values": [
                    JobParamInfo.get_parameter_prefix(settings.aind_airflow_param_prefix, version)
                ],
            }
        ]
    )
    params = []
    param_regex = JobParamInfo.get_parameter_regex(settings.aind_airflow_param_prefix, version)
    for page in params_iterator:
        for param in page["Parameters"]:
            if match := re.match(param_regex, param.get("Name")):
                param_info = JobParamInfo.from_aws_describe_parameter(
                    parameter=param,
                    job_type=match.group("job_type"),
                    task_id=match.group("task_id"),
                    modality=match.group("modality"),
                    version=version,
                )
                params.append(param_info)
            else:
                logging.info(f"Ignoring {param.get('Name')}")
    return params


def get_parameter_value(param_name: str) -> dict:
    """
    Get a parameter value from AWS param store based on parameter name.

    Parameters
    ----------
    param_name : str

    Returns
    -------
    dict
    """
    ssm_client = boto3.client("ssm")
    param_response = ssm_client.get_parameter(Name=param_name, WithDecryption=True)
    param_value = json.loads(param_response["Parameter"]["Value"])
    return param_value


def put_parameter_value(param_name: str, param_value: dict) -> "PutParameterResultTypeDef":
    """
    Set a parameter value in AWS param store based on parameter name.

    Parameters
    ----------
    param_name : str
    param_value : dict

    Returns
    -------
    PutParameterResultTypeDef
    """
    param_value_str = json.dumps(param_value)
    ssm_client = boto3.client("ssm")
    result = ssm_client.put_parameter(
        Name=param_name,
        Value=param_value_str,
        Type="String",
        Overwrite=True,
    )
    return result
