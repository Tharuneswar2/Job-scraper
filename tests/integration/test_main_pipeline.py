import main as app_main
from tests.utils.validators import validate_job_schema


def test_main_aggregates_deduplicates_and_saves(monkeypatch):
    captured = {"saved": None}

    def fake_save_jobs_to_file(job_role, jobs):
        captured["saved"] = (job_role, jobs)

    def fake_safe_run(name, func, *args, **kwargs):
        dataset = {
            "Internshala": [
                {
                    "Shortlist_job_title": "Backend Developer",
                    "title": "Intern Python Developer",
                    "company": "A",
                    "location": "Remote",
                    "skills": ["python"],
                    "posted": "Today",
                    "link": "https://jobs.example.com/1",
                    "source": "Internshala",
                }
            ],
            "Naukri": [
                {
                    "Shortlist_job_title": "Backend Developer",
                    "title": "Python Engineer",
                    "company": "B",
                    "location": "Pune",
                    "skills": ["python", "sql"],
                    "posted": "2 days ago",
                    "link": "https://jobs.example.com/2",
                    "source": "Naukri",
                }
            ],
            "Foundit": [
                {
                    "Shortlist_job_title": "Backend Developer",
                    "title": "Python Engineer",
                    "company": "B",
                    "location": "Pune",
                    "skills": ["python", "sql"],
                    "posted": "2 days ago",
                    "link": "https://jobs.example.com/2",  # duplicate link
                    "source": "Foundit",
                }
            ],
            "Indeed": [],
            "LinkedIn": [],
            "Shine": [],
        }
        return dataset.get(name, [])

    monkeypatch.setattr(app_main, "save_jobs_to_file", fake_save_jobs_to_file)
    monkeypatch.setattr(app_main, "safe_run", fake_safe_run)

    result = app_main.main(job="Backend Developer", skills=["python", "sql"])

    assert len(result) == 2, "Duplicate links should collapse into one final job"
    assert captured["saved"] is not None
    saved_role, saved_jobs = captured["saved"]
    assert saved_role == "Backend Developer"
    assert saved_jobs == result


def test_main_returns_schema_compatible_records(monkeypatch, sample_job):
    monkeypatch.setattr(app_main, "save_jobs_to_file", lambda *_args, **_kwargs: None)

    def fake_safe_run(_name, _func, *args, **kwargs):
        return [sample_job]

    monkeypatch.setattr(app_main, "safe_run", fake_safe_run)
    records = app_main.main(job="Backend Developer", skills=["python"])

    assert records, "Main pipeline should return data when all sources succeed"
    assert all(validate_job_schema(item) == [] for item in records)

