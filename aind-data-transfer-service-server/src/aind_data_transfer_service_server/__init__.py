"""Package for data transfer service api."""

import logging.config
import os
from datetime import datetime, timezone
from importlib.metadata import version
from logging import LogRecord

import yaml
from pythonjsonlogger import json as log_json

from aind_data_transfer_service_server.settings import LoggingSettings

__version__ = version("aind-data-transfer-service-server")


# We want to standardize the timestamp format to UTC and ISO-8601, which
# requires a custom formatter and can't be done through configuration only.
class CustomJsonFormatter(log_json.JsonFormatter):
    """Custom class to format log timestamps as ISO-8601 UTC."""

    def formatTime(self, record: LogRecord, datefmt: str | None = None) -> str:
        """
        Format timestamp as ISO-8601 UTC.

        Parameters
        ----------
        record : LogRecord
        datefmt : str, optional
          Default is None. Unused parameter, kept for signature compatibility.

        Returns
        -------
        str

        """
        dt = datetime.fromtimestamp(record.created, tz=timezone.utc)
        return dt.strftime("%Y-%m-%dT%H:%M:%S.%fZ")


_logging_settings = LoggingSettings()
if os.path.isfile(_logging_settings.logging_config_file):
    config_path = _logging_settings.logging_config_file
    with open(config_path, "rt") as f:
        config = yaml.safe_load(f.read())
    logging.config.dictConfig(config)
    logging.info(f"Found logging file at: {config_path}")
else:
    logging.basicConfig(
        level=_logging_settings.log_level,
    )
