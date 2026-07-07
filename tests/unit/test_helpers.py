from services.internship.intershala import (
    clean_job_title as internshala_clean_title,
    get_internship_count,
    remove_popup,
)
from services.jobs.foundit import clean_job_title as foundit_clean_title
from services.jobs.indeed import clean_job_title as indeed_clean_title
from services.jobs.linkedIn import clean_job_title as linkedin_clean_title, get_time_filter
from services.jobs.naukri import clean_job_title as naukri_clean_title
from services.jobs.shine import clean_job_title as shine_clean_title
from tests.utils.fakes import FailingWait, FakeWait, ScriptTrackingDriver


def test_get_time_filter_converts_hours_to_linkedin_token():
    assert get_time_filter(24) == "r86400"
    assert get_time_filter(1) == "r3600"


def test_clean_title_outputs_expected_patterns():
    raw_title = " Full Stack/Developer !!! "
    assert internshala_clean_title(raw_title) == "full-stack-developer"
    assert foundit_clean_title(raw_title) == "full-stack-developer"
    assert shine_clean_title(raw_title) == "full-stack-developer"
    assert naukri_clean_title(raw_title) == "full-stack-developer"
    assert indeed_clean_title(raw_title) == "full+stack+developer"
    assert linkedin_clean_title(raw_title) == "full stack developer"


def test_get_internship_count_parses_heading_number():
    wait = FakeWait("114 Full Stack Development Internships")
    assert get_internship_count(driver=None, wait=wait) == 114


def test_get_internship_count_returns_zero_on_failure():
    wait = FailingWait()
    assert get_internship_count(driver=None, wait=wait) == 0


def test_remove_popup_executes_expected_script():
    driver = ScriptTrackingDriver()
    remove_popup(driver)
    assert driver.scripts, "Popup removal JS should be executed"
    assert "register_nudge" in driver.scripts[0]
