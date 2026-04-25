import argparse
import logging
import sys
from datetime import datetime
from pathlib import Path

from config import config
from exporter import save_results
from scraper import scrape


def _setup_logging() -> None:
    Path("logs").mkdir(exist_ok=True)
    log_file = f"logs/scraper_{datetime.now():%Y%m%d_%H%M%S}.log"
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(name)s — %(message)s",
        handlers=[
            logging.StreamHandler(sys.stdout),
            logging.FileHandler(log_file, encoding="utf-8"),
        ],
    )


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Scrape business leads from Google Maps",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "Examples:\n"
            "  python main.py --query 'plumbers' --location 'London, UK'\n"
            "  python main.py --query 'dentists' --location 'New York, NY' --max 50\n"
            "  python main.py --query 'gyms' --location 'Berlin' --upload-sheets\n"
        ),
    )
    parser.add_argument("--query", required=True, help="Business type to search (e.g. 'plumbers')")
    parser.add_argument("--location", required=True, help="City or region (e.g. 'London, UK')")
    parser.add_argument(
        "--max",
        type=int,
        default=config.MAX_RESULTS,
        help=f"Maximum results to collect (default: {config.MAX_RESULTS})",
    )
    parser.add_argument(
        "--output",
        default=None,
        help="Output CSV filename (default: auto-generated from query + timestamp)",
    )
    parser.add_argument(
        "--upload-sheets",
        action="store_true",
        help="Sync results to Google Sheets after export (requires .env credentials)",
    )
    return parser.parse_args()


def _default_filename(query: str, location: str) -> str:
    def sanitise(s: str) -> str:
        return s.lower().replace(" ", "_").replace(",", "").replace("/", "-")

    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    return f"{sanitise(query)}_{sanitise(location)}_{ts}.csv"


def _sheets_upload(csv_path: Path) -> None:
    if not (config.GOOGLE_SHEETS_CREDENTIALS_FILE and config.GOOGLE_SHEETS_SPREADSHEET_ID):
        logging.getLogger(__name__).warning(
            "GOOGLE_SHEETS_CREDENTIALS_FILE or GOOGLE_SHEETS_SPREADSHEET_ID not set — skipping"
        )
        return

    import pandas as pd
    from scraper.sheets import upload_to_sheets

    df = pd.read_csv(csv_path)
    upload_to_sheets(df, config.GOOGLE_SHEETS_CREDENTIALS_FILE, config.GOOGLE_SHEETS_SPREADSHEET_ID)


def main() -> None:
    _setup_logging()
    logger = logging.getLogger(__name__)

    args = _parse_args()
    config.MAX_RESULTS = args.max

    logger.info(
        "Starting scrape — query='%s'  location='%s'  max=%d",
        args.query,
        args.location,
        args.max,
    )

    records = list(scrape(args.query, args.location))

    if not records:
        logger.error("No results found. Check your query and location, then try again.")
        sys.exit(1)

    filename = args.output or _default_filename(args.query, args.location)
    output_path = save_results(records, filename)

    if args.upload_sheets:
        _sheets_upload(output_path)

    logger.info("Finished. Output: %s", output_path)


if __name__ == "__main__":
    main()
