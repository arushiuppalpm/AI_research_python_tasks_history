"""Local persistence for scraped dashboard pages."""

import json
from pathlib import Path
from .scraper_models import CrawlSummary, ScrapedPage


class ScrapeStore:
    """Persist scraped pages as JSON so dashboards can load quickly."""

    def __init__(self, root: str | Path) -> None:
        self.root = Path(root)
        self.pages_dir = self.root / "pages"
        self.root.mkdir(parents=True, exist_ok=True)
        self.pages_dir.mkdir(parents=True, exist_ok=True)

    def _page_path(self, url: str) -> Path:
        safe = url.replace("://", "_").replace("/", "_").replace("?", "_").replace("&", "_")
        return self.pages_dir / f"{safe}.json"

    def save_page(self, page: ScrapedPage) -> Path:
        path = self._page_path(page.url)
        path.write_text(json.dumps(page.to_dict(), indent=2, sort_keys=True), encoding="utf-8")
        return path

    def load_page(self, url: str) -> ScrapedPage | None:
        path = self._page_path(url)
        if not path.exists():
            return None
        return ScrapedPage.from_dict(json.loads(path.read_text(encoding="utf-8")))

    def list_pages(self) -> list[ScrapedPage]:
        pages: list[ScrapedPage] = []
        for path in sorted(self.pages_dir.glob("*.json")):
            pages.append(ScrapedPage.from_dict(json.loads(path.read_text(encoding="utf-8"))))
        return pages

    def save_summary(self, summary: CrawlSummary) -> Path:
        path = self.root / "summary.json"
        path.write_text(json.dumps(summary.to_dict(), indent=2, sort_keys=True), encoding="utf-8")
        return path

    def load_summary(self) -> dict[str, object]:
        path = self.root / "summary.json"
        return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}

    def clear(self) -> None:
        for path in self.pages_dir.glob("*.json"):
            path.unlink()
        summary = self.root / "summary.json"
        if summary.exists():
            summary.unlink()


def summarize_pages(pages: list[ScrapedPage]) -> CrawlSummary:
    domains = {page.domain for page in pages}
    links = sum(page.link_count for page in pages)
    words = sum(page.word_count for page in pages)
    return CrawlSummary(pages=len(pages), links=links, domains=len(domains), words=words)


def page_manifest(pages: list[ScrapedPage]) -> list[dict[str, object]]:
    return [
        {"url": page.url, "title": page.title, "domain": page.domain, "words": page.word_count, "links": page.link_count}
        for page in sorted(pages, key=lambda item: item.url)
    ]
