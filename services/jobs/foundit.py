from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import re

def extract_experience(text):
    text = text.lower()

    # ✅ 1. Fresher detection (TOP PRIORITY)
    if any(word in text for word in ["fresher", "entry level", "no experience"]):
        return "0 years"

    # ✅ 2. Range (5-7 years → take MIN = 5)
    range_match = re.search(r'(\d+)\s*-\s*(\d+)\s*years', text)
    if range_match:
        return f"{range_match.group(1)} years"

    # ✅ 3. Plus format (3+ years → take 3)
    plus_match = re.search(r'(\d+)\+?\s*years', text)
    if plus_match:
        return f"{plus_match.group(1)} years"

    # ❌ Ignore loose numbers like "7" or "2" alone
    return "Not found"

def clean_job_title(title):
    title = title.lower()
    title = re.sub(r'[^a-z0-9 ]', ' ', title)   # remove special chars like /
    title = re.sub(r'\s+', '-', title.strip())  # replace spaces with -
    return title
def foundit_job_scraper(job_title="java developer",skills_list=["java", "python", "react", "node", "aws", "sql", "spring"],job_freshness=3,limit=50):
    """_summary_

    Args:
        job_title (str, optional): _description_. Defaults to "java developer".
        skills_list (list, optional): _description_. Defaults to ["java", "python", "react", "node", "aws", "sql", "spring"].
        job_freshness (int, optional): It is for filtering jobs based on freshness on Days. Defaults to 3.
        limit (int, optional): The maximum number of jobs to scrape. Defaults to 50.

    """
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--start-maximized")
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument("--user-agent=Mozilla/5.0")

    driver = webdriver.Chrome(options=options)
    wait = WebDriverWait(driver, 20)
    results = []
    i=1
    clean_title = clean_job_title(job_title)
    while len(results) <= limit:
        
        url = f"https://www.foundit.in/search/{clean_title}-jobs?start={i}&limit=20&query={clean_title.replace('-', '+')}&jobFreshness={job_freshness}"
        #https://www.foundit.in/search/java-developer-jobs?start=3&limit=100&query=java+developer&jobFreshness=10
        driver.get(url)
        # print(f"Scraping Foundit - Page {i} - URL: {url}")
        # ✅ Wait for job cards (generic)
        wait.until(EC.presence_of_element_located((By.XPATH, "//div[contains(@class,'card')]")))

        time.sleep(3)

        jobs = driver.find_elements(By.XPATH, "//div[contains(@class,'card')]")

        print("\n--- Foundit Jobs ---\n")

        import re
        for job in jobs[:limit]:
            try:
                title = job.find_element(By.XPATH, ".//a").text
                link = job.find_element(By.XPATH, ".//a").get_attribute("href")

                # 🔹 Company
                try:
                    company = job.find_element(By.XPATH, ".//span").text
                except:
                    company = "Not found"

                # 🔹 Location
                try:
                    location = job.find_element(By.XPATH, ".//*[contains(text(),'India')]").text
                except:
                    location = "Not found"

                # 🚀 OPEN JOB PAGE (NEW TAB)
                driver.execute_script("window.open(arguments[0]);", link)
                driver.switch_to.window(driver.window_handles[1])

                time.sleep(3)

                # 📄 Get full page text
                page_text = driver.find_element(By.TAG_NAME, "body").get_attribute("innerText").lower()

                experience = extract_experience(page_text)
                
                # 🎯 SKILLS (better)
                skills = [s for s in skills_list if s in page_text]

                # print(f"Title: {title}")
                # print(f"Company: {company}")
                # print(f"Location: {location}")
                # print(f"Experience: {experience}")
                # print(f"Skills: {', '.join(skills) if skills else 'Not found'}")
                # print(f"Link: {link}")
                # print("-" * 50)
                job_data = {
                    "Shortlist_job_title": job_title,
                    "title": title,
                    "company": company,
                    "location": location,
                    "experience": experience,
                    "skills": skills,
                    "link": link,
                    "posted": f"Last {job_freshness} days",
                    "TimeOfScrape": time.strftime("%Y-%m-%d %H:%M:%S"),
                    "source": "Foundit"
                }

                results.append(job_data)
                # ❌ Close tab
                driver.close()
                driver.switch_to.window(driver.window_handles[0])

                time.sleep(1)

            except Exception:
                continue

        import random
        time.sleep(random.uniform(3, 6))
        i += 1
    driver.quit()

    print(f"Total Foundit jobs fetched: {len(results)}")
    return results

if __name__ == "__main__":
    data =foundit_job_scraper()
    seen = set()
    for job in data:        
        if job['link'] not in seen:
            print(job)
            seen.add(job['link'])