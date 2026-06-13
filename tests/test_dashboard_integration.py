import json
from taskflow_daily.dashboard_analytics import content_quality, domain_breakdown, keyword_cloud, link_health_rows
from taskflow_daily.dashboard_api import DashboardAPI
from taskflow_daily.scraper_models import ScrapedLink, ScrapedPage
from taskflow_daily.scraper_store import ScrapeStore, summarize_pages
from taskflow_daily.web_scraper import parse_html


def sample_pages():
    first = ScrapedPage(
        url="https://example.com",
        title="Example Home",
        text="dashboard scraper dashboard reports insights quality content",
        links=(ScrapedLink("https://example.com/about", "About", "https://example.com"), ScrapedLink("https://external.test", "External", "https://example.com")),
    )
    second = ScrapedPage(
        url="https://example.com/about",
        title="About Example",
        text="scraper implementation tests dashboard api charts reports",
        links=(ScrapedLink("https://example.com", "Home", "https://example.com/about"),),
    )
    return [first, second]


def test_domain_breakdown_groups_pages():
    assert domain_breakdown(sample_pages()) == [{"domain": "example.com", "pages": 2}]


def test_link_health_counts_internal_external_links():
    rows = link_health_rows(sample_pages())
    assert rows[0]["external_links"] == 1
    assert rows[0]["internal_links"] == 1


def test_keyword_cloud_merges_terms():
    terms = [item["term"] for item in keyword_cloud(sample_pages(), limit=3)]
    assert "dashboard" in terms
    assert "scraper" in terms


def test_content_quality_tracks_average_words():
    quality = content_quality(sample_pages())
    assert quality["page_count"] == 2
    assert quality["average_words"] > 0


def test_store_summary_is_api_visible(tmp_path):
    store = ScrapeStore(tmp_path)
    pages = sample_pages()
    for page in pages:
        store.save_page(page)
    store.save_summary(summarize_pages(pages))
    payload = DashboardAPI(store).payload()
    assert payload["summary"]["pages"] == 2
    assert payload["quality"]["page_count"] == 2


def test_parser_and_store_create_json_ready_payload(tmp_path):
    page = parse_html("https://example.com", "<title>T</title><p>alpha beta beta</p><a href='/a'>A</a>")
    store = ScrapeStore(tmp_path)
    store.save_page(page)
    payload = DashboardAPI(store).payload()
    json.dumps(payload)
    assert payload["links"][0]["links"] == 1
