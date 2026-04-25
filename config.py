import os
from dataclasses import dataclass, field
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()


@dataclass
class Config:
    HEADLESS: bool = field(default_factory=lambda: os.getenv("HEADLESS", "true").lower() == "true")
    WINDOW_WIDTH: int = field(default_factory=lambda: int(os.getenv("WINDOW_WIDTH", "1920")))
    WINDOW_HEIGHT: int = field(default_factory=lambda: int(os.getenv("WINDOW_HEIGHT", "1080")))
    USER_AGENT: str = field(
        default_factory=lambda: os.getenv(
            "USER_AGENT",
            "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
            "(KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
        )
    )
    MAX_RESULTS: int = field(default_factory=lambda: int(os.getenv("MAX_RESULTS", "100")))
    SCROLL_PAUSE_SEC: float = field(default_factory=lambda: float(os.getenv("SCROLL_PAUSE_SEC", "2.0")))
    CLICK_PAUSE_SEC: float = field(default_factory=lambda: float(os.getenv("CLICK_PAUSE_SEC", "1.5")))
    OUTPUT_DIR: Path = field(default_factory=lambda: Path(os.getenv("OUTPUT_DIR", "data/output")))
    GOOGLE_SHEETS_CREDENTIALS_FILE: str = field(
        default_factory=lambda: os.getenv("GOOGLE_SHEETS_CREDENTIALS_FILE", "")
    )
    GOOGLE_SHEETS_SPREADSHEET_ID: str = field(
        default_factory=lambda: os.getenv("GOOGLE_SHEETS_SPREADSHEET_ID", "")
    )


config = Config()
