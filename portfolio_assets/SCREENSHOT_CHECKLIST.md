# Screenshot Checklist for Freelancer.com Portfolio

Use this checklist to capture the screenshots needed to make your portfolio project
visually compelling. Freelancer.com allows up to 5–10 images per project — prioritise
the ones marked **[MUST HAVE]**.

---

## Before You Start

- Set your terminal font size to 14–16pt so text is legible in screenshots
- Use a dark terminal theme (e.g. One Dark, Dracula) — it reads better on portfolio pages
- Crop tightly and remove any personal file paths or usernames
- Annotate with arrows or callout boxes where helpful (use a free tool like Canva or Flameshot)

---

## Screenshot List

### 1. CLI Run in Progress — **[MUST HAVE]**

**What to capture:**  
Run the scraper with `HEADLESS=false` so Chrome is visible, and screenshot the terminal
mid-run showing the log output alongside the browser window.

**Command to run first:**
```bash
# In .env, set HEADLESS=false temporarily
python main.py --query "coffee shops" --location "London, UK" --max 10
```

**What should be visible:**
- Terminal showing timestamped log lines:  
  `[INFO] Loading search: https://www.google.com/maps/...`  
  `[INFO] Collected 10 business URLs`  
  `[DEBUG] [1/10] Scraped: Monmouth Coffee Company`
- Optionally: Chrome browser window open on Google Maps in the background

**Caption:** *"Terminal output during a live scrape run — the tool logs every step for
full transparency and easy debugging."*

---

### 2. CSV Output Open in a Spreadsheet — **[MUST HAVE]**

**What to capture:**  
Open the generated CSV in LibreOffice Calc, Excel, or Google Sheets. Screenshot the
first 10–15 rows with all columns visible.

**What should be visible:**
- Column headers: `name`, `rating`, `review_count`, `category`, `address`, `website`,
  `phone`, `maps_url`
- Several rows of realistic-looking (or sample) business data
- The filename visible in the title bar

**Caption:** *"Clean CSV output with 8 structured fields per lead — ready for direct
import into HubSpot, Pipedrive, Apollo, or any outreach tool."*

---

### 3. Project Folder Structure — **[RECOMMENDED]**

**What to capture:**  
Run `tree` in the terminal and screenshot the output, or show the folder expanded in
VS Code's file explorer panel.

**Command:**
```bash
tree -I '__pycache__|*.pyc|venv|.git' --dirsfirst
```

**What should be visible:**
- Clean module separation: `scraper/`, `data/output/`, `logs/`, `tests/`
- Key files: `main.py`, `config.py`, `exporter.py`, `requirements.txt`

**Caption:** *"Clean, modular project structure — each component has a single
responsibility and is independently testable."*

---

### 4. Pytest Test Suite Passing — **[RECOMMENDED]**

**What to capture:**  
Run the test suite and screenshot the passing output.

**Command:**
```bash
pytest tests/ -v
```

**What should be visible:**
- All tests listed with green `PASSED` status
- Final summary line: e.g. `4 passed in 0.23s`

**Caption:** *"Full pytest suite — deduplication logic and parser resilience tested
against edge cases including empty DataFrames and missing DOM elements."*

---

### 5. Google Sheets Sync — **[NICE TO HAVE]**

**What to capture:**  
If you have Sheets credentials set up, run with `--upload-sheets` and screenshot
the populated spreadsheet in a browser.

**What should be visible:**
- Google Sheets open in Chrome
- Data rows with all columns populated
- Row count visible (e.g. "Showing rows 1–52")

**Caption:** *"Optional Google Sheets sync — results automatically pushed to a shared
spreadsheet for clients or team members who prefer not to handle CSV files."*

---

### 6. Code Snippet — parser.py — **[NICE TO HAVE]**

**What to capture:**  
Open `scraper/parser.py` in VS Code with syntax highlighting and screenshot the full
file (it's short enough to fit in one frame).

**What should be visible:**
- The selector constants at the top (`_SEL_NAME`, `_SEL_PHONE`, etc.)
- The `_safe_text()` helper
- The `parse_business()` function

**Caption:** *"All CSS selectors isolated in one file — when Google Maps updates its
DOM, only this file needs changing."*

---

### 7. Log File Output — **[NICE TO HAVE]**

**What to capture:**  
Open a generated log file from `logs/` in a text editor and screenshot the content.

**What should be visible:**
- Timestamped log lines from a full run
- Mix of INFO and DEBUG entries showing the scraper's progress
- Final "Saved N records" line

**Caption:** *"Rotating log files provide a full audit trail of every run —
useful for debugging and client reporting."*

---

## Upload Order Recommendation

If Freelancer.com lets you set a cover image, use **Screenshot 2 (CSV in spreadsheet)**
— it immediately communicates the business value (clean data) without requiring any
technical knowledge from the viewer.

Suggested order for remaining images:
1. CSV in spreadsheet ← cover image
2. CLI run in progress
3. Pytest suite passing
4. Project folder structure
5. Google Sheets sync (if available)
6. Code snippet (parser.py)
