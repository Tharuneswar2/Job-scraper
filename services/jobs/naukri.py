import random

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import re

def clean_job_title(title):
    title = title.lower()
    title = re.sub(r'[^a-z0-9 ]', ' ', title)   # remove special chars like /
    title = re.sub(r'\s+', '-', title.strip())  # replace spaces with -
    return title

def naukri_job_scraper(job_title="java developer", limit=50):
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument("user-agent=Mozilla/5.0")

    driver = webdriver.Chrome(options=options)
    wait = WebDriverWait(driver, 20)
    results = []
    seen_links = set()
    i=1
    clean_title = clean_job_title(job_title)
    while len(results) < limit:
        if i == 1:
            url = f"https://www.naukri.com/{clean_title}-jobs"
        else:
            url = f"https://www.naukri.com/{clean_title}-jobs-{i}"
        
        # print(f"Opening: {url}")
        driver.get(url)
        # print(f"Scraping page {i}... Current jobs collected: {len(results)}")
        # print(f"URL: {url}")
        # ⏳ Wait using generic selector
        wait.until(EC.presence_of_element_located((By.XPATH, "//a[contains(@class,'title')]")))

        time.sleep(3)

        jobs = driver.find_elements(By.XPATH, "//div[contains(@class,'tuple')]")

        print("\n--- Naukri Jobs ---\n")
        
        for job in jobs:
            try:
                title = job.find_element(By.XPATH, ".//a[contains(@class,'title')]").text
                company = job.find_element(By.XPATH, ".//a[contains(@class,'subTitle') or contains(@class,'comp-name')]").text
                location = job.find_element(By.XPATH, ".//span[contains(@class,'loc')]").text
                experience = job.find_element(By.XPATH, ".//span[contains(@class,'exp')]").text

                link = job.find_element(By.XPATH, ".//a[contains(@class,'title')]").get_attribute("href")

                # 🎯 SKILLS
                try:
                    skill_elements = job.find_elements(
                        By.XPATH,
                        ".//ul[contains(@class,'tags')]//li"
                    )

                    skills = [
                        s.text.strip()
                        for s in skill_elements
                        if s.text.strip()
                    ]

                except Exception:
                    skills = []

                # 🆕 POSTED DATE
                try:
                    posted = job.find_element(
                        By.XPATH,
                        ".//span[contains(@class,'job-post-day') or contains(text(),'ago') or contains(text(),'Today')]"
                    ).text
                except:
                    posted = "Not found"

                job_data = {
                    "Shortlist_job_title": job_title,
                    "title": title,
                    "company": company,
                    "location": location,
                    "experience": experience,
                    "skills": skills,
                    "posted": posted,
                    "TimeOfScrape": time.strftime("%Y-%m-%d %H:%M:%S"),
                    "link": link,
                    "source": "Naukri"
                }

                # 🆕 Deduplicate based on link
                if link not in seen_links:
                    seen_links.add(link)
                    results.append(job_data)
                    # print(f"Job added: {len(results)}")
                if len(results) >= limit:
                    break
                # print(len(results))
                # import random
                # time.sleep(random.uniform(3, 6))
            except Exception:
                continue
        i= i+1
    driver.quit()
    print(f"Total Naukri jobs fetched: {len(results)}")
    return results
if __name__ == "__main__":
    data = naukri_job_scraper(job_title="java developer", limit=100)
    
    seen = set()

    for job in data:
        if job['link'] not in seen:
            print(job)
            seen.add(job['link'])