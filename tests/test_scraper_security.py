import pytest
from taskflow_daily.scraper_security import filter_safe_urls, validate_scrape_url


def test_validate_scrape_url_rejects_relative_urls():
    with pytest.raises(ValueError):
        validate_scrape_url("/relative")


def test_validate_scrape_url_rejects_private_hosts():
    with pytest.raises(ValueError):
        validate_scrape_url("http://127.0.0.1:8000")


def test_filter_safe_urls_keeps_public_http_targets():
    assert filter_safe_urls(["https://example.com", "ftp://example.com"]) == ["https://example.com"]
