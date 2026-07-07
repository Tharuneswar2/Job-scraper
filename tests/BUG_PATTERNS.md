# Common Bug Patterns in Job Scrapers

## 1) HTML Structure Drift
- Selector suddenly returns empty list
- Title/company/location extraction fails silently
- Result: partial records with `Not found` values

## 2) Anti-Bot/CAPTCHA Interruption
- Response page is a challenge page, not jobs
- Scraper reads wrong content and returns garbage

## 3) Pagination Loops
- Pages keep loading but no new jobs
- Infinite loops can block scheduled pipelines

## 4) Duplicate Job Explosion
- Same job appears across pages/sources with tracking query params
- Counts look high but unique jobs are low

## 5) Schema Drift Across Sources
- Example: `posted` vs `posted_date`
- Example: `skills` as `list` in one source and `str` in another
- Downstream analytics break unexpectedly

## 6) Silent Exception Swallowing
- `except Exception: continue` hides parsing failures
- No signal that extraction quality degraded

## 7) Stale Job Data
- Old jobs still returned due weak freshness checks
- Hurts trust in recommendation quality

## 8) Weak Link Validation
- Empty links, JavaScript pseudo-links, redirect noise
- Breaks dedup and downstream apply flow
