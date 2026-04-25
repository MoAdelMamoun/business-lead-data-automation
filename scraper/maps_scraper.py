import logging
import time
import urllib.parse
from typing import Generator

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config import config
from scraper.parser import parse_business

logger = logging.getLogger(__name__)

_BASE_URL = "https://www.google.com/maps/search/"
_SEL_RESULTS_PANEL = "div[role='feed']"
_SEL_BUSINESS_LINKS = "a.hfpxzc"
_SEL_END_OF_LIST = "span.HlvSq"
_SEL_DETAIL_LOADED = "h1.DUwDvf"
_MAX_SCROLL_ATTEMPTS = 35


def scrape(query: str, location: str) -> Generator[dict, None, None]:
    """Yield one business dict per result for the given query and location."""
    from scraper.browser import build_driver, quit_driver

    driver = build_driver()

    try:
        search_url = _build_search_url(query, location)
        logger.info("Loading search: %s", search_url)
        driver.get(search_url)

        _accept_cookies(driver)

        business_urls = _collect_business_urls(driver)
        logger.info("Collected %d business URLs", len(business_urls))

        for i, url in enumerate(business_urls, 1):
            data = _scrape_detail(driver, url, i, len(business_urls))
            if data:
                yield data

    finally:
        quit_driver(driver)


def _build_search_url(query: str, location: str) -> str:
    """
    Build a Google Maps search URL with English language parameters.

    hl=en asks Google to return the interface in English.
    gl=us gives Google a US regional preference, which usually reduces local-language labels.
    """
    search_term = urllib.parse.quote_plus(f"{query} {location}")

    params = urllib.parse.urlencode(
        {
            "hl": "en",
            "gl": "us",
            "entry": "ttu",
        }
    )

    return f"{_BASE_URL}{search_term}?{params}"


def _accept_cookies(driver: WebDriver) -> None:
    """
    Accept Google cookie consent when it appears.

    The banner text can vary by region, so this checks common English labels.
    """
    possible_buttons = [
        "//button[contains(., 'Accept all')]",
        "//button[contains(., 'I agree')]",
        "//button[contains(., 'Accept')]",
        "//button[contains(., 'Reject all')]",
    ]

    for xpath in possible_buttons:
        try:
            btn = WebDriverWait(driver, 3).until(
                EC.element_to_be_clickable((By.XPATH, xpath))
            )
            btn.click()
            logger.debug("Cookie consent handled with button: %s", xpath)
            return
        except Exception:
            continue


def _collect_business_urls(driver: WebDriver) -> list[str]:
    """Scroll the results panel and harvest all unique business detail URLs."""
    try:
        WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, _SEL_RESULTS_PANEL))
        )
    except Exception:
        logger.error("Results panel not found — Google Maps DOM may have changed")
        return []

    seen: set[str] = set()
    urls: list[str] = []

    for attempt in range(_MAX_SCROLL_ATTEMPTS):
        anchors = driver.find_elements(By.CSS_SELECTOR, _SEL_BUSINESS_LINKS)

        for anchor in anchors:
            href = anchor.get_attribute("href") or ""
            if href and href not in seen:
                seen.add(href)
                urls.append(href)

        logger.debug("Scroll %d — %d URLs so far", attempt + 1, len(urls))

        if len(urls) >= config.MAX_RESULTS or _end_of_list(driver):
            break

        try:
            panel = driver.find_element(By.CSS_SELECTOR, _SEL_RESULTS_PANEL)
            driver.execute_script("arguments[0].scrollBy(0, 3000);", panel)
        except Exception as exc:
            logger.warning("Could not scroll results panel: %s", exc)
            break

        time.sleep(config.SCROLL_PAUSE_SEC)

    return urls[: config.MAX_RESULTS]


def _scrape_detail(driver: WebDriver, url: str, index: int, total: int) -> dict | None:
    try:
        driver.get(_force_english_url(url))

        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, _SEL_DETAIL_LOADED))
        )

        data = parse_business(driver)
        data["maps_url"] = driver.current_url

        if data.get("name"):
            logger.debug("[%d/%d] Scraped: %s", index, total, data["name"])
            return data

    except Exception as exc:
        logger.warning("[%d/%d] Failed to scrape %s: %s", index, total, url, exc)

    return None


def _force_english_url(url: str) -> str:
    """Add English language parameters to a Google Maps detail URL."""
    separator = "&" if "?" in url else "?"
    return f"{url}{separator}hl=en&gl=us"


def _end_of_list(driver: WebDriver) -> bool:
    return bool(driver.find_elements(By.CSS_SELECTOR, _SEL_END_OF_LIST))