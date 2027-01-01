"""Tests methods in log_handler module and logging functions in init module."""

import importlib
import unittest
from logging import LogRecord
from unittest.mock import MagicMock, mock_open, patch

import aind_data_transfer_service_server
from aind_data_transfer_service_server import CustomJsonFormatter
from aind_data_transfer_service_server.log_handler import (
    EventType,
    log_submit_job_request,
    log_submit_job_request_v3,
)


class TestLogHandler(unittest.TestCase):
    """Tests methods in log_handler module."""

    @patch("logging.info")
    def test_log_submit_job_request(self, mock_log: MagicMock) -> None:
        """Tests log_submit_job_request."""
        content = {"upload_jobs": [{"acq_datetime": "2026-10-10T00:01:02", "subject_id": "123456"}]}
        log_submit_job_request(content=content, event_type=EventType.STAGE_START)
        mock_log.assert_called_once_with(
            "Handling request",
            extra={
                "event_type": EventType.STAGE_START,
                "subject_id": "123456",
                "acquisition_name": "123456_2026-10-10_00-01-02",
            },
        )

    @patch("logging.info")
    def test_log_submit_job_request_v3(self, mock_log: MagicMock) -> None:
        """Tests log_submit_job_request_v3 logs each job and skips bad input."""
        content = {"upload_jobs": [{"data_root": "/a/b", "job_type": "ephys"}, "not a job"]}
        log_submit_job_request_v3(content=content, event_type=EventType.STAGE_START)
        log_submit_job_request_v3(content=["not a request"], event_type=EventType.STAGE_START)
        mock_log.assert_called_once_with(
            "Handling v3 request",
            extra={
                "data_root": "/a/b",
                "job_type": "ephys",
                "event_type": EventType.STAGE_START,
            },
        )


class TestCustomJsonFormatter(unittest.TestCase):
    """Tests methods CustomJsonFormatter from init module."""

    def test_format_time(self) -> None:
        """Tests formatTime."""
        record = LogRecord(
            name="foo",
            level=20,
            pathname="foo.bar",
            lineno=10,
            msg=None,
            args=None,
            exc_info=None,
        )
        # Set directly: LogRecord reads time.time before 3.13 and time.time_ns after
        record.created = 1768856252.7829409
        datetime_str = CustomJsonFormatter().formatTime(record=record)
        expected_datetime_str = "2026-01-19T20:57:32.782941Z"
        self.assertEqual(expected_datetime_str, datetime_str)

    @patch("logging.config.dictConfig")
    @patch("builtins.open", new_callable=mock_open)
    @patch("os.path.isfile")
    @patch("logging.info")
    def test_logging_config(
        self,
        mock_log_info: MagicMock,
        mock_isfile: MagicMock,
        mock_file: MagicMock,
        mock_logging_config: MagicMock,
    ) -> None:
        """Tests that logging is configured on package init."""
        example_yaml = """
        key: value
        list_items:
          - item1
          - item2
        """
        mock_isfile.return_value = True
        mock_file.return_value.__enter__.return_value.read.return_value = example_yaml
        importlib.reload(aind_data_transfer_service_server)
        mock_logging_config.assert_called_once_with({
            "key": "value",
            "list_items": ["item1", "item2"],
        })
        mock_log_info.assert_called_once()


if __name__ == "__main__":
    unittest.main()
