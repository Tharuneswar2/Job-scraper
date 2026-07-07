"""Validation helpers for scraped job payload quality checks."""

from __future__ import annotations

from typing import Dict, Iterable, List
from urllib.parse import urlparse


REQUIRED_COMMON_KEYS = {
    "Shortlist_job_title",
    "title",
    "company",
    "location",
    "skills",
    "link",
    "source",
}

OPTIONAL_DATE_KEYS = {"posted", "posted_date"}


def normalize_link(link: str) -> str:
    """Normalize URL for dedup checks by removing query params/fragments."""
    if not link:
        return ""
    parsed = urlparse(link)
    return f"{parsed.scheme}://{parsed.netloc}{parsed.path}"


def is_valid_http_url(url: str) -> bool:
    if not url:
        return False
    parsed = urlparse(url)
    return parsed.scheme in {"http", "https"} and bool(parsed.netloc)


def validate_job_schema(job: Dict[str, object]) -> List[str]:
    """Return a list of schema problems; empty list means valid enough."""
    issues: List[str] = []

    missing = [key for key in REQUIRED_COMMON_KEYS if key not in job]
    if missing:
        issues.append(f"missing_keys={sorted(missing)}")

    title = str(job.get("title", "")).strip()
    if not title:
        issues.append("empty_title")

    source = str(job.get("source", "")).strip()
    if not source:
        issues.append("empty_source")

    link = str(job.get("link", "")).strip()
    if not is_valid_http_url(link):
        issues.append("invalid_link")

    skills = job.get("skills")
    if not isinstance(skills, (list, str)):
        issues.append("invalid_skills_type")

    if not any(k in job for k in OPTIONAL_DATE_KEYS):
        issues.append("missing_posted_field")

    return issues


def dedup_count(jobs: Iterable[Dict[str, object]]) -> int:
    seen = set()
    for job in jobs:
        link = normalize_link(str(job.get("link", "")))
        if link:
            seen.add(link)
    return len(seen)


def looks_like_non_job_posting(title: str) -> bool:
    lowered = title.lower()
    blocked_terms = ("register for free", "sign up", "create account", "alert")
    return any(term in lowered for term in blocked_terms)

