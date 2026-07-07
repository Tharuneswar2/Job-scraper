import time

import pytest

import main as app_main


@pytest.mark.stress
def test_main_dedup_handles_large_duplicate_volume(monkeypatch):
    monkeypatch.setattr(app_main, "save_jobs_to_file", lambda *_args, **_kwargs: None)

    big_data = []
    for i in range(20000):
        unique_id = i % 1000  # 95%+ duplicates across sources
        big_data.append(
            {
                "Shortlist_job_title": "Data Engineer",
                "title": f"Data Engineer {unique_id}",
                "company": "ScaleCo",
                "location": "Remote",
                "skills": ["python", "sql"],
                "posted": "Today",
                "link": f"https://jobs.example.com/{unique_id}",
                "source": "Synthetic",
            }
        )

    monkeypatch.setattr(app_main, "safe_run", lambda *_args, **_kwargs: list(big_data))

    start = time.perf_counter()
    records = app_main.main(job="Data Engineer", skills=["python", "sql"])
    duration = time.perf_counter() - start

    assert len(records) == 1000
    assert duration < 5.0, f"Dedup flow is too slow under load: {duration:.2f}s"

