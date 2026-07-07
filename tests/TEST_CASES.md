# Test Cases with QA Rationale

## TEST: `test_main_aggregates_deduplicates_and_saves()`
**WHY THIS TEST EXISTS:** Aggregator receives overlapping records from multiple sites.  
**WHAT ISSUE IT PREVENTS:** Duplicate inflation and double-counting in output JSON.  
**BUSINESS IMPACT:** Inflated analytics and poor user trust due to repeated jobs.

## TEST: `test_main_returns_schema_compatible_records()`
**WHY THIS TEST EXISTS:** Multi-source data must remain compatible for downstream usage.  
**WHAT ISSUE IT PREVENTS:** Broken pipelines caused by missing keys/format drift.  
**BUSINESS IMPACT:** Failed ETL/reporting and inconsistent product behavior.

## TEST: `test_safe_run_success_first_attempt()`
**WHY THIS TEST EXISTS:** Baseline behavior should be stable with healthy source.  
**WHAT ISSUE IT PREVENTS:** Regressions that break success path logging/return values.  
**BUSINESS IMPACT:** Slower diagnosis and unexpected empty output.

## TEST: `test_safe_run_empty_response_returns_empty_list()`
**WHY THIS TEST EXISTS:** Some sites return empty pages due bot checks/network jitter.  
**WHAT ISSUE IT PREVENTS:** Null propagation and downstream crashes from unexpected `None`.  
**BUSINESS IMPACT:** Daily scrape appears successful but returns no usable jobs.

## TEST: `test_safe_run_retries_then_recovers()`
**WHY THIS TEST EXISTS:** Temporary failures are common in scraping systems.  
**WHAT ISSUE IT PREVENTS:** One transient outage causing full source failure.  
**BUSINESS IMPACT:** Data gaps reduce marketplace freshness and candidate engagement.

## TEST: `test_safe_run_timeout_failure_returns_empty()`
**WHY THIS TEST EXISTS:** Slow responses and browser timeouts happen in production.  
**WHAT ISSUE IT PREVENTS:** Unhandled timeout exceptions crashing entire run.  
**BUSINESS IMPACT:** Scheduled jobs fail, and no data is delivered.

## TEST: `test_save_jobs_to_file_logs_and_writes()`
**WHY THIS TEST EXISTS:** File persistence and audit logs are critical pipeline guarantees.  
**WHAT ISSUE IT PREVENTS:** Silent write failures with no operational trace.  
**BUSINESS IMPACT:** Teams think run succeeded but output artifact is missing.

## TEST: `test_validate_job_schema_detects_missing_and_invalid_fields()`
**WHY THIS TEST EXISTS:** Scrapers often emit partial data when selectors break.  
**WHAT ISSUE IT PREVENTS:** Invalid records entering analytics and recommendation engines.  
**BUSINESS IMPACT:** Bad ranking quality and failed integrations.

## TEST: `test_normalize_link_removes_tracking_query()`
**WHY THIS TEST EXISTS:** Same job can arrive with different tracking query parameters.  
**WHAT ISSUE IT PREVENTS:** Duplicate jobs surviving dedup logic.  
**BUSINESS IMPACT:** Noisy results and skewed source-performance metrics.

## TEST: `test_dedup_count_normalizes_query_string()`
**WHY THIS TEST EXISTS:** Dedup should operate on canonical links, not raw URLs.  
**WHAT ISSUE IT PREVENTS:** False uniqueness due URL noise.  
**BUSINESS IMPACT:** Storage bloat and poor candidate experience.

## TEST: `test_non_job_posting_detection()`
**WHY THIS TEST EXISTS:** Sites sometimes return registration cards mixed with jobs.  
**WHAT ISSUE IT PREVENTS:** Non-job content polluting final dataset.  
**BUSINESS IMPACT:** User frustration and lower platform credibility.

## TEST: `test_get_internship_count_returns_zero_on_failure()`
**WHY THIS TEST EXISTS:** Count heading can fail to load or change structure.  
**WHAT ISSUE IT PREVENTS:** Crashes while computing pagination limits.  
**BUSINESS IMPACT:** Internship source can halt unexpectedly.

## TEST: `test_remove_popup_executes_expected_script()`
**WHY THIS TEST EXISTS:** Popup overlays frequently block element interactions.  
**WHAT ISSUE IT PREVENTS:** Element click/interact failures caused by overlays.  
**BUSINESS IMPACT:** Lower scrape completion and missing jobs.

## TEST: `test_shine_extract_experience(...invalid html...)`
**WHY THIS TEST EXISTS:** Parser must tolerate malformed or non-standard page content.  
**WHAT ISSUE IT PREVENTS:** Experience parsing crashes on broken HTML text.  
**BUSINESS IMPACT:** Scrape instability and inconsistent data quality.

## TEST: `test_all_scrapers_should_emit_posted_field()` (xfail)
**WHY THIS TEST EXISTS:** All sources should expose one unified posting-date key.  
**WHAT ISSUE IT PREVENTS:** Contract mismatch (`posted` vs `posted_date`).  
**BUSINESS IMPACT:** Downstream transformations require source-specific hacks.

## TEST: `test_skills_should_be_list_for_cross_source_compatibility()` (xfail)
**WHY THIS TEST EXISTS:** Consumers expect consistent `skills` data type.  
**WHAT ISSUE IT PREVENTS:** Type errors and brittle parsing in consumers.  
**BUSINESS IMPACT:** Pipeline failures and increased maintenance cost.

## TEST: `test_main_dedup_handles_large_duplicate_volume()`
**WHY THIS TEST EXISTS:** High-volume scraping can generate many duplicates.  
**WHAT ISSUE IT PREVENTS:** Performance degradation or timeout in dedup step.  
**BUSINESS IMPACT:** SLA breaches for scheduled daily runs.
