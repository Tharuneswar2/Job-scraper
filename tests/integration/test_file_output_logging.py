import logging

import main as app_main


def test_save_jobs_to_file_logs_and_writes(tmp_path, monkeypatch, caplog):
    caplog.set_level(logging.INFO, logger="job_scraper")
    monkeypatch.chdir(tmp_path)
    jobs = [{"link": "https://example.com/1"}]

    app_main.save_jobs_to_file("Data Engineer", jobs)

    output = tmp_path / "data" / "Data_Engineer.json"
    assert output.exists()
    assert "Saved 1 jobs to data/Data_Engineer.json" in caplog.text
