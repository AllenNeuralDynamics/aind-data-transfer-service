"""Calls to AWS Parameter Store for job type parameters."""

import asyncio
import json
import logging
import re
from typing import TYPE_CHECKING, Dict, List

import boto3
from fastapi_cache import FastAPICache
from fastapi_cache.decorator import cache

from aind_data_transfer_service_server.models.internal import (
    JobParamInfo,
    StepPresetInfo,
)
from aind_data_transfer_service_server.settings import settings

if TYPE_CHECKING:
    from mypy_boto3_ssm.type_defs import PutParameterResultTypeDef

PARAMETERS_CACHE_NAMESPACE = "parameters"


@cache(expire=60, namespace=PARAMETERS_CACHE_NAMESPACE)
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


@cache(expire=60, namespace=PARAMETERS_CACHE_NAMESPACE)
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
    step_presets: Dict[str, List[str]] = dict()
    for info in await asyncio.to_thread(get_step_preset_infos, version):
        step_presets.setdefault(info.step, []).append(info.preset)
    return step_presets


async def clear_parameters_cache() -> None:
    """Clear the cached job types and step presets so saved changes are used right away."""
    await FastAPICache.clear(namespace=PARAMETERS_CACHE_NAMESPACE)


def get_step_preset_parameter_name(version: str, step: str, preset: str) -> str:
    """
    Create the parameter name of a step preset.

    Parameters
    ----------
    version : str
    step : str
    preset : str

    Returns
    -------
    str
    """
    return f"{settings.aind_airflow_step_preset_prefix}/{version}/{step}/{preset}"


def get_step_preset_infos(version: str) -> List[StepPresetInfo]:
    """
    List step presets, stored as {step_preset_prefix}/{version}/{step}/{preset}.

    Parameters
    ----------
    version : str

    Returns
    -------
    List[StepPresetInfo]
    """
    prefix = f"{settings.aind_airflow_step_preset_prefix}/{version}"
    ssm_client = boto3.client("ssm")
    paginator = ssm_client.get_paginator("describe_parameters")
    params_iterator = paginator.paginate(
        ParameterFilters=[{"Key": "Path", "Option": "Recursive", "Values": [prefix]}]
    )
    infos = []
    param_regex = f"{re.escape(prefix)}/(?P<step>[^/]+)/(?P<preset>[^/]+)$"
    for page in params_iterator:
        for param in page["Parameters"]:
            if match := re.match(param_regex, param.get("Name")):
                infos.append(
                    StepPresetInfo.from_aws_describe_parameter(
                        parameter=param,
                        step=match.group("step"),
                        preset=match.group("preset"),
                        version=version,
                    )
                )
            else:
                logging.info(f"Ignoring {param.get('Name')}")
    return infos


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
