"""Write the server's OpenAPI schema to openapi.json."""

import json
import sys

from aind_data_transfer_service_server.server import app

if __name__ == "__main__":
    output = sys.argv[1] if len(sys.argv) > 1 else "openapi.json"
    with open(output, "w") as f:
        json.dump(app.openapi(), f, indent=2)
