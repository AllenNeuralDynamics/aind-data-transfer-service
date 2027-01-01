# aind-data-transfer-service-server

![Version](https://img.shields.io/badge/version-2.3.0-black)
[![Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)
![Interrogate](https://img.shields.io/badge/interrogate-100.0%25-brightgreen)
![Coverage](https://img.shields.io/badge/coverage-100%25-brightgreen)
[![License](https://img.shields.io/badge/license-MIT-blue)](LICENSE)
![Python](https://img.shields.io/badge/python->=3.11,<=3.13-blue?logo=python)
![support](https://img.shields.io/badge/support-supported-brightgreen)

This service can be used to upload data stored in shared network drives (e.g., VAST) to the Cloud. It uses FastAPI/Starlette to process a job submission csv/xlsx file or JSON payload, and triggers a data transfer job in an on-premise HPC. Based on the information provided in the job submission, the data upload process fetches the appropriate metadata and starts the upload process.

More information can be found at [readthedocs](https://aind-data-transfer-service.readthedocs.io).

## Development

Install the server and development dependencies from this folder:

```bash
uv sync
```

Please test your changes using linting and testing:

```bash
uv run interrogate --verbose # Checks docstring coverage
uv run ruff check # Runs format checks
uv run pytest # Check tests and test coverage
```

### Running the server locally

The server reads its settings from environment variables. To start it with placeholder values, create a `.env` file in this folder (it's gitignored):

```bash
ENV_NAME=local
APP_SECRET_KEY=local-secret
AIND_AIRFLOW_SERVICE_URL=http://localhost:8080/api/v1/dags/run_list_of_jobs/dagRuns
AIND_AIRFLOW_SERVICE_JOBS_URL=http://localhost:8080/api/v1/dags
AIND_AIRFLOW_SERVICE_USER=placeholder
AIND_AIRFLOW_SERVICE_PASSWORD=placeholder
AIND_AIRFLOW_PARAM_PREFIX=/aind/dev/airflow/variables/job_types
AIND_METADATA_SERVICE_PROJECT_NAMES_URL=http://localhost:8080/project_names
```

Then start the server and open http://localhost:5000:

```bash
uv run --env-file .env uvicorn aind_data_transfer_service_server.main:app --reload --port 5000
```

With placeholder values, the pages and job templates load, but anything that calls Airflow (job status, submitting jobs, validating v2 files) or Parameter Store (the Job Parameters page, validating v3 files) returns an error. To read the dev Parameter Store, also set `AWS_DEFAULT_REGION=us-west-2` and AWS credentials that can read it, for example with `AWS_PROFILE`. With `ENV_NAME=local`, Log in signs you in as "local user" without SSO, so you can edit parameters.

See the [contributor guidelines](https://aind-data-transfer-service.readthedocs.io/en/latest/Contributing.html) for more details.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Template

Generated from [python-templates](https://github.com/AllenNeuralDynamics/python-templates) (`library-template` @ `a6c20b5`).
The template version is also recorded in `.copier-answers.yml`. To pull in template changes, run `uvx copier update`.
