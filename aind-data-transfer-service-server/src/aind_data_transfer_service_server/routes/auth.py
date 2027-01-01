"""Routes to log in and out."""

from authlib.integrations.starlette_client import OAuth
from fastapi import Request
from fastapi.responses import JSONResponse, Response
from starlette.responses import RedirectResponse

from aind_data_transfer_service_server.settings import settings


def set_oauth() -> OAuth:
    """
    Set up OAuth for the service.

    Returns
    -------
    OAuth
    """
    oauth = OAuth()
    client_secret = settings.client_secret
    oauth.register(
        name="azure",
        client_id=settings.client_id,
        client_secret=None if client_secret is None else client_secret.get_secret_value(),
        server_metadata_url=settings.authority,
        client_kwargs={"scope": "openid email profile"},
    )
    return oauth


async def login(request: Request) -> RedirectResponse:
    """
    Redirect to Azure login page.

    Returns
    -------
    RedirectResponse
    """
    if settings.env_name == "local":
        request.session["user"] = {"name": "local user"}
        return RedirectResponse(url="/admin")
    oauth = set_oauth()
    redirect_uri = request.url_for("auth")
    response = await oauth.azure.authorize_redirect(request, redirect_uri)
    return response


async def logout(request: Request) -> RedirectResponse:
    """
    Logout user and clear session.

    Returns
    -------
    RedirectResponse
    """
    request.session.pop("user", None)
    return RedirectResponse(url="/")


async def auth(request: Request) -> Response:
    """
    Authenticate user and store user info in session.

    Returns
    -------
    Response
    """  # noqa: DOC501 - the ValueError is caught below
    oauth = set_oauth()
    try:
        token = await oauth.azure.authorize_access_token(request)
        user = token.get("userinfo")
        if not user:
            raise ValueError("User info not found in access token.")
        request.session["user"] = dict(user)
    except Exception as error:
        return JSONResponse(
            content={
                "message": "Error Logging In",
                "data": {"error": f"{error.__class__.__name__}{error.args}"},
            },
            status_code=500,
        )
    return RedirectResponse(url="/admin")
