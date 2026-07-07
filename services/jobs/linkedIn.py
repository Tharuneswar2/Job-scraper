from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import re
import random
def get_time_filter(hours):
    seconds = hours * 3600
    return f"r{seconds}"

def clean_job_title(title):
    title = title.lower()
    title = re.sub(r'[^a-z0-9 ]', ' ', title)   # remove special chars like /
    title = re.sub(r'\s+', ' ', title.strip())  # replace spaces with spaces
    return title
def linkedin_job_scraper(role="Full Stack Developer", location="india", time_hours_filter=168, limit=100,skills_list = [
                "python", "java", "javascript", "react", "node", "django",
                "flask", "mongodb", "sql", "aws", "docker", "kubernetes",
                "html", "css", "typescript"
            ]):
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument("user-agent=Mozilla/5.0")

    driver = webdriver.Chrome(options=options)
    wait = WebDriverWait(driver, 15)

    clean_role = clean_job_title(role)
    url = f"https://www.linkedin.com/jobs/search?keywords={clean_role}&location={location}&geoId=102713980&f_TPR={get_time_filter(time_hours_filter)}"
    driver.get(url)

    wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "div.base-search-card")))

    # Remove popup
    driver.execute_script("""
    let modal = document.querySelector('.artdeco-modal-overlay');
    if(modal){ modal.remove(); }
    document.body.classList.remove('artdeco-modal-open');
    """)

    print("--- LinkedIn Jobs ---\n")

    jobs = []
    last_count = 0
    scroll_attempts = 0

    while len(jobs) < limit:
        # Scroll
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(random.uniform(2, 4))

        # Click "See more jobs" button if present
        try:
            button = driver.find_element(By.XPATH, "//button[contains(., 'See more jobs')]")
            if button.is_displayed():
                driver.execute_script("arguments[0].click();", button)
                print("Clicked 'See more jobs'")
                time.sleep(random.uniform(2, 4))
        except:
            pass

        # Get jobs
        jobs = driver.find_elements(By.CSS_SELECTOR, "div.base-search-card")
        print(f"Loaded jobs: {len(jobs)}")
        time.sleep(10) # 10 seconds delay to mimic human behavior and allow new jobs to load
        # Check if new jobs loaded
        if len(jobs) == last_count:
            scroll_attempts += 1
        else:
            scroll_attempts = 0

        # Stop if nothing new
        if scroll_attempts >= 3:
            print("No more jobs loading")
            break

        last_count = len(jobs)

    # ✅ IMPORTANT: limit after loading
    jobs = jobs[:limit]

    results = []
    seen_links = set()   # ✅ dedup at source

    for job in jobs[:limit]:
    # for job in jobs:
        try:
            title_el = job.find_element(By.CSS_SELECTOR, "h3.base-search-card__title")
            company_el = job.find_element(By.CSS_SELECTOR, "h4.base-search-card__subtitle")
            location_el = job.find_element(By.CSS_SELECTOR, "span.job-search-card__location")

            title = title_el.text.strip() or title_el.get_attribute("innerText").strip()
            company = company_el.text.strip() or company_el.get_attribute("innerText").strip()
            location = location_el.text.strip() or location_el.get_attribute("innerText").strip()

            link = job.find_element(By.CSS_SELECTOR, "a.base-card__full-link").get_attribute("href")
            clean_link = link.split("?")[0]

            # ❌ Skip duplicates early
            if clean_link in seen_links:
                continue
            seen_links.add(clean_link)

            # 🆕 Posted date (card level)
            try:
                # ✅ Method 1 (old LinkedIn structure)
                posted = job.find_element(By.CSS_SELECTOR, "time").text.strip()

            except:
                try:
                    # ✅ Method 2 (NEW structure - tvm text)
                    posted = job.find_element(
                        By.XPATH,
                        ".//span[contains(@class,'tvm__text')]//span"
                    ).text.strip()

                except:
                    try:
                        # ✅ Method 3 (Reposted case - <strong>)
                        posted = job.find_element(
                            By.XPATH,
                            ".//strong[contains(text(),'ago')]"
                        ).text.strip()

                    except:
                        try:
                            # ✅ Method 4 (generic fallback)
                            posted = job.find_element(
                                By.XPATH,
                                ".//*[contains(text(),'ago')]"
                            ).text.strip()

                        except:
                            posted = "Not found"

            # Open job page
            driver.execute_script("window.open(arguments[0]);", clean_link)
            driver.switch_to.window(driver.window_handles[1])

            time.sleep(3)

            # Remove popup again
            driver.execute_script("""
            let modal = document.querySelector('.artdeco-modal-overlay');
            if(modal){ modal.remove(); }
            let backdrop = document.querySelector('.artdeco-modal-backdrop');
            if(backdrop){ backdrop.remove(); }
            document.body.classList.remove('artdeco-modal-open');
            """)

            time.sleep(2)

            page_text = driver.find_element(By.TAG_NAME, "body").get_attribute("innerText").lower()

            # 🎯 Experience
            exp_patterns = [
                r'(\d+\+?\s*years)',
                r'(\d+\s*-\s*\d+\s*years)',
                r'(\d+\s*yrs)',
                r'(\d+\s*year)'
            ]

            experience = []
            for pattern in exp_patterns:
                experience += re.findall(pattern, page_text)

            experience = ", ".join(set(experience)) if experience else "Not found"

            # 🎯 Skills
            

            found_skills = [skill for skill in skills_list if skill in page_text]

            # ✅ Final object
            job_data = {
                "Shortlist_job_title": role,
                "title": title,
                "company": company,
                "location": location,
                "experience": experience,
                "skills": found_skills,
                "posted": posted,          # ✅ NEW
                "TimeOfScrape": time.strftime("%Y-%m-%d %H:%M:%S"),
                "link": clean_link,
                "source": "LinkedIn"
            }

            results.append(job_data)

            driver.close()
            driver.switch_to.window(driver.window_handles[0])

            time.sleep(1)

        except Exception:
            continue

    driver.quit()
    print(f"Total LinkedIn jobs fetched: {len(results)}")
    return results


# ---------------- RUN ----------------
if __name__ == "__main__":
    data = linkedin_job_scraper()

    for job in data:
        print(job)