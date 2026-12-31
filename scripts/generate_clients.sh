#!/usr/bin/env bash
# Generate the sync and async Python clients from the server's OpenAPI schema.
# Usage: scripts/generate_clients.sh [version]. Defaults to the server version.
set -euo pipefail

cd "$(dirname "$0")/.."
SERVER=aind-data-transfer-service-server
VERSION="${1:-$(uv version --short --project "$SERVER")}"

uv run --project "$SERVER" --no-dev --extra server python scripts/generate_openapi.py openapi.json

generate() {
  local config=$1 output=$2
  rm -rf "$output"
  docker run --rm -u "$(id -u):$(id -g)" -v "$PWD:/local" \
    openapitools/openapi-generator-cli:v7.13.0 generate \
    -i /local/openapi.json -g python -c "/local/$config" -o "/local/$output" \
    --git-user-id AllenNeuralDynamics --git-repo-id aind-data-transfer-service \
    --additional-properties "packageVersion=$VERSION"
  rm -rf "$output/.github" "$output/.gitignore" "$output/.gitlab-ci.yml" \
    "$output/.travis.yml" "$output/git_push.sh"
}

generate openapirc.json aind-data-transfer-service-client
generate openapirc_async.json aind-data-transfer-service-async-client
