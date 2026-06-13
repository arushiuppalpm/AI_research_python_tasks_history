from taskflow_daily.dashboard_analytics import dashboard_payload, trend_points
from taskflow_daily.scraper_models import ScrapedLink, ScrapedPage


def test_dashboard_payload_contains_quality_sections():
    link = ScrapedLink("https://example.com/a", "A", "https://example.com")
    page = ScrapedPage("https://example.com", "Demo", "dashboard scraper dashboard", (link,))
    payload = dashboard_payload([page])
    assert payload["quality"]["page_count"] == 1
    assert payload["keywords"][0]["term"] == "dashboard"


def test_trend_points_group_by_fetch_date():
    page = ScrapedPage("https://example.com", "Demo", "text")
    assert trend_points([page])[0]["pages"] == 1
