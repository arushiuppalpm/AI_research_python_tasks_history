from taskflow_daily.scraper_models import ScrapedLink, ScrapedPage
from taskflow_daily.scraper_store import ScrapeStore, page_manifest, summarize_pages


def test_scrape_store_round_trips_page(tmp_path):
    store = ScrapeStore(tmp_path)
    page = ScrapedPage(url="https://example.com", title="Demo", text="hello world")
    store.save_page(page)
    assert store.load_page(page.url).title == "Demo"


def test_summarize_pages_counts_words():
    summary = summarize_pages([ScrapedPage(url="https://example.com", title="Demo", text="hello world")])
    assert summary.pages == 1
    assert summary.words == 2


def test_page_manifest_sorts_pages():
    pages = [ScrapedPage(url="https://b.test", title="B", text="two words"), ScrapedPage(url="https://a.test", title="A", text="one")]
    assert [row["url"] for row in page_manifest(pages)] == ["https://a.test", "https://b.test"]


def test_scrape_store_round_trips_page_links(tmp_path):
    store = ScrapeStore(tmp_path)
    link = ScrapedLink(url="https://example.com/about", text="About", source_url="https://example.com")
    page = ScrapedPage(url="https://example.com", title="Demo", text="hello world", links=(link,))
    store.save_page(page)
    loaded = store.load_page(page.url)
    assert loaded.links[0].url == "https://example.com/about"
    assert loaded.links[0].domain == "example.com"
