import logging
from pathlib import Path

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from config import config

logger = logging.getLogger(__name__)


def get_chromedriver_path() -> str:
    """
    Get the real ChromeDriver executable path.

    In some Linux setups, webdriver-manager may return a file named
    THIRD_PARTY_NOTICES.chromedriver instead of the real chromedriver binary.
    This function detects that case and switches to the actual executable.
    """
    driver_path = ChromeDriverManager().install()

    if "THIRD_PARTY_NOTICES" in driver_path:
        driver_path = str(Path(driver_path).parent / "chromedriver")

    driver_file = Path(driver_path)

    if not driver_file.exists():
        raise FileNotFoundError(f"ChromeDriver executable not found: {driver_path}")

    driver_file.chmod(0o755)

    logger.info("Using ChromeDriver: %s", driver_file)
    return str(driver_file)


def build_chrome_options() -> Options:
    """
    Build professional Chrome options for scraping.

    These options:
    - keep the browser stable on Linux
    - set English language preferences
    - reduce basic automation fingerprints
    - allow headless mode from .env config
    """
    options = Options()

    if config.HEADLESS:
        options.add_argument("--headless=new")

    # Stability options for Linux / Ubuntu
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")

    # Browser language / locale settings
    options.add_argument("--lang=en-US")
    options.add_experimental_option(
        "prefs",
        {
            "intl.accept_languages": "en-US,en",
            "profile.default_content_setting_values.notifications": 2,
            "profile.default_content_setting_values.geolocation": 2,
        },
    )

    # Window and user-agent
    options.add_argument(f"--window-size={config.WINDOW_WIDTH},{config.WINDOW_HEIGHT}")
    options.add_argument(f"user-agent={config.USER_AGENT}")

    # Reduce basic automation indicators
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option("useAutomationExtension", False)

    return options


def build_driver() -> webdriver.Chrome:
    """
    Create and return a configured Chrome WebDriver instance.
    """
    driver_path = get_chromedriver_path()
    service = Service(driver_path)
    options = build_chrome_options()

    driver = webdriver.Chrome(service=service, options=options)

    # Reduce navigator.webdriver signal
    driver.execute_cdp_cmd(
        "Page.addScriptToEvaluateOnNewDocument",
        {
            "source": """
                Object.defineProperty(navigator, 'webdriver', {
                    get: () => undefined
                });

                Object.defineProperty(navigator, 'languages', {
                    get: () => ['en-US', 'en']
                });

                Object.defineProperty(navigator, 'language', {
                    get: () => 'en-US'
                });
            """
        },
    )

    driver.set_page_load_timeout(60)
    driver.implicitly_wait(5)

    logger.info("Chrome driver initialized successfully. Headless=%s", config.HEADLESS)
    return driver


def quit_driver(driver: webdriver.Chrome) -> None:
    """
    Safely close the Chrome driver.
    """
    try:
        if driver:
            driver.quit()
            logger.info("Chrome driver closed successfully")
    except Exception as exc:
        logger.warning("Error closing Chrome driver: %s", exc)