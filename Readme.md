# RemoteOK Job Scraper & Keyword Trend Analyzer (Python)

This project is a Python-based remote job scraper that fetches live job listings from RemoteOK, filters them using user-defined keywords, cleans messy HTML descriptions, extracts basic salary information, and stores structured results in a JSON file.

This is not a tutorial-level scraper. It is designed to solve a real problem: filtering relevant remote jobs efficiently.

---

WHAT THIS PROJECT DOES

- Fetches live remote job data from RemoteOK’s public JSON feed
- Takes comma-separated keywords from the user
- Cleans HTML-heavy job descriptions into readable text
- Filters jobs based on keyword presence
- Extracts salary hints using regex when available
- Saves structured job data into job.json
- Displays total scanned jobs vs matched jobs

---

WHY THIS PROJECT IS DIFFERENT

Most beginner scrapers:
- Dump raw HTML
- Don’t validate input
- Don’t clean data
- Aren’t reusable

This project focuses on:
- Input validation
- Data cleaning
- Relevance filtering
- Structured output
- A foundation for trend analysis

The output is usable, not just scraped.

---

REAL PROBLEM IT SOLVES

Instead of scrolling through hundreds of remote job listings:
- You filter jobs by skills you care about
- You get clean descriptions
- You get structured data you can reuse for analysis, dashboards, or automation

---

TECH STACK

- Python
- requests
- BeautifulSoup (bs4)
- JSON
- regex (re)

No frameworks. No shortcuts.

---

HOW TO RUN (ALL STEPS)

1. Clone the repository  
   git clone <repo-url>  
   cd <repo-folder>

2. Install dependencies  
   pip install requests beautifulsoup4

3. Run the script  
   python scraper.py

4. Enter keywords when prompted  
   Example: python, backend, api

---

OUTPUT

A file named job.json is generated containing:
- Job title
- Company name
- Location
- Cleaned job description
- Salary (if detected)
- Job application link

Example structure:
{
  "title": "Backend Developer",
  "company": "Example Corp",
  "location": "Worldwide",
  "Salary": "$80k",
  "link": "https://remoteok.com/..."
}

---

TREND ANALYSIS DIRECTION

Current:
- Keyword-based filtering
- Clean dataset ready for analysis

Planned:
- Keyword frequency tracking
- Salary trend analysis
- CSV export
- CLI arguments
- Time-based job demand tracking

This scraper is intentionally built as a base for data analysis, not just scraping.

---

PROJECT STATUS

Core scraping complete  
Data cleaning implemented  
JSON output structured  
Portfolio-ready  

Next step: move to the next project instead of over-polishing.

---

DISCLAIMER

This project uses RemoteOK’s public job feed and is intended for educational and portfolio purposes only.
