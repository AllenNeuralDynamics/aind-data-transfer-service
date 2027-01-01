"""Module to handle logging submit job requests."""

import logging
from datetime import datetime
from enum import Enum
from typing import Any

from aind_data_schema_models.data_name_patterns import build_data_name


class EventType(str, Enum):
    """Enum for event types in structured logging."""

    STAGE_START = "stage_start"
    STAGE_COMPLETE = "stage_complete"
    STAGE_FAILURE = "stage_failure"


def compute_label(upload_job: dict) -> str:
    """
    Compute acquisition_name from raw user input.

    This is a hack that can be cleaned up in the next major release.

    Parameters
    ----------
    upload_job : dict

    Returns
    -------
    str
    """
    subject_id = upload_job.get("subject_id")
    acq_datetime = datetime.fromisoformat(upload_job.get("acq_datetime"))
    platform = upload_job.get("platform")
    if platform is not None:
        label = f"{platform['abbreviation']}_{subject_id}"
    else:
        label = subject_id
    return build_data_name(
        label=label,
        creation_datetime=acq_datetime,
    )


def log_submit_job_request(
    content: Any,  # noqa: ANN401 - raw request json
    event_type: EventType | None = None,
) -> None:
    """
    Log any lines in the content with a subject_id and acquisition_name.

    Parameters
    ----------
    content : Any
      Pulled from request json, which may or may not return expected dict
    event_type: EventType |  None
      Type of event to log. Default is None.
    """
    upload_jobs = content.get("upload_jobs")
    if (
        upload_jobs is not None
        and isinstance(upload_jobs, list)
        and all(isinstance(row, dict) for row in upload_jobs)
    ):
        for row in upload_jobs:
            subject_id = row.get("subject_id")
            acquisition_name = compute_label(row)
            extra_info = {
                "subject_id": subject_id,
                "acquisition_name": acquisition_name,
            }
            if event_type is not None:
                extra_info["event_type"] = event_type
            logging.info("Handling request", extra=extra_info)


def log_submit_job_request_v3(
    content: Any,  # noqa: ANN401 - raw request json
    event_type: EventType,
) -> None:
    """
    Log the data_root and job_type of each job in a v3 request.

    Parameters
    ----------
    content : Any
      Pulled from request json, which may or may not return expected dict
    event_type: EventType
    """
    upload_jobs = content.get("upload_jobs") if isinstance(content, dict) else None
    if isinstance(upload_jobs, list):
        for job in upload_jobs:
            if isinstance(job, dict):
                extra_info = {
                    "data_root": job.get("data_root"),
                    "job_type": job.get("job_type"),
                    "event_type": event_type,
                }
                logging.info("Handling v3 request", extra=extra_info)
