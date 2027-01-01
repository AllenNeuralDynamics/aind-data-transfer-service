"""Handling for unexpected errors."""

import logging
from collections.abc import Awaitable, Callable

from fastapi import Request
from fastapi.responses import JSONResponse, Response

INTERNAL_ERROR_CONTENT = {
    "message": "Internal server error",
    "data": {"errors": ["Internal server error"]},
}


async def internal_error_middleware(
    request: Request, call_next: Callable[[Request], Awaitable[Response]]
) -> Response:
    """
    Log unexpected errors and return a generic 500 response.

    Parameters
    ----------
    request : Request
    call_next : Callable[[Request], Awaitable[Response]]

    Returns
    -------
    Response
    """
    try:
        return await call_next(request)
    except Exception:
        logging.exception(f"Unexpected error in {request.method} {request.url.path}")
        return JSONResponse(status_code=500, content=INTERNAL_ERROR_CONTENT)
