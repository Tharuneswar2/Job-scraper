import pytest

from services.jobs.foundit import extract_experience as foundit_extract_experience
from services.jobs.indeed import extract_experience as indeed_extract_experience
from services.jobs.shine import extract_experience as shine_extract_experience


@pytest.mark.parametrize(
    "text,expected",
    [
        ("This role is for fresher candidates only", "0 years"),
        ("Need 3-5 years of experience", "3 years"),
        ("Candidate must have 4+ years in backend development", "4 years"),
        ("No explicit experience given", "Not found"),
    ],
)
def test_indeed_extract_experience(text, expected):
    assert indeed_extract_experience(text) == expected


@pytest.mark.parametrize(
    "text,expected",
    [
        ("Entry level job", "0 years"),
        ("Required: 2-4 years", "2 years"),
        ("Must have 7+ years in Java", "7 years"),
        ("Numbers like 2026 should not become experience", "Not found"),
    ],
)
def test_foundit_extract_experience(text, expected):
    assert foundit_extract_experience(text) == expected


@pytest.mark.parametrize(
    "text,expected",
    [
        ("No experience required", "0 years"),
        ("Need 4 to 6 years", "4 years"),
        ("At least 3+ years", "3 years"),
        ("<html><broken> </broken></html>", "Not found"),
    ],
)
def test_shine_extract_experience(text, expected):
    assert shine_extract_experience(text) == expected
