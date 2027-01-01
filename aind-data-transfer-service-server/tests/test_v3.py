"""Tests the v3 request models."""

import json
from typing import Any

import pytest
from pydantic import ValidationError

from aind_data_transfer_service_server.models.v3 import SubmitJobRequestV3

CONTEXT = {
    "job_types": ["vr_foraging", "default"],
    "step_presets": {"processing": ["behavior_video_compression"]},
    "current_jobs": [],
}


def make_request(**job_updates: Any) -> dict:  # noqa: ANN401 - any job field value
    """
    Create a valid v3 request, with fields of the job replaced.

    Parameters
    ----------
    **job_updates : Any

    Returns
    -------
    dict
    """
    job = {
        "job_type": "vr_foraging",
        "data_root": "/allen/aind/scratch/876201_2026-10-24T000534Z",
        "tasks": {
            "gather_metadata": {"job_settings": {"foo": "bar"}},
            "processing": {
                "modalities": ["behavior", "behavior-videos"],
                "behavior-videos": {"step_preset": "behavior_video_compression"},
            },
            "trigger_pipelines": {"modalities": ["behavior"]},
        },
    }
    job.update(job_updates)
    return {"user_email": "user@example.org", "upload_jobs": [job]}


def errors(request: dict, context: dict = CONTEXT) -> list:
    """
    Validate a request and return the error messages.

    Parameters
    ----------
    request : dict
    context : dict

    Returns
    -------
    list
    """
    with pytest.raises(ValidationError) as e:
        SubmitJobRequestV3.model_validate(request, context=context)
    return [err["msg"] for err in e.value.errors()]


def test_valid_request() -> None:
    """Tests a valid request gets the dag_id and email settings in each job."""
    model = SubmitJobRequestV3.model_validate(make_request(), context=CONTEXT)
    conf = json.loads(model.model_dump_json(exclude_none=True))
    job = conf["upload_jobs"][0]
    assert "transform_and_upload_v3" == conf["dag_id"]
    assert "user@example.org" == job["user_email"]
    assert ["fail"] == job["email_notification_types"]
    assert "default" == job["s3_bucket"]
    # Unset step fields, like skip_task, aren't sent so the presets apply
    assert {"job_settings": {"foo": "bar"}} == job["tasks"]["gather_metadata"]
    assert {
        "modalities": ["behavior", "behavior-videos"],
        "behavior-videos": {"step_preset": "behavior_video_compression"},
    } == job["tasks"]["processing"]


def test_job_email_settings_kept() -> None:
    """Tests email settings set in a job aren't replaced."""
    request = make_request(user_email="job@example.org", email_notification_types=["all"])
    request.pop("user_email")
    model = SubmitJobRequestV3.model_validate(request, context=CONTEXT)
    assert "job@example.org" == model.upload_jobs[0].user_email
    assert {"all"} == model.upload_jobs[0].email_notification_types


def test_missing_user_email() -> None:
    """Tests a job needs a user_email from the job or the request."""
    request = make_request()
    request.pop("user_email")
    assert any("No user_email set" in m for m in errors(request))


def test_job_type_checked_against_context() -> None:
    """Tests job_type must be custom or a job type in the context."""
    assert any("must be custom or one of" in m for m in errors(make_request(job_type="nope")))
    SubmitJobRequestV3.model_validate(make_request(job_type="custom"), context=CONTEXT)
    SubmitJobRequestV3.model_validate(make_request(job_type="nope"))


def test_step_preset_checked_against_context() -> None:
    """Tests step presets must exist for their step, in single and fan-out steps."""
    request = make_request()
    request["upload_jobs"][0]["tasks"]["upload"] = {"step_preset": "behavior_video_compression"}
    assert any("not a step preset for upload" in m for m in errors(request))
    request = make_request()
    tasks = request["upload_jobs"][0]["tasks"]
    tasks["processing"]["behavior-videos"]["step_preset"] = "nope"
    assert any("not a step preset for processing" in m for m in errors(request))


@pytest.mark.parametrize(
    "tasks_update, message",
    [
        ({"procesing": {}}, "Extra inputs are not permitted"),
        ({"upload": {"imag": "x"}}, "Extra inputs are not permitted"),
        ({"processing": {"modalities": []}}, "at least 1 item"),
        ({"processing": {"modalities": ["nope"]}}, "not a valid modality abbreviation"),
        ({"processing": {"modalities": ["fib", "fib"]}}, "can't have duplicates"),
        ({"processing": {"modalities": ["fib"], "ecephys": {}}}, "isn't in modalities"),
        ({"trigger_pipelines": None}, "Input should be a valid dictionary"),
    ],
)
def test_invalid_tasks(tasks_update: dict, message: str) -> None:
    """Tests invalid step settings are rejected."""
    request = make_request()
    request["upload_jobs"][0]["tasks"].update(tasks_update)
    assert any(message in m for m in errors(request))


def test_unknown_job_field() -> None:
    """Tests unknown job fields are rejected."""
    assert any("Extra inputs" in m for m in errors(make_request(s3_prefix="x")))


def test_duplicate_data_root_in_request() -> None:
    """Tests a data_root can only be in one job of a request."""
    request = make_request()
    job = dict(request["upload_jobs"][0])
    job["data_root"] = job["data_root"] + "/"
    request["upload_jobs"].append(job)
    assert any("Duplicate jobs found" in m for m in errors(request))


def test_duplicate_data_root_in_current_jobs() -> None:
    """Tests a data_root can't be submitted while it's queued or running."""
    data_root = make_request()["upload_jobs"][0]["data_root"]
    for current_job in [
        {"data_root": data_root + "/"},
        {"dag_id": "transform_and_upload_v3", "upload_jobs": [{"data_root": data_root}]},
    ]:
        context = {**CONTEXT, "current_jobs": [{"s3_prefix": "v2_job"}, current_job]}
        assert any("already running/queued" in m for m in errors(make_request(), context))
