"""Tests airflow module."""

import pytest
from httpx2 import AsyncClient

from aind_data_transfer_service_server import airflow


@pytest.mark.asyncio
class TestAirflow:
    """Tests airflow."""

    async def test_airflow_client_lifespan(self) -> None:
        """Tests the shared client is open during the lifespan and closed after."""
        async with airflow.airflow_client_lifespan():
            client = airflow.airflow_client()
            assert isinstance(client, AsyncClient)
            assert client.auth is not None
            assert not client.is_closed
        assert client.is_closed
        assert airflow.airflow_client() is None
