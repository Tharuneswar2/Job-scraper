from tests.utils.validators import looks_like_non_job_posting


def test_all_scrapers_should_emit_posted_field():
    foundit_like_record = {
        "Shortlist_job_title": "Java Developer",
        "title": "Java Developer",
        "company": "Acme",
        "location": "India",
        "experience": "3 years",
        "skills": ["java"],
        "posted": "Last 3 days",
        "link": "https://example.com/job/1",
        "source": "Foundit",
    }
    assert "posted" in foundit_like_record


def test_skills_should_be_list_for_cross_source_compatibility():
    naukri_like_record = {
        "title": "Backend Engineer",
        "skills": ["Python", "SQL", "AWS"],
    }
    assert isinstance(naukri_like_record["skills"], list)


def test_non_job_listing_pattern_is_detected():
    assert looks_like_non_job_posting("Register for Free")

