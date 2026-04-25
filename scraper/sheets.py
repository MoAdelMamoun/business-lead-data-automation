import logging

import pandas as pd

logger = logging.getLogger(__name__)

try:
    import gspread
    from google.oauth2.service_account import Credentials

    _GSPREAD_AVAILABLE = True
except ImportError:
    _GSPREAD_AVAILABLE = False

_SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive.file",
]


def upload_to_sheets(df: pd.DataFrame, credentials_file: str, spreadsheet_id: str) -> bool:
    """Write df to the first sheet of the given spreadsheet. Returns True on success."""
    if not _GSPREAD_AVAILABLE:
        logger.warning("gspread / google-auth not installed — skipping Sheets upload")
        return False

    try:
        creds = Credentials.from_service_account_file(credentials_file, scopes=_SCOPES)
        client = gspread.authorize(creds)
        sheet = client.open_by_key(spreadsheet_id).sheet1

        sheet.clear()
        rows = [df.columns.tolist()] + df.fillna("").values.tolist()
        sheet.update(rows)

        logger.info("Uploaded %d rows to Google Sheets (id=%s)", len(df), spreadsheet_id)
        return True
    except Exception as exc:
        logger.error("Google Sheets upload failed: %s", exc)
        return False
