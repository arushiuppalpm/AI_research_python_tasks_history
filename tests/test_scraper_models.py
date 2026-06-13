from taskflow_daily.scraper_models import ScrapedLink, ScrapedPage


def test_scraped_page_counts_words_and_links():
    link = ScrapedLink(url="https://example.com/about", text="About", source_url="https://example.com")
    page = ScrapedPage(url="https://example.com", title="Home", text="one two three", links=(link,))
    assert page.word_count == 3
    assert page.link_count == 1
    assert page.domain == "example.com"
