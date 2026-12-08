# LinkedIn Jobs Collecting (`LinkedIn_Jobs_Collecting`)

A Python web scraping pipeline built with `requests`, `BeautifulSoup`, and `pandas` to collect public job postings from **LinkedIn** across target MENA markets (**Egypt** and **Saudi Arabia**) for technical roles (`Data Analyst`, `Ai Developer`, and `Odoo Developer`) and export deduplicated datasets to CSV.

---

## Features

- **Country-Targeted Scraping:** Dedicated scripts configured with specific country names and LinkedIn `geoId` parameters (`Linkedin_Egypt_jobs.py` and `Linkedin_Saudi Arabia_jobs.py`).
- **Role-Based Queries:** Iterates through target roles (`Data Analyst`, `Ai Developer`, `Odoo Developer`), URL-encoding search keywords for LinkedIn's public job search endpoint.
- **Structured Card Parsing:** Extracts 8 attributes from each `job-search-card` element, including company profile URLs, locations, relative publish times, and direct job links.
- **Incremental CSV Deduplication:** Compares newly scraped postings against existing CSV records using the `link` column so only new, unseen job listings are appended (`utf-8-sig` encoded for clean Arabic/English display in Excel).

---

## Repository Structure

```text
LinkedIn_Jobs_Collecting/
├── Linkedin_Egypt_jobs.py          # Scraper targeting LinkedIn job postings in Egypt (geoId: 106155005)
└── Linkedin_Saudi Arabia_jobs.py   # Scraper targeting LinkedIn job postings in Saudi Arabia
