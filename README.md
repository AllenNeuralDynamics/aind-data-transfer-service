# aind-data-transfer-service

![Version](https://img.shields.io/badge/version-2.3.0-black)
[![Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)
![Interrogate](https://img.shields.io/badge/interrogate-100.0%25-brightgreen)
![Coverage](https://img.shields.io/badge/coverage-100%25-brightgreen)
[![License](https://img.shields.io/badge/license-MIT-blue)](LICENSE)
![Python](https://img.shields.io/badge/python->=3.10,<=3.13-blue?logo=python)
![support](https://img.shields.io/badge/support-supported-brightgreen)

This service can be used to upload data stored in shared network drives (e.g., VAST) to the Cloud. It uses FastAPI/Starlette to process a job submission csv/xlsx file or JSON payload, and triggers a data transfer job in an on-premise HPC. Based on the information provided in the job submission, the data upload process fetches the appropriate metadata and starts the upload process.

More information can be found at [readthedocs](https://aind-data-transfer-service.readthedocs.io).

## Development

Install the server and development dependencies from the root of the repository:

```bash
uv sync
```

Please test your changes using linting and testing:

```bash
uv run interrogate --verbose # Checks docstring coverage
uv run ruff check # Runs format checks
uv run pytest # Check tests and test coverage
```

See the [contributor guidelines](https://aind-data-transfer-service.readthedocs.io/en/latest/Contributing.html) for more details.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Template

Generated from [python-templates](https://github.com/AllenNeuralDynamics/python-templates) (`library-template` @ `a6c20b5`).
The template version is also recorded in `.copier-answers.yml`. To pull in template changes, run `uvx copier update`.
