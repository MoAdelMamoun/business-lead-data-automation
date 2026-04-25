import logging
from typing import Optional

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver

logger = logging.getLogger(__name__)

# Selectors isolated here so DOM changes only require edits in one place.
_SEL_NAME = "h1.DUwDvf"
_SEL_RATING = "div.F7nice > span[aria-hidden='true']"
_SEL_REVIEW_COUNT = "div.F7nice > span > span[aria-label]"
_SEL_CATEGORY = "button.DkEaL"
_SEL_ADDRESS = "[data-item-id='address'] .Io6YTe"
_SEL_WEBSITE = "[data-item-id='authority'] .Io6YTe"
_SEL_PHONE = "[data-item-id*='phone'] .Io6YTe"


def _safe_text(driver: WebDriver, css: str) -> Optional[str]:
    try:
        el = driver.find_element(By.CSS_SELECTOR, css)
        return el.text.strip() or None
    except Exception:
        return None


def _parse_review_count(driver: WebDriver) -> Optional[str]:
    try:
        el = driver.find_element(By.CSS_SELECTOR, _SEL_REVIEW_COUNT)
        label = el.get_attribute("aria-label") or ""
        # aria-label is e.g. "1,234 reviews" — extract the number only
        return label.split()[0].replace(",", "") if label else None
    except Exception:
        return None


def parse_business(driver: WebDriver) -> dict:
    """Extract all available fields from the currently open business detail panel."""
    return {
        "name": _safe_text(driver, _SEL_NAME),
        "rating": _safe_text(driver, _SEL_RATING),
        "review_count": _parse_review_count(driver),
        "category": _safe_text(driver, _SEL_CATEGORY),
        "address": _safe_text(driver, _SEL_ADDRESS),
        "website": _safe_text(driver, _SEL_WEBSITE),
        "phone": _safe_text(driver, _SEL_PHONE),
    }
