"""Write the server's OpenAPI schema to openapi.json."""

import json
import os
import sys

# The schema doesn't depend on settings, but the server needs the required
# ones to import. Keep this list in sync with the required fields in settings.py.
REQUIRED_SETTINGS = [
    "APP_SECRET_KEY",
    "AIND_AIRFLOW_SERVICE_URL",
    "AIND_AIRFLOW_SERVICE_JOBS_URL",
    "AIND_AIRFLOW_SERVICE_USER",
    "AIND_AIRFLOW_SERVICE_PASSWORD",
    "AIND_AIRFLOW_PARAM_PREFIX",
    "AIND_METADATA_SERVICE_PROJECT_NAMES_URL",
]

# Hosts the generated clients can target; the first entry is their default host.
SERVERS = [
    {"url": "https://aind-data-transfer-service", "description": "Production server"},
    {
        "url": "https://aind-data-transfer-service-dev",
        "description": "Development server",
    },
]

if __name__ == "__main__":
    for name in REQUIRED_SETTINGS:
        os.environ.setdefault(name, "placeholder")
    from aind_data_transfer_service_server.main import app

    output = sys.argv[1] if len(sys.argv) > 1 else "openapi.json"
    with open(output, "w") as f:
        json.dump({**app.openapi(), "servers": SERVERS}, f, indent=2)
