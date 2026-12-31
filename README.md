# aind-data-transfer-service

This service can be used to upload data stored in shared network drives (e.g., VAST) to the Cloud. It uses FastAPI/Starlette to process a job submission csv/xlsx file or JSON payload, and triggers a data transfer job in an on-premise HPC.

| Folder | Contents |
| --- | --- |
| [aind-data-transfer-service-server](aind-data-transfer-service-server) | The FastAPI service and its Docker image |

More information can be found at [readthedocs](https://aind-data-transfer-service.readthedocs.io).
