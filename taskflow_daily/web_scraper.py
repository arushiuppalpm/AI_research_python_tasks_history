"""HTML parsing and lightweight web scraping utilities."""

from html.parser import HTMLParser
from urllib.parse import urljoin
from .scraper_models import ScrapedLink, ScrapedPage


class DashboardHTMLParser(HTMLParser):
    """Extract title, text, and links from simple HTML pages."""

    def __init__(self, base_url: str) -> None:
        super().__init__(convert_charrefs=True)
        self.base_url = base_url
        self.title_parts: list[str] = []
        self.text_parts: list[str] = []
        self.links: list[ScrapedLink] = []
        self._capture_title = False
        self._pending_href: str | None = None
        self._pending_link_text: list[str] = []
        self._ignored_depth = 0

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attrs_dict = {key: value for key, value in attrs}
        if tag in {"script", "style", "noscript", "svg"}:
            self._ignored_depth += 1
        if tag == "title":
            self._capture_title = True
        if tag == "a" and attrs_dict.get("href"):
            self._pending_href = urljoin(self.base_url, attrs_dict["href"] or "")
            self._pending_link_text = []

    def handle_endtag(self, tag: str) -> None:
        if tag in {"script", "style", "noscript", "svg"} and self._ignored_depth:
            self._ignored_depth -= 1
        if tag == "title":
            self._capture_title = False
        if tag == "a" and self._pending_href:
            label = " ".join(part.strip() for part in self._pending_link_text if part.strip())
            self.links.append(ScrapedLink(url=self._pending_href, text=label, source_url=self.base_url))
            self._pending_href = None
            self._pending_link_text = []

    def handle_data(self, data: str) -> None:
        cleaned = " ".join(data.split())
        if not cleaned or self._ignored_depth:
            return
        if self._capture_title:
            self.title_parts.append(cleaned)
        elif self._pending_href:
            self._pending_link_text.append(cleaned)
        else:
            self.text_parts.append(cleaned)

    def page(self, status_code: int = 200) -> ScrapedPage:
        title = " ".join(self.title_parts).strip()
        text = " ".join(self.text_parts).strip()
        return ScrapedPage(
            url=self.base_url,
            title=title or self.base_url,
            text=text,
            links=tuple(self.links),
            status_code=status_code,
        )


def parse_html(url: str, html: str, status_code: int = 200) -> ScrapedPage:
    parser = DashboardHTMLParser(url)
    parser.feed(html)
    parser.close()
    return parser.page(status_code=status_code)


def extract_keywords(text: str, limit: int = 12) -> list[tuple[str, int]]:
    stopwords = {"the", "and", "for", "with", "that", "this", "from", "are", "was", "were", "has", "have"}
    counts: dict[str, int] = {}
    for token in text.lower().split():
        cleaned = "".join(char for char in token if char.isalnum())
        if len(cleaned) < 3 or cleaned in stopwords:
            continue
        counts[cleaned] = counts.get(cleaned, 0) + 1
    return sorted(counts.items(), key=lambda item: (-item[1], item[0]))[:limit]
