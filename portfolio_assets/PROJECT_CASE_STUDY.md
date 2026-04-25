# Case Study: Google Maps Lead Generation Scraper

**Project type:** Python automation / web scraping / data pipeline  
**Timeline:** Solo build  
**Stack:** Python, Selenium, pandas, python-dotenv, Google Sheets API  

---

## Executive Summary

Built a production-grade lead generation tool that automatically extracts structured
business data from Google Maps and delivers clean, deduplicated CSV files ready for
sales outreach or CRM import. The tool reduces what was a multi-hour manual research
task to a 5–10 minute automated run, with zero copy-pasting required.

---

## The Problem

B2B sales teams, marketing agencies, and freelance outreach specialists routinely need
lists of local businesses — plumbers in London, dentists in Manchester, restaurants in
Berlin — along with their phone numbers, websites, and addresses.

The manual process looks like this:

1. Open Google Maps and search the category + city
2. Click each result one by one
3. Copy name, phone, address, website into a spreadsheet
4. Scroll down to load more results, repeat
5. Manually check for duplicates

For 50 leads this takes 1–2 hours. For 500 leads across multiple cities it becomes a
full-day job, or an expensive data purchase from a third-party provider.

---

## The Solution

A Python CLI tool that automates the entire pipeline end-to-end:

```
python main.py --query "plumbers" --location "London, UK" --max 100
```

That single command:

1. Launches a hardened headless Chrome browser
2. Navigates to Google Maps and performs the search
3. Scrolls the results panel to load all listings (up to the configured limit)
4. Harvests each business detail URL
5. Visits each URL and extracts all available fields
6. Deduplicates the dataset on `(name, phone, address)`
7. Writes a clean UTF-8 CSV to `data/output/`
8. Optionally syncs the sheet to Google Sheets

No manual steps. No API fees. No copy-pasting.

---

## Technical Implementation

### Architecture Decisions

**Separation of phases:** The scraper separates URL collection from data extraction.
It first scrolls the results panel and harvests all business detail page URLs, then
visits each URL individually. This makes both phases independently testable and prevents
partial failures from corrupting the result set.

**Selector isolation:** Google Maps changes its CSS class names without notice. All
DOM selectors are isolated to a single file (`scraper/parser.py`). When Google updates
its frontend, only one file needs updating — not every function across the codebase.

**Environment-based configuration:** Every tuneable value (headless mode, scroll speed,
result limit, output directory, Sheets credentials) lives in a `.env` file. No secrets
or magic numbers are hardcoded. The project ships with a documented `.env.example`.

**Graceful optional integration:** The Google Sheets module is structured so its absence
— either missing credentials or missing library — causes a clean warning log, not a
crash. Users who don't need Sheets pay zero setup cost.

### Anti-Detection Measures

Google Maps actively detects and throttles automated browsers. The following measures
are applied:

- `navigator.webdriver` property masked via JavaScript injection
- `enable-automation` Chrome switch excluded
- `useAutomationExtension` disabled
- Realistic user-agent string (configurable)
- Configurable pause times between scrolls and page loads (default: 2s / 1.5s)
- Full browser viewport set to 1920×1080 (matches a real desktop session)

### Deduplication Logic

The same business can appear in results for multiple search variations or locations.
`exporter.py` applies `pandas.DataFrame.drop_duplicates()` on the subset
`["name", "phone", "address"]` before writing the CSV. In practice this removes
5–15% of raw results in multi-city campaigns, preventing wasted outreach.

### Data Quality

Fields are extracted via `find_element` wrapped in a `_safe_text()` helper that
returns `None` on any exception rather than crashing. This means a business with no
website or unlisted phone number produces a clean partial record rather than failing
the entire run.

### Testing

A pytest suite covers:

- Deduplication: exact duplicates removed, uniques preserved, empty input handled,
  cross-column dedup (same key fields, different `maps_url`)
- Parser resilience: all expected keys present when DOM elements are missing,
  all values `None` rather than raising, text trimming applied correctly
- Exporter: empty record set handled gracefully, CSV created and readable

---

## Results

| Metric | Value |
|---|---|
| Leads scraped per run (typical) | 50–120 |
| Time per 100 leads | ~5–10 minutes |
| Manual time equivalent | ~2–3 hours |
| Duplicate reduction (multi-city) | 5–15% of raw results |
| CSV compatibility | Excel, Google Sheets, HubSpot, Pipedrive, Apollo |

---

## Skills Demonstrated

- **Selenium 4** — dynamic page interaction, explicit waits, scroll automation
- **Python packaging** — modular design with a proper `scraper/` package
- **pandas** — DataFrame construction, deduplication, CSV export
- **python-dotenv** — twelve-factor app config, no hardcoded secrets
- **Google Sheets API** — service account auth, `gspread` integration
- **CLI design** — `argparse` with help text, defaults, and meaningful flags
- **Logging** — dual-handler setup (stdout + rotating file), named loggers per module
- **pytest** — unit testing with mocks, edge case coverage
- **Anti-detection** — Chrome options, WebDriver property masking
- **Code organisation** — single-responsibility modules, clear separation of concerns

---

## Potential Extensions (Available on Request)

- Multi-city batch mode (accepts a list of locations, produces one merged CSV)
- Email enrichment via Hunter.io or Snov.io API
- Direct CRM push to HubSpot, Pipedrive, or Apollo
- Proxy rotation support for high-volume campaigns
- Scheduled runs via cron or task scheduler
- Streamlit dashboard for non-technical users
