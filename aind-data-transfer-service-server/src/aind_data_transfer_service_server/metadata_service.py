"""Calls to aind-metadata-service."""

from typing import List

from httpx import AsyncClient

from aind_data_transfer_service_server.settings import settings


async def get_project_names() -> List[str]:
    """
    Get a list of project_names.

    Returns
    -------
    List[str]
    """
    # TODO: Cache response for 5 minutes
    async with AsyncClient() as async_client:
        response = await async_client.get(settings.aind_metadata_service_project_names_url)
        response.raise_for_status()
        project_names = response.json()["data"]
    return project_names
