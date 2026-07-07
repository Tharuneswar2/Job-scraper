# 🔍 JobRadar — Streamlit gui for Job Scraper

A beautiful Streamlit-based dashboard to scrape, view, filter, and search jobs from **6 major Indian job portals** — all from one UI.

| Portal | Status |
|--------|--------|
| LinkedIn | ✅ |
| Naukri | ✅ |
| Indeed | ✅ |
| Foundit | ✅ |
| Shine | ✅ |
| Internshala | ✅ |

---

## 📦 Prerequisites

- **Python 3.8+**
- **Google Chrome** installed (required by Selenium scrapers)
- **ChromeDriver** matching your Chrome version

---

## 🚀 Quick Start

### 1. Clone the repo (if not already done)

```bash
git clone https://github.com/CRIATIVO-Backend-Team/Job-scraper.git
cd Job-scraper
```

### 2. Install dependencies

```bash
pip install selenium streamlit
```

### 3. Run the Streamlit app

```bash
streamlit run gui/app.py
```

The app will open in your browser at **http://localhost:8501**.

---

## 🖥️ How to Use

### Live Scraping

1. Open the **sidebar** (left panel).
2. Enter a **Job Role** (e.g. `Full Stack Developer`).
3. Enter **Skills** as comma-separated values (e.g. `React, Node.js, Python`).
4. Select which **Sources** to scrape from.
5. Set the **Max jobs per source** slider.
6. Click **🚀 Start Scraping**.
7. Wait for the scrapers to finish — a progress bar will show live status.
8. Results are displayed as detailed cards and automatically saved to `data/`.

### Load Saved Results

1. In the sidebar under **📂 Load Saved Data**, pick a previously saved JSON file.
2. Click **📥 Load File**.
3. All saved jobs will be displayed instantly — no scraping needed.

### Filter & Search

- Use the **🔎 Search** box to find jobs by title, company, location, or skill.
- **Filter by source** to show only specific portals.
- **Sort** by company or title alphabetically.
- Results are **paginated** (20 per page) for easy browsing.

---

## 📁 Project Structure

```
Job-scraper/
├── gui/
│   ├── app.py              # Streamlit UI
│   └── README.md           # This file
├── services/
│   ├── jobs/
│   │   ├── linkedIn.py     # LinkedIn scraper
│   │   ├── naukri.py       # Naukri scraper
│   │   ├── indeed.py       # Indeed scraper
│   │   ├── foundit.py      # Foundit scraper
│   │   └── shine.py        # Shine scraper
│   └── internship/
│       └── intershala.py   # Internshala scraper
├── data/                   # Scraped results (JSON)
├── logs/                   # Scraper logs
├── main.py                 # CLI scraper entry point
├── logger.py               # Logging config
└── requirements.txt        # Dependencies
```

---

## ⚠️ Troubleshooting

| Issue | Fix |
|-------|-----|
| `streamlit: command not found` | Add `~/.local/bin` to your PATH: `export PATH="$HOME/.local/bin:$PATH"` |
| Chrome/ChromeDriver errors | Ensure Chrome is installed and `chromedriver` matches your Chrome version |
| Scrapers return 0 jobs | Some portals may block requests — try reducing the limit or adding delays |
| `ModuleNotFoundError` | Run `pip install selenium streamlit` again |

---

## 🏃 Running the CLI Scraper (without gui)

You can still use the original command-line scraper:

```bash
python main.py
```

This scrapes all predefined roles and saves results to `data/`.
