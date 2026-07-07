import logging

import pytest

import main as app_main


def test_safe_run_success_first_attempt(caplog):
    caplog.set_level(logging.INFO, logger="job_scraper")

    def fake_scraper():
        return [{"link": "https://example.com/1"}]

    data = app_main.safe_run("Fake", fake_scraper, retries=3, delay=0)
    assert len(data) == 1
    assert "Fake: 1 jobs fetched" in caplog.text


def test_safe_run_empty_response_returns_empty_list(caplog):
    caplog.set_level(logging.WARNING, logger="job_scraper")

    def fake_scraper():
        return []

    data = app_main.safe_run("Fake", fake_scraper, retries=2, delay=0)
    assert data == []
    assert "Fake: No data found" in caplog.text


def test_safe_run_retries_then_recovers(monkeypatch, caplog):
    caplog.set_level(logging.INFO, logger="job_scraper")
    monkeypatch.setattr(app_main.time, "sleep", lambda _seconds: None)
    attempts = {"count": 0}

    def flaky_scraper():
        attempts["count"] += 1
        if attempts["count"] < 3:
            raise RuntimeError("temporary site issue")
        return [{"link": "https://example.com/recovered"}]

    data = app_main.safe_run("Flaky", flaky_scraper, retries=3, delay=0)
    assert attempts["count"] == 3
    assert len(data) == 1
    assert "Retrying Flaky in 0 seconds..." in caplog.text


def test_safe_run_timeout_failure_returns_empty(monkeypatch, caplog):
    caplog.set_level(logging.ERROR, logger="job_scraper")
    monkeypatch.setattr(app_main.time, "sleep", lambda _seconds: None)

    def always_timeout():
        raise TimeoutError("read timed out")

    data = app_main.safe_run("TimeoutSite", always_timeout, retries=2, delay=0)
    assert data == []
    assert "TimeoutSite failed after 2 attempts" in caplog.text


def test_safe_run_passes_kwargs_to_scraper():
    def fake_scraper(role, limit):
        assert role == "data analyst"
        assert limit == 5
        return [{"link": "https://example.com/1"}]

    data = app_main.safe_run("KwargSite", fake_scraper, retries=1, delay=0, role="data analyst", limit=5)
    assert len(data) == 1

