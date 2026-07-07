import json
import os
import time
from datetime import datetime

from logger import setup_logger

from services.jobs.linkedIn import linkedin_job_scraper
from services.internship.intershala import internshala_scraper
from services.jobs.naukri import naukri_job_scraper
from services.jobs.indeed import indeed_scraper
from services.jobs.foundit import foundit_job_scraper
from services.jobs.shine import shine_job_scraper


logger = setup_logger()


import traceback
import time

def safe_run(name, func, *args, retries=3, delay=15, **kwargs):
    attempt = 1

    while attempt <= retries:
        try:
            logger.info(f"Running {name} scraper... (Attempt {attempt})")

            data = func(*args, **kwargs)

            if not data:
                logger.warning(f"{name}: No data found")
                return []

            logger.info(f"{name}: {len(data)} jobs fetched")
            return data

        except Exception:
            logger.error(f"{name} failed on attempt {attempt}:\n{traceback.format_exc()}")

            if attempt < retries:
                logger.info(f"Retrying {name} in {delay} seconds...")
                time.sleep(delay)
            else:
                logger.error(f"{name} failed after {retries} attempts ❌")
                return []

        attempt += 1


def save_jobs_to_file(job_role,jobs):
    os.makedirs("data", exist_ok=True)

    filename = f"data/{job_role.replace(' ', '_')}.json"

    with open(filename, "w") as f:
        json.dump(jobs, f, indent=4)

    logger.info(f"Saved {len(jobs)} jobs to {filename}")


def main(job="full stack developer",skills=["react", "javascript", "node", "python", "aws"]):
    start_time = time.time()
    all_jobs = []
    job_title = job
    all_jobs += safe_run("Internshala", internshala_scraper,
                         retries=3, delay=15, role=job, limit=100) # type: ignore
    
    all_jobs += safe_run("Naukri", naukri_job_scraper,
                         retries=3, delay=15, job_title=job, limit=100)  # type: ignore

    all_jobs += safe_run("Foundit", foundit_job_scraper,
                         retries=3, delay=15, job_title=job,
                         skills_list=skills, limit=100, job_freshness=14) # type: ignore

    all_jobs += safe_run("Indeed", indeed_scraper,
                         retries=3, delay=15, role=job, location="India", limit=100, skills_list=skills) # type: ignore

    all_jobs += safe_run("LinkedIn", linkedin_job_scraper,
                         retries=3, delay=15, role=job, location="india", limit=100, time_hours_filter=366, skills_list=skills) # type: ignore

    all_jobs += safe_run("Shine", shine_job_scraper,
                         retries=3, delay=15, role=job, limit=100, skills_list=skills) # type: ignore



    # 🔥 Remove duplicates
    seen = set()
    unique_jobs = []

    for job in all_jobs:
        link = job.get("link")
        if link and link not in seen:
            seen.add(link)
            unique_jobs.append(job)

    logger.info(f"Total unique jobs: {len(unique_jobs)}")
    end_time = time.time()
    logger.info(f"Total time taken: {end_time - start_time:.2f} seconds")
    # 💾 Save to file
    save_jobs_to_file(job_title, unique_jobs)

    return unique_jobs


if __name__ == "__main__":
    job_role_list = {
    "job_roles": [
        {
        "role": "Frontend Developer",
        "skills": ["HTML", "CSS", "JavaScript", "React", "Responsive Design"]
        },
        {
        "role": "Backend Developer",
        "skills": ["Node.js", "Express", "MongoDB", "SQL", "REST APIs"]
        },
        {
        "role": "Data Analyst",
        "skills": ["Python", "SQL", "Excel", "Data Visualization", "Statistics"]
        },
        {
        "role": "DevOps Engineer",
        "skills": ["Linux", "Docker", "Kubernetes", "CI/CD", "AWS"]
        },
        {
        "role": "Mobile App Developer",
        "skills": ["Flutter", "Dart", "React Native", "Firebase", "REST APIs"]
        }
    ]
    }
    for job in job_role_list["job_roles"]:
        print(f"Scraping for role: {job['role']} with skills: {', '.join(job['skills'])}")
        main(job=job['role'], skills=job['skills'])
    print("Scraping completed for all roles.")
