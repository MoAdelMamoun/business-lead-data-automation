# Freelancer.com Portfolio Description

> Copy and paste the text below directly into your Freelancer.com portfolio project
> description field. Adjust the headline category tag to match your chosen skill tags.

---

## Portfolio Project Title

**Google Maps Lead Generation Scraper — Python, Selenium, pandas**

---

## Short Tagline (for project subtitle field)

Automated business lead extractor that turns a keyword + city into a clean,
deduplicated CSV in under 10 minutes.

---

## Full Description (paste into description body)

---

### What I Built

A production-ready Python tool that automatically scrapes Google Maps for local business
leads and delivers a clean, structured CSV ready for sales outreach, CRM import, or
client delivery.

**A single command replaces hours of manual research:**

```
python main.py --query "plumbers" --location "London, UK" --max 100
```

The tool navigates Google Maps, scrolls through all results, opens each business listing,
extracts every available data point, removes duplicates, and writes the output — no
human interaction required.

---

### Data Extracted Per Lead

- Business name
- Phone number
- Website URL
- Full address
- Star rating
- Review count
- Business category
- Google Maps listing URL

---

### Key Features

- **Headless Chrome automation** via Selenium 4 — works on any server or desktop
- **Smart deduplication** using pandas — removes duplicate entries before export
- **Anti-detection hardening** — masks `navigator.webdriver`, disables automation flags,
  uses configurable pause times to mimic human browsing
- **Optional Google Sheets sync** — automatically uploads results to a spreadsheet for
  non-technical clients or team members
- **Environment-based config** — all settings (result limits, pause times, credentials)
  live in a `.env` file; zero hardcoded secrets
- **Rotating log files** — full audit trail of every scrape run
- **Clean CLI interface** — `--query`, `--location`, `--max`, `--output`,
  `--upload-sheets` flags with help text
- **Pytest test suite** — covers deduplication logic and parser resilience

---

### Technologies Used

`Python 3.11` · `Selenium 4` · `webdriver-manager` · `pandas` · `python-dotenv` ·
`gspread` · `google-auth` · `argparse` · `pytest`

---

### Who This Is For

This project demonstrates my ability to build the type of scraping tools commonly
requested by:

- **Lead generation agencies** building prospect lists for clients
- **Sales teams** researching local businesses before outreach campaigns
- **Marketing consultants** compiling competitor or partner directories
- **Startup founders** building initial contact lists without paying for data providers

---

### What I Can Build for You

If you need a custom scraper, data pipeline, or automation tool, I can deliver:

- Targeted scrapers for any Google Maps category and location
- Multi-city batch runs producing a single merged, deduplicated output
- Integration with your existing CRM (HubSpot, Pipedrive, Apollo)
- Email enrichment via Hunter.io or Snov.io
- Scheduled, recurring scrapes delivered to Google Sheets automatically
- Full documentation and clean, maintainable code

**Message me with your target category, location, and required fields — I'll give you
a fixed-price quote within 24 hours.**

---

### Skills Tags (add these to your portfolio project)

`Python` · `Web Scraping` · `Selenium` · `Data Extraction` · `Lead Generation` ·
`Google Maps` · `pandas` · `Automation` · `Google Sheets API` · `CSV`
