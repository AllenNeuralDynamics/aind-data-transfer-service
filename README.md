# aind-data-transfer-service

This service can be used to upload data stored in shared network drives (e.g., VAST) to the Cloud. It uses FastAPI/Starlette to process a job submission csv/xlsx file or JSON payload, and triggers a data transfer job in an on-premise HPC.

| Folder | Contents |
| --- | --- |
| [aind-data-transfer-service-server](aind-data-transfer-service-server) | The FastAPI service and its Docker image |
| [aind-data-transfer-service-client](aind-data-transfer-service-client) | Python client, generated from the server's OpenAPI schema on each release |
| [aind-data-transfer-service-async-client](aind-data-transfer-service-async-client) | Async Python client, generated the same way |

More information can be found at [readthedocs](https://aind-data-transfer-service.readthedocs.io).

## Installing a client

From PyPI:

```bash
pip install aind-data-transfer-service-client
```

From GitHub, at a release tag:

```bash
pip install "git+https://github.com/AllenNeuralDynamics/aind-data-transfer-service@v3.0.0#subdirectory=aind-data-transfer-service-client"
```

The `aind-data-transfer-service` package on PyPI (2.x) is no longer updated. It still works for v2 job submissions.

## Generating the clients locally

The clients are generated and committed by the release workflow. To generate them locally, with Docker and uv installed, run:

```bash
scripts/generate_clients.sh
```
