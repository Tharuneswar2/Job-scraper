# Test Strategy

## Goal
Validate reliability, correctness, and resilience of a multi-source Selenium scraper before production usage.

## Scope
- Core orchestration (`main.py`)
- Retry/error handling (`safe_run`)
- Source helper logic (title cleaning, experience extraction)
- Data quality checks (schema, duplicates, URLs)
- Logging behavior

## Test Layers

1. **Unit Tests**
   - Helper functions
   - Experience parsers
   - Logger setup
   - Data validators

2. **Integration Tests**
   - `main()` aggregation + dedup flow
   - Retry behavior and failure fallback
   - File output and logging checks

3. **Regression Tests**
   - Known defects tracked as `xfail`
   - Prevent accidental reintroduction after fixes

4. **Stress Tests**
   - Dedup performance with high-volume duplicate payloads

## Out-of-Scope (Current Phase)
- True E2E scraping against live websites in CI
- Browser compatibility matrix
- Distributed load testing across machines

## Exit Criteria

- All non-xfail tests must pass
- No unexpected test skips
- Stress test stays below threshold
- Known defects remain documented and visible

## Coverage Map

- Functional: integration + schema checks
- Negative: invalid links, empty payloads, failure paths
- Error handling: retry/timeout handling
- Logging validation: `caplog` assertions
- Data validation: validators + contract tests
- Duplicate testing: normalization + main dedup
- Invalid HTML: extractor/parser fallback checks
- Empty response testing: `safe_run` no-data case
- Retry mechanism: flaky scraper simulation
- Performance: stress dedup throughput
