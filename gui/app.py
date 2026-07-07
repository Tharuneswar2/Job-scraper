import streamlit as st
import sys
import os
import json
import time
import threading
from datetime import datetime

# Add parent directory to path so we can import scraper modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from services.jobs.linkedIn import linkedin_job_scraper
from services.internship.intershala import internshala_scraper
from services.jobs.naukri import naukri_job_scraper
from services.jobs.indeed import indeed_scraper
from services.jobs.foundit import foundit_job_scraper
from services.jobs.shine import shine_job_scraper

# ─── Page Config ───
st.set_page_config(
    page_title="JobRadar — Smart Job Scraper",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── Custom CSS ───
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

/* Global */
html, body, [class*="css"] { font-family: 'Inter', sans-serif; }

/* Hide default streamlit branding */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}

/* Sidebar styling */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0f0c29 0%, #1a1a3e 50%, #24243e 100%);
}
[data-testid="stSidebar"] * { color: #e0e0ff !important; }
[data-testid="stSidebar"] .stSelectbox label,
[data-testid="stSidebar"] .stMultiSelect label,
[data-testid="stSidebar"] .stSlider label,
[data-testid="stSidebar"] .stTextInput label { font-weight: 600; letter-spacing: 0.02em; }

/* Job Card */
.job-card {
    background: linear-gradient(135deg, #1e1e2f 0%, #2a2a4a 100%);
    border: 1px solid rgba(139, 92, 246, 0.15);
    border-radius: 16px;
    padding: 24px;
    margin-bottom: 16px;
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
    position: relative;
    overflow: hidden;
}
.job-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0;
    width: 4px; height: 100%;
    background: linear-gradient(180deg, #8b5cf6, #06b6d4);
    border-radius: 4px 0 0 4px;
}
.job-card:hover {
    border-color: rgba(139, 92, 246, 0.4);
    transform: translateY(-2px);
    box-shadow: 0 8px 32px rgba(139, 92, 246, 0.15);
}
.job-title {
    font-size: 1.15rem;
    font-weight: 700;
    color: #f0f0ff;
    margin-bottom: 6px;
}
.job-company {
    font-size: 0.95rem;
    color: #a78bfa;
    font-weight: 500;
    margin-bottom: 12px;
}
.job-meta {
    display: flex;
    flex-wrap: wrap;
    gap: 12px;
    margin-bottom: 14px;
}
.job-meta-item {
    display: inline-flex;
    align-items: center;
    gap: 5px;
    font-size: 0.82rem;
    color: #c4b5fd;
    background: rgba(139, 92, 246, 0.1);
    padding: 4px 12px;
    border-radius: 20px;
    border: 1px solid rgba(139, 92, 246, 0.15);
}
.job-skills {
    display: flex;
    flex-wrap: wrap;
    gap: 6px;
    margin-bottom: 14px;
}
.skill-tag {
    font-size: 0.75rem;
    color: #67e8f9;
    background: rgba(6, 182, 212, 0.12);
    padding: 3px 10px;
    border-radius: 12px;
    border: 1px solid rgba(6, 182, 212, 0.2);
    font-weight: 500;
}
.job-link a {
    color: #818cf8 !important;
    font-weight: 600;
    text-decoration: none;
    font-size: 0.88rem;
    transition: color 0.2s;
}
.job-link a:hover { color: #c4b5fd !important; }
.source-badge {
    position: absolute;
    top: 16px; right: 16px;
    font-size: 0.72rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    padding: 4px 12px;
    border-radius: 20px;
}
.source-naukri { background: rgba(239,68,68,0.15); color: #fca5a5; border: 1px solid rgba(239,68,68,0.3); }
.source-linkedin { background: rgba(59,130,246,0.15); color: #93c5fd; border: 1px solid rgba(59,130,246,0.3); }
.source-indeed { background: rgba(234,179,8,0.15); color: #fde68a; border: 1px solid rgba(234,179,8,0.3); }
.source-foundit { background: rgba(16,185,129,0.15); color: #6ee7b7; border: 1px solid rgba(16,185,129,0.3); }
.source-shine { background: rgba(245,158,11,0.15); color: #fcd34d; border: 1px solid rgba(245,158,11,0.3); }
.source-internshala { background: rgba(139,92,246,0.15); color: #c4b5fd; border: 1px solid rgba(139,92,246,0.3); }

/* Stats cards */
.stat-card {
    background: linear-gradient(135deg, #1e1e2f, #2a2a4a);
    border: 1px solid rgba(139,92,246,0.15);
    border-radius: 16px;
    padding: 20px;
    text-align: center;
}
.stat-number {
    font-size: 2.2rem;
    font-weight: 800;
    background: linear-gradient(135deg, #8b5cf6, #06b6d4);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
.stat-label {
    font-size: 0.82rem;
    color: #a5a5c0;
    font-weight: 500;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    margin-top: 4px;
}

/* Hero */
.hero-title {
    font-size: 2.4rem;
    font-weight: 800;
    background: linear-gradient(135deg, #8b5cf6, #06b6d4, #8b5cf6);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 4px;
}
.hero-sub {
    font-size: 1rem;
    color: #a5a5c0;
    font-weight: 400;
}
</style>
""", unsafe_allow_html=True)


# ─── Source badge helper ───
def source_class(source: str) -> str:
    mapping = {
        "Naukri": "source-naukri",
        "LinkedIn": "source-linkedin",
        "Indeed": "source-indeed",
        "Foundit": "source-foundit",
        "Shine": "source-shine",
        "Internshala": "source-internshala",
    }
    return mapping.get(source, "source-naukri")


def render_job_card(job: dict):
    src = job.get("source", "Unknown")
    skills_html = ""
    if job.get("skills"):
        skills_html = '<div class="job-skills">' + "".join(
            f'<span class="skill-tag">{s}</span>' for s in job["skills"]
        ) + "</div>"

    loc = job.get("location", "")
    exp = job.get("experience", "")
    posted = job.get("posted", "")
    scraped = job.get("TimeOfScrape", "")

    meta_items = ""
    if loc and loc != "Not found":
        meta_items += f'<span class="job-meta-item">📍 {loc}</span>'
    if exp and exp != "Not found":
        meta_items += f'<span class="job-meta-item">💼 {exp}</span>'
    if posted and posted != "Not found":
        meta_items += f'<span class="job-meta-item">🕒 {posted}</span>'
    if scraped:
        meta_items += f'<span class="job-meta-item">📅 Scraped: {scraped}</span>'

    link = job.get("link", "#")

    st.markdown(f"""
    <div class="job-card">
        <span class="source-badge {source_class(src)}">{src}</span>
        <div class="job-title">{job.get("title", "Untitled")}</div>
        <div class="job-company">{job.get("company", "Unknown Company")}</div>
        <div class="job-meta">{meta_items}</div>
        {skills_html}
        <div class="job-link">
            <a href="{link}" target="_blank">🔗 View & Apply →</a>
        </div>
    </div>
    """, unsafe_allow_html=True)


# ─── Scraper wrapper that pushes live status to session state ───
SCRAPERS = {
    "Internshala": {
        "fn": internshala_scraper,
        "call": lambda job, skills, limit: internshala_scraper(role=job, limit=limit),
    },
    "Naukri": {
        "fn": naukri_job_scraper,
        "call": lambda job, skills, limit: naukri_job_scraper(job_title=job, limit=limit),
    },
    "Foundit": {
        "fn": foundit_job_scraper,
        "call": lambda job, skills, limit: foundit_job_scraper(
            job_title=job, skills_list=skills, limit=limit, job_freshness=14
        ),
    },
    "Indeed": {
        "fn": indeed_scraper,
        "call": lambda job, skills, limit: indeed_scraper(
            role=job, location="India", limit=limit, skills_list=skills
        ),
    },
    "LinkedIn": {
        "fn": linkedin_job_scraper,
        "call": lambda job, skills, limit: linkedin_job_scraper(
            role=job, location="india", limit=limit, time_hours_filter=366, skills_list=skills
        ),
    },
    "Shine": {
        "fn": shine_job_scraper,
        "call": lambda job, skills, limit: shine_job_scraper(
            role=job, limit=limit, skills_list=skills
        ),
    },
}


def run_scraper(name, job, skills, limit, retries=2, delay=10):
    """Run a single scraper with retries. Returns list of job dicts."""
    for attempt in range(1, retries + 1):
        try:
            data = SCRAPERS[name]["call"](job, skills, limit)
            return data if data else []
        except Exception:
            if attempt < retries:
                time.sleep(delay)
            else:
                return []


# ─── Sidebar ───
with st.sidebar:
    st.markdown("## ⚙️ Scraper Configuration")
    st.markdown("---")

    job_role = st.text_input("🎯 Job Role", value="Full Stack Developer", help="Enter the role you want to search for")

    skills_input = st.text_input(
        "🛠️ Skills (comma-separated)",
        value="React, JavaScript, Node.js, Python, AWS",
        help="Skills to filter results",
    )
    skills_list = [s.strip() for s in skills_input.split(",") if s.strip()]

    selected_sources = st.multiselect(
        "🌐 Sources",
        options=list(SCRAPERS.keys()),
        default=list(SCRAPERS.keys()),
        help="Select which job portals to scrape",
    )

    limit = st.slider("📊 Max jobs per source", 10, 200, 50, step=10)

    st.markdown("---")

    run_btn = st.button("🚀 Start Scraping", use_container_width=True, type="primary")

    st.markdown("---")
    st.markdown("### 📂 Load Saved Data")
    data_dir = os.path.join(os.path.dirname(__file__), "..", "data")
    saved_files = []
    if os.path.isdir(data_dir):
        saved_files = sorted([f for f in os.listdir(data_dir) if f.endswith(".json")])

    selected_file = st.selectbox("Pick a saved file", ["— none —"] + saved_files)
    load_btn = st.button("📥 Load File", use_container_width=True)

# ─── Hero ───
st.markdown("""
<div style="margin-bottom:24px;">
    <div class="hero-title">🔍 JobRadar</div>
    <div class="hero-sub">Aggregate jobs from LinkedIn · Naukri · Indeed · Foundit · Shine · Internshala</div>
</div>
""", unsafe_allow_html=True)

# ─── Initialise session state ───
if "jobs" not in st.session_state:
    st.session_state.jobs = []

# ─── Load saved file ───
if load_btn and selected_file != "— none —":
    fpath = os.path.join(data_dir, selected_file)
    with open(fpath) as f:
        st.session_state.jobs = json.load(f)
    st.success(f"Loaded **{len(st.session_state.jobs)}** jobs from `{selected_file}`")

# ─── Run scrapers ───
if run_btn:
    if not selected_sources:
        st.error("Select at least one source!")
    else:
        all_jobs = []
        progress = st.progress(0, text="Initialising scrapers…")
        status_area = st.empty()

        for idx, src in enumerate(selected_sources):
            frac = idx / len(selected_sources)
            progress.progress(frac, text=f"Scraping **{src}**… ({idx+1}/{len(selected_sources)})")
            status_area.info(f"⏳ Running **{src}** scraper — this may take a minute…")

            jobs = run_scraper(src, job_role, skills_list, limit)
            all_jobs.extend(jobs)

        progress.progress(1.0, text="✅ Complete!")

        # Deduplicate
        seen = set()
        unique = []
        for j in all_jobs:
            lnk = j.get("link")
            if lnk and lnk not in seen:
                seen.add(lnk)
                unique.append(j)

        st.session_state.jobs = unique
        status_area.empty()

        # Save to file
        os.makedirs(data_dir, exist_ok=True)
        fname = f"{job_role.replace(' ', '_')}.json"
        with open(os.path.join(data_dir, fname), "w") as f:
            json.dump(unique, f, indent=4)

        st.success(f"🎉 Scraped **{len(unique)}** unique jobs! Saved to `data/{fname}`")

# ─── Display results ───
jobs = st.session_state.jobs

if jobs:
    # Stats row
    sources_count = {}
    for j in jobs:
        s = j.get("source", "Unknown")
        sources_count[s] = sources_count.get(s, 0) + 1

    cols = st.columns(min(len(sources_count) + 1, 7))
    with cols[0]:
        st.markdown(f"""
        <div class="stat-card">
            <div class="stat-number">{len(jobs)}</div>
            <div class="stat-label">Total Jobs</div>
        </div>""", unsafe_allow_html=True)

    for i, (src, cnt) in enumerate(sources_count.items()):
        if i + 1 < len(cols):
            with cols[i + 1]:
                st.markdown(f"""
                <div class="stat-card">
                    <div class="stat-number">{cnt}</div>
                    <div class="stat-label">{src}</div>
                </div>""", unsafe_allow_html=True)

    st.markdown("")

    # Filters
    fcol1, fcol2, fcol3 = st.columns([2, 1, 1])
    with fcol1:
        search_q = st.text_input("🔎 Search jobs", placeholder="e.g. React, Remote, Google…")
    with fcol2:
        filter_src = st.multiselect("Filter by source", options=list(sources_count.keys()), default=list(sources_count.keys()))
    with fcol3:
        sort_opt = st.selectbox("Sort by", ["Default", "Company A-Z", "Title A-Z"])

    filtered = [
        j for j in jobs
        if j.get("source", "Unknown") in filter_src
        and (
            not search_q
            or search_q.lower() in j.get("title", "").lower()
            or search_q.lower() in j.get("company", "").lower()
            or search_q.lower() in j.get("location", "").lower()
            or search_q.lower() in " ".join(j.get("skills", [])).lower()
        )
    ]

    if sort_opt == "Company A-Z":
        filtered.sort(key=lambda j: j.get("company", "").lower())
    elif sort_opt == "Title A-Z":
        filtered.sort(key=lambda j: j.get("title", "").lower())

    st.markdown(f"**Showing {len(filtered)}** of {len(jobs)} jobs")

    # Paginate
    PAGE_SIZE = 20
    total_pages = max(1, (len(filtered) + PAGE_SIZE - 1) // PAGE_SIZE)
    page = st.number_input("Page", 1, total_pages, 1, key="page_num")
    page_jobs = filtered[(page - 1) * PAGE_SIZE : page * PAGE_SIZE]

    for job in page_jobs:
        render_job_card(job)

    st.caption(f"Page {page} of {total_pages}")
else:
    st.markdown("""
    <div style="text-align:center; padding:80px 20px;">
        <div style="font-size:4rem; margin-bottom:16px;">🚀</div>
        <div style="font-size:1.3rem; color:#a5a5c0; font-weight:500;">
            Configure your search in the sidebar and hit <strong>Start Scraping</strong>,<br>
            or <strong>Load</strong> a previously saved results file.
        </div>
    </div>
    """, unsafe_allow_html=True)
