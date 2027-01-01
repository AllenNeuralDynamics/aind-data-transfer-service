"""Helpers to describe the API in the OpenAPI schema."""

from pydantic import BaseModel

from aind_data_transfer_service_server.models.api import (
    ErrorResponse,
)


def _param(name: str, location: str, schema: dict, required: bool = True) -> dict:
    """
    Describe a parameter for the OpenAPI schema.

    Parameters
    ----------
    name : str
    location : str
      Either "path" or "query".
    schema : dict
    required : bool

    Returns
    -------
    dict
    """
    return {"name": name, "in": location, "required": required, "schema": schema}


def _json_body(schema: dict) -> dict:
    """
    Describe a required json request body for the OpenAPI schema.

    Parameters
    ----------
    schema : dict

    Returns
    -------
    dict
    """
    return {"requestBody": {"required": True, "content": {"application/json": {"schema": schema}}}}


def _ref(model: type[BaseModel]) -> dict:
    """
    Point to a model in the OpenAPI schema components.

    Parameters
    ----------
    model : type[BaseModel]

    Returns
    -------
    dict
    """
    return {"$ref": f"#/components/schemas/{model.__name__}"}


# Handlers read the request directly, so their validation and error responses
# stay the same. The schema below describes them for the generated clients.
_STR = {"type": "string"}
_INT = {"type": "integer"}
_JOB_TYPE_PATH = [_param("job_type", "path", _STR), _param("task_id", "path", _STR)]
_MODALITY_PATH = [_param("modality", "path", _STR)]
_VERSION_PATH = [_param("version", "path", _STR)]
_ERRORS = {
    406: {"model": ErrorResponse, "description": "Invalid request"},
    500: {"model": ErrorResponse, "description": "Internal error"},
}
