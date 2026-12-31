"""quiescent_dashboard/app.py: where the figures come from, and what happens without them."""

import io
import json
from pathlib import Path

import boto3
import pytest
from botocore.response import StreamingBody
from botocore.stub import Stubber
from fastapi.testclient import TestClient

from quiescent_dashboard.app import app, main

SAMPLE = Path(__file__).parents[1] / "sample/metrics.json"


@pytest.fixture
def client():
    return TestClient(app, base_url="http://127.0.0.1")


@pytest.fixture
def s3(monkeypatch):
    client = boto3.client(
        "s3",
        region_name="us-east-2",
        aws_access_key_id="test",
        aws_secret_access_key="test",
    )
    monkeypatch.setattr(boto3, "client", lambda service: client)
    monkeypatch.setenv("QUIESCENT_METRICS", "s3://bucket/metrics/metrics.json")
    with Stubber(client) as stub:
        yield stub


def test_page_opens(client):
    page = client.get("/")
    assert page.status_code == 200
    assert "Product usage" in page.text


def test_figures_come_from_a_local_file(client, monkeypatch, tmp_path):
    file = tmp_path / "metrics.json"
    monkeypatch.setenv("QUIESCENT_METRICS", str(file))
    # Read again on every request, so a page reload shows the newest figures.
    for day in ("2026-12-29", "2026-12-30"):
        file.write_text(json.dumps({"data_as_of": day}))
        assert client.get("/api/metrics").json() == {"data_as_of": day}


def test_figures_come_from_s3(client, s3):
    body = b'{"data_as_of": "2026-12-30"}'
    s3.add_response(
        "get_object",
        {"Body": StreamingBody(io.BytesIO(body), len(body))},
        {"Bucket": "bucket", "Key": "metrics/metrics.json"},
    )
    assert client.get("/api/metrics").json() == {"data_as_of": "2026-12-30"}


def test_refused_key_explains_itself(client, s3):
    s3.add_client_error("get_object", "AccessDenied", "Access Denied")
    answer = client.get("/api/metrics")
    assert answer.status_code == 502
    assert "Access Denied" in answer.json()["detail"]


def test_missing_file_explains_itself(client, monkeypatch, tmp_path):
    monkeypatch.setenv("QUIESCENT_METRICS", str(tmp_path / "nothing.json"))
    answer = client.get("/api/metrics")
    assert answer.status_code == 502
    assert "nothing.json" in answer.json()["detail"]


def test_other_sites_cannot_reach_the_figures(monkeypatch):
    # A page on evil.example can point its own name at 127.0.0.1.
    monkeypatch.setenv("QUIESCENT_METRICS", str(SAMPLE))
    stranger = TestClient(app, base_url="http://evil.example")
    assert stranger.get("/api/metrics").status_code == 400


def test_start_without_a_source_says_what_to_do(monkeypatch, capsys):
    monkeypatch.delenv("QUIESCENT_METRICS", raising=False)
    with pytest.raises(SystemExit) as stop:
        main(["--no-browser"])
    assert ".env" in str(stop.value) and "make demo" in str(stop.value)


def test_every_sample_says_it_is_one():
    for file in SAMPLE.parent.glob("*.json"):
        assert json.loads(file.read_text())["is_sample"] is True, file.name
