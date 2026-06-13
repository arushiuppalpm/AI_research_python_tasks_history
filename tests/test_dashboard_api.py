from taskflow_daily.dashboard_api import DashboardAPI
from taskflow_daily.scraper_models import ScrapedPage
from taskflow_daily.scraper_store import ScrapeStore


def test_dashboard_api_searches_cached_pages(tmp_path):
    store = ScrapeStore(tmp_path)
    store.save_page(ScrapedPage("https://example.com", "Demo", "dashboard content"))
    api = DashboardAPI(store)
    assert api.search("dashboard")[0]["title"] == "Demo"


def test_dashboard_api_payload_contains_summary(tmp_path):
    store = ScrapeStore(tmp_path)
    api = DashboardAPI(store)
    assert "summary" in api.payload()
