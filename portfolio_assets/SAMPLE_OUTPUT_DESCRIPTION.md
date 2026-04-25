# Sample Output Description

This document describes the structure and content of the scraper's output.
Use it to explain deliverables to clients, or as the basis for a portfolio
caption alongside a screenshot of the CSV.

> Note: The sample rows below use illustrative data. Do not include real scraped
> business data in your portfolio — use this fabricated sample or your own test data.

---

## Output File Format

- **Format:** CSV (comma-separated values)
- **Encoding:** UTF-8 with BOM (`utf-8-sig`) — opens correctly in Excel without
  garbled special characters (accented names, non-English addresses)
- **Filename pattern:** `{query}_{location}_{YYYYMMDD_HHMMSS}.csv`  
  Example: `plumbers_london_uk_20260424_143012.csv`
- **Location:** `data/output/` (relative to project root)

---

## Columns

| # | Column | Type | Description |
|---|---|---|---|
| 1 | `name` | string | Trading name as displayed on Google Maps |
| 2 | `rating` | float | Star rating (1.0–5.0), or blank if not rated |
| 3 | `review_count` | integer | Total number of Google reviews |
| 4 | `category` | string | Primary business category (e.g. "Plumber", "Dentist") |
| 5 | `address` | string | Full formatted address |
| 6 | `website` | string | Website domain or URL, or blank if not listed |
| 7 | `phone` | string | Phone number as formatted by the business |
| 8 | `maps_url` | string | Full Google Maps listing URL for reference |

---

## Sample Output Table

```
name,rating,review_count,category,address,website,phone,maps_url
Aqua Fix Plumbing Ltd,4.8,312,Plumber,"14 Borough High St, London SE1 1JX",aquafixplumbing.co.uk,020 7946 0312,https://www.google.com/maps/place/Aqua+Fix+Plumbing+Ltd/...
City Drain Solutions,4.5,87,Plumber,"6 Cannon Street, London EC4M 5TA",citydrains.co.uk,020 7946 0087,https://www.google.com/maps/place/City+Drain+Solutions/...
Metro Emergency Plumbers,4.9,541,Emergency Plumber,"Unit 3, 88 Upper Thames St, London EC4R 3TD",metroplumbers.com,0800 123 4567,https://www.google.com/maps/place/Metro+Emergency+Plumbers/...
Thames Heating & Plumbing,4.3,29,Plumber,"22 Tooley Street, London SE1 2TU",,020 7946 0029,https://www.google.com/maps/place/Thames+Heating+Plumbing/...
London Pipe Specialists,4.7,198,Plumber,"9 Bermondsey Street, London SE1 3XF",londonpipe.co.uk,020 7946 0198,https://www.google.com/maps/place/London+Pipe+Specialists/...
```

*(Fabricated sample data for illustration purposes)*

---

## What "Clean" Means Here

**Blank fields are intentional — not errors.**  
Some businesses list on Google Maps without a website (row 4 above) or without a phone
number. The scraper records `None` for missing fields rather than failing or fabricating
data. This keeps the dataset honest and avoids bad contact attempts.

**Deduplication is applied before export.**  
If the same business appears under two slightly different search queries, it is
deduplicated on `(name, phone, address)` and appears only once in the final CSV. Row
count in the exported file reflects unique leads, not raw scrape results.

**Encoding is client-ready.**  
UTF-8 with BOM means a client on Windows can double-click the CSV and open it in Excel
without needing to import it manually or fix character encoding. Businesses with accented
names (e.g. French, German, Spanish cities) render correctly.

---

## How Clients Use This Data

### Sales outreach
Import directly into a CRM (HubSpot, Pipedrive, Apollo) using the built-in CSV import.
Map `name` → Company Name, `phone` → Phone, `website` → Website, `address` → Address.

### Email campaigns
Use the `website` column with an email enrichment tool (Hunter.io, Snov.io) to find
contact email addresses before running a cold email campaign.

### Google Sheets collaboration
Run with `--upload-sheets` to push results directly to a shared Google Sheet, giving
the whole team access without anyone needing to handle files.

### Market research
Filter by `category` and `rating` to identify the top-rated businesses in a niche,
or sort by `review_count` to find the most established players.

### Directory building
Use as a foundation for a local business directory — each row includes the Maps URL
for verification, the category for filtering, and all contact details for the listing.

---

## File Size Reference

| Leads | Approx. file size |
|---|---|
| 50 | ~15 KB |
| 100 | ~30 KB |
| 500 | ~150 KB |

All sizes are well within email attachment limits and CRM import file size caps.
