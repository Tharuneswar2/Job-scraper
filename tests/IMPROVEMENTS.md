# Suggested Engineering Improvements (Post-QA Findings)

## 1) Add a Unified Data Contract Layer
Create one normalization function after each scraper returns records.

Why:
- Current keys and value types are inconsistent (`posted_date` vs `posted`, `skills` list vs string).

## 2) Add Hard Stop Conditions in Pagination Loops
Some scrapers can loop too long if new pages keep loading duplicate/noisy cards.

Why:
- Prevent runaway execution and scheduler overruns.

## 3) Replace Blanket `except Exception: continue`
Capture exception type, source, selector, and URL in logs.

Why:
- Silent failures hide data quality regressions.

## 4) Add Source-Specific Health Metrics
Track and alert on:
- total records
- valid records
- `% Not found` fields
- duplicate ratio
- retry count

Why:
- Faster incident detection for selector drift and anti-bot changes.

## 5) Introduce Retry with Exponential Backoff + Jitter
Current fixed-delay retry may create synchronized retries.

Why:
- Better survival under rate limits and temporary traffic spikes.

## 6) Add URL Canonicalization in Production Dedup
Drop query params/fragments before dedup.

Why:
- Same job often has multiple tracked URLs.

## 7) Improve Freshness and Non-Job Filtering
Filter out registration cards, alerts, and stale jobs.

Why:
- Keeps output high-quality and relevant.

## 8) Add CI Pipeline for QA
Recommended quality gate:
- run `pytest`
- publish junit report
- block merge on non-xfail failures

Why:
- Prevent regression leakage into release branches.
