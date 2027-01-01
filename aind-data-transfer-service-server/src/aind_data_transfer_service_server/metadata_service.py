"""Calls to aind-metadata-service."""

from typing import List

from fastapi_cache.decorator import cache
from httpx2 import AsyncClient

from aind_data_transfer_service_server.settings import settings


@cache(300)
async def get_project_names() -> List[str]:
    """
    Get a list of project_names.

    Returns
    -------
    List[str]
    """
    async with AsyncClient() as async_client:
        response = await async_client.get(settings.aind_metadata_service_project_names_url)
        response.raise_for_status()
        project_names = response.json()["data"]
    return project_names
