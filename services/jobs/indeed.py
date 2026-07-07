from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time
import re


# ---------------- EXPERIENCE ----------------
def extract_experience(text):
    text = text.lower()

    if any(word in text for word in ["fresher", "entry level", "no experience"]):
        return "0 years"

    range_match = re.search(r'(\d+)\s*-\s*(\d+)\s*years', text)
    if range_match:
        return f"{range_match.group(1)} years"

    plus_match = re.search(r'(\d+)\+?\s*years', text)
    if plus_match:
        return f"{plus_match.group(1)} years"

    return "Not found"

def clean_job_title(title):
    title = title.lower()
    title = re.sub(r'[^a-z0-9 ]', ' ', title)   # remove special chars like /
    title = re.sub(r'\s+', '+', title.strip())  # replace spaces with +
    return title
# ---------------- SCRAPER ----------------
def indeed_scraper(role="frontend developer", location="India", limit=10,skills_list = [
                "react", "javascript", "typescript", "html", "css",
                "tailwind", "redux", "node", "api", "git"
            ]):
    options = Options()

    # 🔥 HEADLESS (BACKGROUND)
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    # 🔥 ANTI-BOT
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument(
        "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36"
    )

    driver = webdriver.Chrome(options=options)
    clean_title = clean_job_title(role)
    url = f"https://in.indeed.com/jobs?q={clean_title}&l={location}&sort=date"
    driver.get(url)

    time.sleep(6)

    # 🔽 Scroll
    for _ in range(3):
        driver.execute_script("window.scrollBy(0, 1000);")
        time.sleep(2)

    jobs = driver.find_elements(By.XPATH, "//div[contains(@class,'job_seen_beacon')]")

    print("\n--- Indeed Jobs ---\n")

    results = []
    seen_links = set()

    for job in jobs[:limit]:
        try:
            # ✅ TITLE
            try:
                title = job.find_element(By.XPATH, ".//h2//span").text.strip()
            except:
                title = "Not found"

            # ✅ LINK
            try:
                link = job.find_element(By.XPATH, ".//a").get_attribute("href")
            except:
                continue

            if not link:
                continue

            

            # ❌ Skip duplicates early
            if link in seen_links:
                continue
            seen_links.add(link)

            # ✅ COMPANY
            try:
                company = job.find_element(By.XPATH, ".//span[contains(@class,'companyName')]").text
            except:
                company = "Not found"

            # ✅ LOCATION (renamed to avoid overwrite)
            try:
                job_location = job.find_element(
                    By.XPATH, ".//div[contains(@class,'companyLocation')]"
                ).text
            except:
                job_location = "Not found"

            # 🆕 POSTED DATE
            try:
                posted = job.find_element(By.XPATH, ".//span[contains(@class,'date')]").text
            except:
                posted = "Not found"

            # 🚀 OPEN JOB PAGE
            driver.execute_script("window.open(arguments[0]);", link)
            driver.switch_to.window(driver.window_handles[-1])

            time.sleep(3)

            page_text = driver.page_source.lower()

            # 🎯 EXPERIENCE
            experience = extract_experience(page_text)

            # 🎯 SKILLS
            
            skills = [s for s in skills_list if s in page_text]

            # ✅ FINAL OBJECT
            job_data = {
                "Shortlist_job_title": role,
                "title": title,
                "company": company,
                "location": job_location,
                "experience": experience,
                "skills": skills,
                "posted": posted,          # ✅ NEW
                "TimeOfScrape": time.strftime("%Y-%m-%d %H:%M:%S"),
                "link": link,
                "source": "Indeed"
            }

            results.append(job_data)

            # 🔙 Close tab safely
            driver.close()
            driver.switch_to.window(driver.window_handles[0])

            time.sleep(1)

        except Exception:
            continue

    driver.quit()
    print(f"Total Indeed jobs fetched: {len(results)}")
    return results


# ---------------- RUN ----------------
if __name__ == "__main__":
    data = indeed_scraper()

    for job in data:
        print(job)