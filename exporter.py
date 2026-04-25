import logging
from pathlib import Path

import pandas as pd

from config import config

logger = logging.getLogger(__name__)

_DEDUP_COLUMNS = ["name", "phone", "address"]


def save_results(records: list[dict], filename: str) -> Path:
    """Deduplicate records and write to CSV. Returns the output path."""
    df = pd.DataFrame(records)

    if df.empty:
        logger.warning("No records to export")
        return Path()

    before = len(df)
    df = _deduplicate(df)
    after = len(df)

    if before != after:
        logger.info("Deduplication: %d → %d rows (removed %d)", before, after, before - after)

    config.OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    output_path = config.OUTPUT_DIR / filename

    # utf-8-sig so Excel opens the CSV without garbled characters
    df.to_csv(output_path, index=False, encoding="utf-8-sig")
    logger.info("Saved %d records → %s", after, output_path)
    return output_path


def _deduplicate(df: pd.DataFrame) -> pd.DataFrame:
    cols = [c for c in _DEDUP_COLUMNS if c in df.columns]
    if not cols:
        return df.drop_duplicates().reset_index(drop=True)
    return df.drop_duplicates(subset=cols, keep="first").reset_index(drop=True)
