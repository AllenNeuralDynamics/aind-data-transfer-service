"""Write the server's OpenAPI schema to openapi.json."""

import json
import os
import sys

from aind_data_transfer_service_server.settings import Settings

if __name__ == "__main__":
    # The schema doesn't depend on settings, but the server needs them to import
    for name, field in Settings.model_fields.items():
        if field.is_required():
            os.environ.setdefault(name.upper(), "placeholder")
    from aind_data_transfer_service_server.server import app

    output = sys.argv[1] if len(sys.argv) > 1 else "openapi.json"
    with open(output, "w") as f:
        json.dump(app.openapi(), f, indent=2)
