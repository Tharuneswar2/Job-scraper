# QA Guide for Interns

## 1) How Pytest Works in This Project

- Pytest auto-discovers files named `test_*.py`
- Each `test_` function is one behavior check
- `assert` statements define expected behavior
- `conftest.py` shares fixtures across all test files

## 2) How to Run Tests

Run all:
```bash
pytest
```

Run unit tests only:
```bash
pytest tests/unit -v
```

Run integration tests only:
```bash
pytest tests/integration -v
```

Run with stop-on-first-failure:
```bash
pytest -x
```

## 3) Fixture Basics

Fixtures are reusable test data/setup helpers.

Examples in `conftest.py`:
- `sample_job`: one valid normalized job record
- `mixed_jobs_with_duplicates`: duplicate and bad data mix
- `sample_skills`: reusable skills list

Use in tests by adding fixture name as function argument.

## 4) Mocking Basics

Why mocking is critical for scrapers:
- Real websites are unstable and rate-limited
- Live Selenium scraping in CI is flaky and slow
- We need deterministic tests for reliable quality gates

How we mock here:
- Monkeypatch `main.safe_run` to return controlled datasets
- Monkeypatch `time.sleep` to avoid waiting
- Use fake wait/driver objects in `tests/utils/fakes.py`

## 5) Debugging Failures

When a test fails:

1. Read assertion message carefully
2. Re-run failing test in verbose mode:
   `pytest <path>::<test_name> -v`
3. Add `-s` to view prints:
   `pytest <path>::<test_name> -s`
4. Compare expected schema vs actual payload
5. Check logs in `logs/scraper.log` and caplog output

## 6) Identifying Scraper Instability

Typical warning signs:
- Sudden drop in job count
- Spike in `Not found` values
- Many identical links across sources
- Title/company becoming blank
- Timeout retries increasing over time

## 7) Reproducing Bugs

For reproducible bug reports:

1. Capture exact role, skills, and timestamp
2. Save the failing response payload or HTML snapshot
3. Include log lines around failure
4. Mention whether issue is source-specific (Indeed/Naukri/etc.)
5. Attach failing test name if available

## 8) Writing Strong Bug Reports

Use this format:

- **Title**: short and specific
- **Environment**: branch, date, local/CI
- **Steps**: exact reproduce flow
- **Expected**: correct behavior
- **Actual**: observed behavior
- **Impact**: user/business risk
- **Evidence**: logs + payload snippet + screenshot (if UI)

## 9) Coverage Improvement Checklist

- Add source-specific parser tests per site layout changes
- Add contract tests for strict unified schema
- Add CI job with periodic smoke run
- Add synthetic anti-bot/CAPTCHA response fixtures
- Add threshold alerts for data-quality metrics
