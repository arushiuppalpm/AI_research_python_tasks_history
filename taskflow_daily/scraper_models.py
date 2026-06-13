"""Data models for scraped dashboard records."""

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any
from urllib.parse import urlparse


@dataclass(frozen=True, slots=True)
class ScrapedLink:
    """A normalized link discovered on a source page."""

    url: str
    text: str
    source_url: str
    depth: int = 0
    metadata: dict[str, Any] = field(default_factory=dict)

    @property
    def domain(self) -> str:
        return urlparse(self.url).netloc.lower()

    @property
    def is_external(self) -> bool:
        return self.domain != urlparse(self.source_url).netloc.lower()

    def to_dict(self) -> dict[str, Any]:
        return {
            "url": self.url,
            "text": self.text,
            "source_url": self.source_url,
            "depth": self.depth,
            "domain": self.domain,
            "is_external": self.is_external,
            "metadata": dict(self.metadata),
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "ScrapedLink":
        return cls(
            url=data["url"],
            text=data.get("text", ""),
            source_url=data.get("source_url", ""),
            depth=int(data.get("depth", 0)),
            metadata=dict(data.get("metadata", {})),
        )


@dataclass(frozen=True, slots=True)
class ScrapedPage:
    """A single scraped page and its extracted content."""

    url: str
    title: str
    text: str
    links: tuple[ScrapedLink, ...] = ()
    fetched_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    status_code: int = 200
    metadata: dict[str, Any] = field(default_factory=dict)

    @property
    def word_count(self) -> int:
        return len(self.text.split())

    @property
    def link_count(self) -> int:
        return len(self.links)

    @property
    def domain(self) -> str:
        return urlparse(self.url).netloc.lower()

    def to_dict(self) -> dict[str, Any]:
        return {
            "url": self.url,
            "title": self.title,
            "text": self.text,
            "word_count": self.word_count,
            "link_count": self.link_count,
            "domain": self.domain,
            "status_code": self.status_code,
            "fetched_at": self.fetched_at.isoformat(),
            "links": [link.to_dict() for link in self.links],
            "metadata": dict(self.metadata),
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "ScrapedPage":
        fetched_at = data.get("fetched_at")
        links = tuple(ScrapedLink.from_dict(link) for link in data.get("links", []))
        return cls(
            url=data["url"],
            title=data.get("title", ""),
            text=data.get("text", ""),
            links=links,
            fetched_at=datetime.fromisoformat(fetched_at) if fetched_at else datetime.now(timezone.utc),
            status_code=int(data.get("status_code", 200)),
            metadata=dict(data.get("metadata", {})),
        )


@dataclass(frozen=True, slots=True)
class CrawlSummary:
    """Aggregated stats for one crawl run."""

    pages: int
    links: int
    domains: int
    words: int
    generated_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def to_dict(self) -> dict[str, Any]:
        return {
            "pages": self.pages,
            "links": self.links,
            "domains": self.domains,
            "words": self.words,
            "generated_at": self.generated_at.isoformat(),
        }
