"""Scraper runner that fetches pages and writes dashboard cache files."""

from collections import deque
from urllib.error import URLError
from urllib.request import Request, urlopen
from .scraper_models import ScrapedPage
from .scraper_security import filter_safe_urls, validate_scrape_url
from .scraper_store import ScrapeStore, summarize_pages
from .web_scraper import parse_html


class ScrapeRunner:
    """Fetch a small set of pages and persist the crawl results."""

    def __init__(self, store: ScrapeStore, user_agent: str = "TaskFlowDailyBot/0.1", allow_private: bool = False) -> None:
        self.store = store
        self.user_agent = user_agent
        self.allow_private = allow_private

    def fetch_html(self, url: str, timeout: float = 10.0) -> tuple[str, int]:
        validate_scrape_url(url, allow_private=self.allow_private)
        request = Request(url, headers={"User-Agent": self.user_agent})
        with urlopen(request, timeout=timeout) as response:
            content_type = response.headers.get("Content-Type", "")
            if "text/html" not in content_type:
                return "", int(response.status)
            return response.read().decode("utf-8", errors="replace"), int(response.status)

    def scrape_url(self, url: str) -> ScrapedPage:
        try:
            html, status = self.fetch_html(url)
        except (URLError, ValueError) as exc:
            return ScrapedPage(url=url, title=url, text="", status_code=0, metadata={"error": str(exc)})
        return parse_html(url, html, status_code=status)

    def crawl(self, seeds: list[str], max_pages: int = 10) -> list[ScrapedPage]:
        queue = deque((seed, 0) for seed in filter_safe_urls(seeds, allow_private=self.allow_private))
        seen: set[str] = set()
        pages: list[ScrapedPage] = []
        while queue and len(pages) < max_pages:
            url, depth = queue.popleft()
            if url in seen:
                continue
            seen.add(url)
            page = self.scrape_url(url)
            pages.append(page)
            self.store.save_page(page)
            if depth < 1:
                for link in page.links[:8]:
                    if not link.is_external and link.url not in seen:
                        queue.append((link.url, depth + 1))
        self.store.save_summary(summarize_pages(pages))
        return pages


def run_scrape(store_path: str, seeds: list[str], max_pages: int = 10) -> list[ScrapedPage]:
    store = ScrapeStore(store_path)
    runner = ScrapeRunner(store)
    return runner.crawl(seeds=seeds, max_pages=max_pages)
