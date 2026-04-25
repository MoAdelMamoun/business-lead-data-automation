import pandas as pd
import pytest
from unittest.mock import MagicMock

from exporter import _deduplicate, save_results
from scraper.parser import parse_business


class TestDeduplicate:
    def test_removes_exact_duplicates(self):
        df = pd.DataFrame([
            {"name": "Acme Plumbing", "phone": "01234 567890", "address": "1 Main St"},
            {"name": "Acme Plumbing", "phone": "01234 567890", "address": "1 Main St"},
            {"name": "Bob's Drains",  "phone": "09876 543210", "address": "2 High St"},
        ])
        result = _deduplicate(df)
        assert len(result) == 2

    def test_keeps_all_unique(self):
        df = pd.DataFrame([
            {"name": "A", "phone": "111", "address": "X"},
            {"name": "B", "phone": "222", "address": "Y"},
        ])
        assert len(_deduplicate(df)) == 2

    def test_empty_dataframe(self):
        assert _deduplicate(pd.DataFrame()).empty

    def test_dedup_on_subset_ignores_other_columns(self):
        # Same name/phone/address but different maps_url — should still dedup
        df = pd.DataFrame([
            {"name": "Acme", "phone": "111", "address": "X", "maps_url": "http://a"},
            {"name": "Acme", "phone": "111", "address": "X", "maps_url": "http://b"},
        ])
        assert len(_deduplicate(df)) == 1


class TestParseBusiness:
    def _driver_with_no_elements(self):
        mock = MagicMock()
        mock.find_element.side_effect = Exception("no element")
        return mock

    def test_returns_all_expected_keys(self):
        result = parse_business(self._driver_with_no_elements())
        assert set(result.keys()) == {"name", "rating", "review_count", "category", "address", "website", "phone"}

    def test_all_none_when_elements_missing(self):
        result = parse_business(self._driver_with_no_elements())
        assert all(v is None for v in result.values())

    def test_name_extracted_from_element(self):
        mock = MagicMock()
        name_el = MagicMock()
        name_el.text = "  Joe's Plumbing  "

        def find_element(by, selector):
            if selector == "h1.DUwDvf":
                return name_el
            raise Exception("not found")

        mock.find_element.side_effect = find_element
        result = parse_business(mock)
        assert result["name"] == "Joe's Plumbing"


class TestSaveResults:
    def test_returns_empty_path_for_empty_records(self, tmp_path):
        from config import config
        config.OUTPUT_DIR = tmp_path
        result = save_results([], "test.csv")
        assert str(result) == "."

    def test_creates_csv(self, tmp_path):
        from config import config
        config.OUTPUT_DIR = tmp_path
        records = [{"name": "Acme", "phone": "111", "address": "X"}]
        path = save_results(records, "out.csv")
        assert path.exists()
        df = pd.read_csv(path)
        assert len(df) == 1
        assert df.iloc[0]["name"] == "Acme"
