"""Shared pytest fixtures for the Job Scraper QA suite."""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest


# Ensure project root is importable during test collection.
PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))


@pytest.fixture
def sample_skills():
    return ["python", "react", "sql", "aws"]


@pytest.fixture
def sample_job():
    return {
        "Shortlist_job_title": "Backend Developer",
        "title": "Python Developer",
        "company": "Acme Labs",
        "location": "Bengaluru",
        "experience": "3 years",
        "skills": ["python", "sql"],
        "posted": "2 days ago",
        "TimeOfScrape": "2026-05-07 10:00:00",
        "link": "https://example.com/job/123",
        "source": "Indeed",
    }


@pytest.fixture
def mixed_jobs_with_duplicates(sample_job):
    first = dict(sample_job)
    duplicate = dict(sample_job)
    duplicate["source"] = "LinkedIn"
    duplicate["link"] = "https://example.com/job/123?tracking=abc"

    second = dict(sample_job)
    second["title"] = "Senior Python Developer"
    second["link"] = "https://example.com/job/999"
    second["source"] = "Naukri"

    missing_link = dict(sample_job)
    missing_link["title"] = "Broken Listing"
    missing_link["link"] = ""
    missing_link["source"] = "Foundit"

    return [first, duplicate, second, missing_link]


@pytest.fixture
def sample_jobs_json(tmp_path, mixed_jobs_with_duplicates):
    fixture_file = tmp_path / "sample_jobs.json"
    fixture_file.write_text(json.dumps(mixed_jobs_with_duplicates, indent=2), encoding="utf-8")
    return fixture_file
