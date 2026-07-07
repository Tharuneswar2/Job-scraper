from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import re


# ---------------- EXPERIENCE EXTRACTOR ----------------
def extract_experience(text):
    text = text.lower()

    # Fresher
    if any(word in text for word in ["fresher", "entry level", "no experience"]):
        return "0 years"

    # Range (4-6 OR 4 to 6)
    range_match = re.search(r'(\d+)\s*(?:-|to)\s*(\d+)\s*years', text)
    if range_match:
        return f"{range_match.group(1)} years"

    # Plus (3+ years)
    plus_match = re.search(r'(\d+)\+?\s*years', text)
    if plus_match:
        return f"{plus_match.group(1)} years"

    return "Not found"

def clean_job_title(title):
    title = title.lower()
    title = re.sub(r'[^a-z0-9 ]', ' ', title)   # remove special chars like /
    title = re.sub(r'\s+', '-', title.strip())  # replace spaces with -
    return title
# ---------------- MAIN SCRAPER ----------------
def shine_job_scraper(role="mern stack developer",limit=50,skills_list = [
                    "java", "python", "react", "node", "aws",
                    "sql", "spring", "html", "css", "javascript"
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
    wait = WebDriverWait(driver, 20)
    results = []
    seen_links = set()
    i=1
    clean_title = clean_job_title(role)
    while len(results) < limit:
        if i == 1:
            url = f"https://www.shine.com/job-search/{clean_title}-jobs"
        else:
            url = f"https://www.shine.com/job-search/{clean_title}-jobs-{i}"

        driver.get(url)

        wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))
        time.sleep(4)

        # 🔥 REMOVE POPUP
        driver.execute_script("""
        document.body.style.overflow = "auto";
        let modals = document.querySelectorAll('[class*="modal"], [class*="popup"]');
        modals.forEach(m => m.remove());
        """)

        time.sleep(2)

        # 🔽 SCROLL
        for _ in range(3):
            driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(2)

        print("\n--- Shine Jobs ---\n")

        jobs = driver.find_elements(By.XPATH, "//div[contains(@class,'jobCard')]")

        for job in jobs:
            if len(results) >= limit:
                break

            try:
                title = job.find_element(By.XPATH, ".//a").text.strip()
                link = job.find_element(By.XPATH, ".//a").get_attribute("href")

                if (
                    not title or
                    "alert" in title.lower() or
                    "register" in title.lower() or
                    link in seen_links
                ):
                    continue

                try:
                    posted = job.find_element(
                        By.XPATH,
                        ".//span[contains(text(),'ago') or contains(text(),'Today')]"
                    ).text
                except:
                    posted = None
                # ✅ COMPANY (card)
                try:
                    company = job.find_element(
                        By.XPATH,
                        ".//span[contains(text(),'Ltd') or contains(text(),'Pvt') or contains(text(),'Technologies') or contains(text(),'Group')]"
                    ).text
                except:
                    company = "Not found"

                # ✅ LOCATION (card)
                try:
                    location = job.find_element(By.XPATH, ".//span[contains(text(),'India')]").text
                except:
                    location = "Not found"

                # 🚀 OPEN JOB PAGE
                driver.execute_script("window.open(arguments[0]);", link)
                driver.switch_to.window(driver.window_handles[1])
                time.sleep(3)

                page_text = driver.find_element(By.TAG_NAME, "body").text

                if not posted:
                    try:
                        match = re.search(
                            r'(\d+\s+days?\s+ago|today|just now)',
                            page_text,
                            re.IGNORECASE
                        )
                        if match:
                            posted = match.group(1)
                        else:
                            posted = "Not found"
                    except:
                        posted = "Not found"
                # 🎯 EXPERIENCE
                experience = extract_experience(page_text)

                # 🎯 SKILLS
                
                skills = [s for s in skills_list if s in page_text.lower()]

                # 🔥 COMPANY FALLBACK (About Company section)
                if company == "Not found":
                    try:
                        about = driver.find_element(
                            By.XPATH,
                            "//*[contains(text(),'About Company')]/following::*[1]"
                        )
                        company = about.text.strip()
                    except:
                        try:
                            match = re.search(
                                r'about company\s*\n\s*([^\n]+)',
                                page_text,
                                re.IGNORECASE
                            )
                            if match:
                                company = match.group(1).strip()
                        except:
                            pass

                # 🔥 LOCATION FALLBACK
                if location == "Not found":
                    try:
                        location = driver.find_element(
                            By.XPATH,
                            "//*[contains(text(),'India')]"
                        ).text
                    except:
                        pass

                # print(f"Title: {title}")
                # print(f"Company: {company}")
                # print(f"Location: {location}")
                # print(f"Experience: {experience}")
                # print(f"Skills: {', '.join(skills) if skills else 'Not found'}")
                # print(f"Link: {link}")
                # print("-" * 50)
                job_data = {
                    "Shortlist_job_title": role,
                    "title": title,
                    "company": company,
                    "location": location,
                    "experience": experience,
                    "skills": skills,
                    "posted": posted,
                    "TimeOfScrape": time.strftime("%Y-%m-%d %H:%M:%S"),
                    "link": link,
                    "source": "Shine"
                    
                }
                
                # print(len(results))
                # print(job_data)
                if link not in seen_links:
                    seen_links.add(link)
                    results.append(job_data)
                    
                driver.close()
                driver.switch_to.window(driver.window_handles[0])

                time.sleep(1)

            except Exception:
                continue
        i = i + 1
    driver.quit()
    print(f"Total Shine jobs fetched: {len(results)}")
    return results


# ---------------- RUN ----------------
if __name__ == "__main__":
    data = shine_job_scraper()
    seen = set()
    for job in data:
        if job['link'] not in seen:
            print(job)
            seen.add(job['link'])