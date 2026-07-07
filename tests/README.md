# Job Scraper QA Test Architecture

This folder is the complete QA phase for the scraper project. It includes:

1. Executable pytest suites (`unit`, `integration`, `regression`, `stress`)
2. Reusable fixtures, mocks, validators, and fake test objects
3. Intern-friendly QA documentation
4. Sample report artifacts

## Folder Layout

```text
tests/
├── README.md
├── QA_guiDE.md
├── BUG_PATTERNS.md
├── TEST_STRATEGY.md
├── TEST_CASES.md
├── IMPROVEMENTS.md
├── RISK_ANALYSIS.md
├── conftest.py
├── unit/
├── integration/
├── regression/
├── stress/
├── mocks/
├── fixtures/
├── reports/
└── utils/
```

## Quick Start

1. Install dependencies:
   `pip install -r requirements.txt pytest`
2. Run all tests:
   `pytest`
3. Run only stress tests:
   `pytest -m stress`
4. Run only one module:
   `pytest tests/integration/test_main_pipeline.py -v`

## What This QA Layer Protects

- Scraper crashes from timeout/network instability
- Silent empty responses
- Schema inconsistency across sources
- Duplicate listing inflation
- Invalid URL and malformed record leakage
- Logging blind spots that hide production failures
