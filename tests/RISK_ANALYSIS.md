# Scraper Risk Analysis

## High-Risk Areas

## 1) HTML Structure Changes
- **Likelihood:** High
- **Impact:** High
- **Risk:** CSS/XPath selectors break and fields become empty.
- **Mitigation:** Add selector contract tests + source health alerts.

## 2) Anti-Bot/CAPTCHA
- **Likelihood:** High
- **Impact:** High
- **Risk:** Scraper processes challenge pages as if they were jobs.
- **Mitigation:** Detect anti-bot markers and fail fast with tagged error logs.

## 3) Rate Limiting / Throttling
- **Likelihood:** Medium-High
- **Impact:** High
- **Risk:** Increased timeouts, retries, and missing jobs.
- **Mitigation:** Backoff with jitter, session pacing, and source cooldown.

## 4) Missing Fields / Partial Cards
- **Likelihood:** High
- **Impact:** Medium
- **Risk:** Invalid data damages analytics and ranking quality.
- **Mitigation:** Schema validation + reject/flag invalid records.

## 5) Pagination Failures
- **Likelihood:** Medium
- **Impact:** High
- **Risk:** Infinite loops, premature stop, or repeated first-page data.
- **Mitigation:** Add max-page guard and no-new-record exit criteria.

## 6) JavaScript Rendering Differences
- **Likelihood:** Medium
- **Impact:** Medium-High
- **Risk:** Headless mode misses delayed content.
- **Mitigation:** Explicit waits for stable selectors, fallback parsing.

## 7) Invalid URLs
- **Likelihood:** Medium
- **Impact:** Medium
- **Risk:** Downstream "apply now" flow fails.
- **Mitigation:** URL validation and canonicalization.

## 8) Duplicate Postings
- **Likelihood:** High
- **Impact:** Medium-High
- **Risk:** Inflated job counts and poor candidate experience.
- **Mitigation:** Canonical-link dedup across all sources.

## 9) Stale Jobs
- **Likelihood:** Medium
- **Impact:** Medium
- **Risk:** Candidate dissatisfaction due irrelevant outdated jobs.
- **Mitigation:** enforce freshness filters + posted-date normalization.

## 10) Slow Response / Timeout
- **Likelihood:** High
- **Impact:** High
- **Risk:** Source-level failure cascades to empty output.
- **Mitigation:** Retry policy, timeout handling, and per-source circuit breakers.

## Risk Priority Summary

Immediate focus:
1. Schema normalization
2. Better exception visibility
3. Pagination safety guards
4. Anti-bot detection checks
