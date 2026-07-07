from tests.utils.validators import (
    dedup_count,
    looks_like_non_job_posting,
    normalize_link,
    validate_job_schema,
)


def test_validate_job_schema_success(sample_job):
    assert validate_job_schema(sample_job) == []


def test_validate_job_schema_detects_missing_and_invalid_fields(sample_job):
    broken = dict(sample_job)
    broken.pop("source")
    broken["title"] = ""
    broken["link"] = "javascript:void(0);"
    issues = validate_job_schema(broken)

    assert "empty_title" in issues
    assert "invalid_link" in issues
    assert any(issue.startswith("missing_keys=") for issue in issues)


def test_normalize_link_removes_tracking_query():
    original = "https://example.com/jobs/123?utm_source=bot#section"
    assert normalize_link(original) == "https://example.com/jobs/123"


def test_dedup_count_normalizes_query_string(sample_job):
    one = dict(sample_job)
    one["link"] = "https://example.com/job/123?utm=a"
    two = dict(sample_job)
    two["link"] = "https://example.com/job/123?utm=b"
    three = dict(sample_job)
    three["link"] = "https://example.com/job/999"
    assert dedup_count([one, two, three]) == 2


def test_non_job_posting_detection():
    assert looks_like_non_job_posting("Register for Free")
    assert not looks_like_non_job_posting("Senior Python Engineer")
