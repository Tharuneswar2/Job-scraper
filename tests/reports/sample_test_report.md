# Sample QA Report

Date: 2026-05-07  
Build: local-dev  
Suite: Job Scraper QA

## Summary
- Total tests: 20
- Passed: 18
- Failed: 0
- Xfailed (known defects): 2
- Duration: 3.1s

## Known Defects (Expected Failures)
1. `test_all_scrapers_should_emit_posted_field`
   - Reason: `Foundit` currently emits `posted_date` instead of `posted`.
2. `test_skills_should_be_list_for_cross_source_compatibility`
   - Reason: `Naukri` currently emits `skills` as `str` while others emit `list`.

## QA Verdict
Pipeline is stable for aggregation and retry logic under mocked conditions.  
Schema contract drift still needs developer fixes before strict release gating.
