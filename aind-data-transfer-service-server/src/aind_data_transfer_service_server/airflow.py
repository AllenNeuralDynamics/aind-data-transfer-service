"""Calls to the Airflow API."""

import json
import logging
from asyncio import gather
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from typing import List, Optional

from fastapi_cache.decorator import cache
from httpx2 import AsyncClient

from aind_data_transfer_service_server.models.internal import (
    AirflowDagRunsRequestParameters,
    AirflowDagRunsResponse,
    JobStatus,
)
from aind_data_transfer_service_server.settings import settings


def _airflow_auth() -> tuple[str, str]:
    """
    Get the Airflow user and password for basic auth.

    Returns
    -------
    tuple[str, str]
    """
    return (
        settings.aind_airflow_service_user,
        settings.aind_airflow_service_password.get_secret_value(),
    )


_client: Optional[AsyncClient] = None


@asynccontextmanager
async def airflow_client_lifespan() -> AsyncIterator[None]:
    """Open the shared Airflow client for the lifespan of the app."""
    global _client
    _client = AsyncClient(auth=_airflow_auth())
    try:
        yield
    finally:
        await _client.aclose()
        _client = None


def airflow_client() -> AsyncClient:
    """
    Get the shared Airflow client.

    Returns
    -------
    AsyncClient
    """
    return _client


@cache(15)
async def get_airflow_jobs(
    dag_ids: list[str],
    page_limit: int,
    page_offset: int,
    states: Optional[list[str]],
    execution_date_gte: Optional[str],
    execution_date_lte: Optional[str],
    order_by: str,
    get_confs: bool,
) -> tuple[int, List[dict]]:
    """
    Get Airflow jobs using input query params.

    If get_confs is true, only the job conf dictionaries are returned.

    Parameters
    ----------
    dag_ids : list[str]
    page_limit : int
    page_offset : int
    states : Optional[list[str]]
    execution_date_gte : Optional[str]
    execution_date_lte : Optional[str]
    order_by : str
    get_confs : bool

    Returns
    -------
    tuple[int, List[dict]]
      The total number of entries and the list of jobs.
    """
    logging.info("Fetching data from airflow server...")

    async def fetch_jobs(
        client: AsyncClient, url: str, request_body: dict
    ) -> tuple[int, List[dict]]:
        """
        Fetch jobs using httpx2 async client.

        Parameters
        ----------
        client : AsyncClient
        url : str
        request_body : dict

        Returns
        -------
        tuple[int, List[dict]]
        """
        response = await client.post(url, json=request_body, timeout=120)
        response.raise_for_status()
        response_jobs = response.json()
        dag_runs = AirflowDagRunsResponse.model_validate_json(json.dumps(response_jobs))
        if get_confs:
            jobs_list_x = [d.conf for d in dag_runs.dag_runs if d.conf]
        else:
            jobs_list_x = [
                JobStatus.from_airflow_dag_run(d).model_dump(mode="json") for d in dag_runs.dag_runs
            ]
        total_entries_x = dag_runs.total_entries
        return (total_entries_x, jobs_list_x)

    airflow_url = settings.aind_airflow_service_jobs_url.strip("/")
    airflow_url = f"{airflow_url}/~/dagRuns/list"
    params = AirflowDagRunsRequestParameters(
        dag_ids=dag_ids,
        page_limit=page_limit,
        page_offset=page_offset,
        states=states,
        execution_date_gte=execution_date_gte,
        execution_date_lte=execution_date_lte,
        order_by=order_by,
    )
    params_dict = json.loads(params.model_dump_json(exclude_none=True))
    # Send request to Airflow to ListDagRuns
    async_client = airflow_client()
    # Fetch initial jobs
    (total_entries, jobs_list) = await fetch_jobs(
        client=async_client,
        url=airflow_url,
        request_body=params_dict,
    )
    # Fetch remaining jobs concurrently
    tasks = list()
    offset = params_dict["page_offset"] + params_dict["page_limit"]
    while offset < total_entries:
        batch_params = {**params_dict, "page_offset": offset}
        tasks.append(
            fetch_jobs(
                client=async_client,
                url=airflow_url,
                request_body=batch_params,
            )
        )
        offset += params_dict["page_limit"]
    batches = await gather(*tasks)
    for _, jobs_batch in batches:
        jobs_list.extend(jobs_batch)
    return (total_entries, jobs_list)
