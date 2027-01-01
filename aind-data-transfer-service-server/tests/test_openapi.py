"""Tests that the OpenAPI schema describes the API for the generated clients."""

import json

from fastapi.testclient import TestClient


def _refs(node: object) -> list[str]:
    """
    Collect every $ref in a schema.

    Parameters
    ----------
    node : object

    Returns
    -------
    list[str]
    """
    if isinstance(node, dict):
        refs = [node["$ref"]] if "$ref" in node else []
        return refs + [r for v in node.values() for r in _refs(v)]
    if isinstance(node, list):
        return [r for v in node for r in _refs(v)]
    return []


def test_api_operations_are_documented(client: TestClient) -> None:
    """Tests every /api route has an operation id and a 200 response schema."""
    from aind_data_transfer_service_server.routes import jobs, jobs_v3, parameters

    schema = client.get("/openapi.json").json()
    # Plain Starlette routes would be missing from the schema
    assert not [r for r in client.app.routes if getattr(r, "path", "").startswith("/api/")]
    api_routes = {
        (method, route.path_format)
        for router in (jobs.router, jobs_v3.router, parameters.router)
        for route in router.routes
        for method in route.methods
    }
    documented = {(method.upper(), path) for path, ops in schema["paths"].items() for method in ops}
    assert api_routes == documented
    operation_ids = []
    for ops in schema["paths"].values():
        for op in ops.values():
            operation_ids.append(op["operationId"])
            content = op["responses"]["200"]["content"]
            assert all("schema" in c for c in content.values())
    assert len(operation_ids) == len(set(operation_ids))


def test_schema_refs_resolve(client: TestClient) -> None:
    """Tests every $ref points to a schema component, including request models."""
    schema = client.get("/openapi.json").json()
    components = schema["components"]["schemas"]
    for ref in _refs(schema):
        assert ref.removeprefix("#/components/schemas/") in components, ref
    submit = schema["paths"]["/api/v2/submit_jobs"]["post"]["requestBody"]
    assert submit["content"]["application/json"]["schema"] == {
        "$ref": "#/components/schemas/SubmitJobRequestV2"
    }


def test_openapi_schema_cached(client: TestClient) -> None:
    """Tests the schema is built once."""
    first = client.app.openapi()
    assert client.app.openapi() is first
    assert json.loads(client.get("/openapi.json").content) == first


def test_openapi_license(client: TestClient) -> None:
    """Tests the license is in the schema, for the generated client metadata."""
    assert client.app.openapi()["info"]["license"] == {"name": "MIT", "identifier": "MIT"}


def test_v2_tasks_are_plain_objects(client: TestClient) -> None:
    """Tests v2 task values are plain objects, so clients send them as written."""
    schema = client.get("/openapi.json").json()
    tasks = schema["components"]["schemas"]["UploadJobConfigsV2"]["properties"]["tasks"]
    assert {"type": "object"} == tasks["additionalProperties"]
