from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import re
def get_internship_count(driver, wait):
    try:
        # Wait for heading to load
        heading = wait.until(
            EC.presence_of_element_located(
                (By.XPATH, "//h1[contains(@class,'page-heading')]")
            )
        ).text.strip()

        # Extract number (e.g., "114 Full Stack Development Internships")
        match = re.search(r'\d+', heading)

        if match:
            return int(match.group())
        else:
            return 0

    except Exception:
        return 0
def remove_popup(driver):
    driver.execute_script("""
    document.body.style.overflow = "auto";

    let nudge = document.getElementById('register_nudge');
    if(nudge){ nudge.remove(); }

    document.querySelectorAll('*').forEach(el => {
        let style = window.getComputedStyle(el);
        if (style.position === 'fixed' && parseInt(style.zIndex) > 1000) {
            el.remove();
        }
    });
    """)
def clean_job_title(title):
    title = title.lower()
    title = re.sub(r'[^a-z0-9 ]', ' ', title)   # remove special chars like /
    title = re.sub(r'\s+', '-', title.strip())  # replace spaces with -
    return title

def internshala_scraper(role="full stack development",limit=10):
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
    seen = set()
    i = 1
    while len(results) < limit:
        if i > 1:
            url = f"https://internshala.com/internships/{clean_job_title(role)}-internship/page-{i}"
        else:
            url = f"https://internshala.com/internships/{clean_job_title(role)}-internship/"

        driver.get(url)
        remove_popup(driver)

        print(f"Opening: {url}")

        wait.until(lambda d: d.execute_script("return document.readyState") == "complete")
        time.sleep(1.5)

        count = get_internship_count(driver, wait)
        if count < limit:
            limit = count

        # Scroll
        for _ in range(3):
            driver.execute_script("window.scrollTo(0, document.documentElement.scrollHeight);")
            remove_popup(driver)
            time.sleep(1)

        jobs = driver.find_elements(By.CSS_SELECTOR, "div.individual_internship")

        if not jobs:
            print("No more internships found")
            break

        for job in jobs:
            if len(results) >= limit:
                break

            try:
                link_el = job.find_element(By.CSS_SELECTOR, "a.job-title-href")
                link = link_el.get_attribute("href")

                if link in seen:
                    continue
                seen.add(link)

                title = link_el.text.strip()

                company = job.find_element(By.CSS_SELECTOR, ".company-name").text.strip()
                location = job.find_element(By.CSS_SELECTOR, ".locations a").text
                stipend = job.find_element(By.CSS_SELECTOR, ".stipend").text

                duration = job.find_elements(By.CSS_SELECTOR, ".row-1-item span")[1].text

                skills = [s.text for s in job.find_elements(By.CSS_SELECTOR, ".job_skill")]

                posted = job.find_element(By.CSS_SELECTOR, ".status-success span").text

                job_data = {
                    "Shortlist_job_title": role,
                    "title": title,
                    "company": company,
                    "location": location,
                    "stipend": stipend,
                    "duration": duration,
                    "skills": skills,
                    "link": link,
                    "posted": posted,
                    "TimeOfScrape": time.strftime("%Y-%m-%d %H:%M:%S"),
                    "source": "Internshala"
                }

                results.append(job_data)
                print(len(results), job_data)

            except Exception:
                continue

        i += 1
    driver.quit()
    print(f"Total Internshala internships fetched: {len(results)}")
    return results   # ✅ RETURN DATA


# ---------------- RUN ----------------
if __name__ == "__main__":
    data = internshala_scraper(role="Cybersecurity")

    seen = set()

    for job in data:
        if job['link'] not in seen:
            print(job)
            seen.add(job['link'])