"""Tests routes.auth module."""

from unittest.mock import AsyncMock, MagicMock, patch

import pytest
from authlib.integrations.starlette_client import OAuthError
from fastapi.responses import JSONResponse
from fastapi.testclient import TestClient
from pydantic import SecretStr

from aind_data_transfer_service_server.errors import INTERNAL_ERROR_CONTENT
from aind_data_transfer_service_server.routes.auth import set_oauth


@pytest.mark.asyncio
class TestAuth:
    """Tests routes.auth."""

    @patch("aind_data_transfer_service_server.routes.auth.OAuth")
    async def test_login(
        self,
        mock_set_oauth: MagicMock,
        client: TestClient,
        caplog: pytest.LogCaptureFixture,
    ) -> None:
        """Tests the login function."""
        mock_set_oauth.return_value.azure.authorize_redirect = AsyncMock(
            return_value=JSONResponse(
                content={
                    "message": "mock_redirect_url",
                },
                status_code=200,
            )
        )
        response = client.get("/login")
        assert response.status_code == 200
        assert 0 == len(caplog.messages)

    @patch("aind_data_transfer_service_server.settings.settings.authority", "https://authority")
    @patch(
        "aind_data_transfer_service_server.settings.settings.client_secret",
        SecretStr("client_secret"),
    )
    @patch("aind_data_transfer_service_server.settings.settings.client_id", "client_id")
    @patch("aind_data_transfer_service_server.routes.auth.OAuth")
    async def test_set_oauth(self, mock_oauth: MagicMock) -> None:
        """Tests OAuth is registered with the SSO values from settings."""
        oauth = set_oauth()
        assert mock_oauth.return_value == oauth
        oauth.register.assert_called_once_with(
            name="azure",
            client_id="client_id",
            client_secret="client_secret",
            server_metadata_url="https://authority",
            client_kwargs={"scope": "openid email profile"},
        )

    @patch("aind_data_transfer_service_server.routes.auth.RedirectResponse")
    @patch("fastapi.Request.session")
    async def test_logout(
        self,
        mock_session: MagicMock,
        mock_redirect: MagicMock,
        client: TestClient,
        caplog: pytest.LogCaptureFixture,
    ) -> None:
        """Tests logout clears user from session and redirects to index."""
        expected_user = {"name": "test_user", "email": "test_email"}
        mock_session.get.return_value = expected_user
        mock_redirect.return_value = JSONResponse(
            content={"message": "Redirecting to index"},
            status_code=307,
        )
        response = client.get("/logout")
        mock_redirect.assert_called_once_with(url="/")
        assert 0 == len(caplog.messages)
        assert response.status_code == 307

    @patch("aind_data_transfer_service_server.routes.auth.OAuth")
    async def test_auth_session_max_age(
        self, mock_set_oauth: MagicMock, client: TestClient
    ) -> None:
        """Tests the session cookie set at sign-in expires after session_max_age."""
        mock_set_oauth.return_value.azure.authorize_access_token = AsyncMock(
            return_value={"userinfo": {"some_user": "info"}}
        )
        response = client.get("/auth", follow_redirects=False)
        assert "Max-Age=28800" in response.headers["set-cookie"]

    @patch("aind_data_transfer_service_server.routes.auth.OAuth")
    async def test_auth(
        self,
        mock_set_oauth: MagicMock,
        client: TestClient,
        caplog: pytest.LogCaptureFixture,
    ) -> None:
        """Tests the auth callback function."""
        mock_set_oauth.return_value.azure.authorize_access_token = AsyncMock(
            return_value={"userinfo": {"some_user": "info"}}
        )
        response = client.get("/auth")
        mock_oauth = mock_set_oauth.return_value
        mock_azure = mock_oauth.azure
        mock_azure.authorize_access_token.assert_called_once()
        assert response.status_code == 200
        assert 0 == len(caplog.messages)

    @patch("aind_data_transfer_service_server.routes.auth.OAuth")
    async def test_auth_error(
        self,
        mock_set_oauth: MagicMock,
        client: TestClient,
        caplog: pytest.LogCaptureFixture,
    ) -> None:
        """Tests an error in the auth callback function."""
        mock_set_oauth.return_value.azure.authorize_access_token = AsyncMock(
            side_effect=OAuthError("Error Logging In")
        )
        response = client.get("/auth")
        assert response.status_code == 500
        assert response.json() == INTERNAL_ERROR_CONTENT
        assert "Unexpected error in GET /auth" in caplog.text

    @patch("aind_data_transfer_service_server.routes.auth.OAuth")
    async def test_auth_error_userinfo(
        self,
        mock_set_oauth: MagicMock,
        client: TestClient,
        caplog: pytest.LogCaptureFixture,
    ) -> None:
        """Tests the auth callback function when userinfo is not provided."""
        mock_set_oauth.return_value.azure.authorize_access_token = AsyncMock(
            return_value={"invalid": {"some_user": "info"}}
        )
        response = client.get("/auth")
        assert response.status_code == 500
        assert response.json() == INTERNAL_ERROR_CONTENT
        assert "User info not found in access token." in caplog.text
