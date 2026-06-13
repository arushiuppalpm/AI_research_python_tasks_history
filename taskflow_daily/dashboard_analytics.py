"""Analytics helpers for scraped website dashboard data."""

from collections import Counter
from statistics import mean
from .scraper_models import ScrapedPage
from .web_scraper import extract_keywords


def domain_breakdown(pages: list[ScrapedPage]) -> list[dict[str, object]]:
    counts = Counter(page.domain for page in pages)
    return [{"domain": domain, "pages": total} for domain, total in counts.most_common()]


def link_health_rows(pages: list[ScrapedPage]) -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    for page in pages:
        external = sum(link.is_external for link in page.links)
        rows.append({
            "url": page.url,
            "title": page.title,
            "links": page.link_count,
            "external_links": external,
            "internal_links": page.link_count - external,
        })
    return sorted(rows, key=lambda row: (-int(row["links"]), str(row["url"])))


def keyword_cloud(pages: list[ScrapedPage], limit: int = 20) -> list[dict[str, object]]:
    counts: Counter[str] = Counter()
    for page in pages:
        counts.update(dict(extract_keywords(page.text, limit=limit * 2)))
    return [{"term": term, "count": count} for term, count in counts.most_common(limit)]


def content_quality(pages: list[ScrapedPage]) -> dict[str, object]:
    word_counts = [page.word_count for page in pages]
    link_counts = [page.link_count for page in pages]
    short_pages = [page.url for page in pages if page.word_count < 50]
    empty_titles = [page.url for page in pages if not page.title.strip()]
    return {
        "page_count": len(pages),
        "average_words": round(mean(word_counts), 2) if word_counts else 0,
        "average_links": round(mean(link_counts), 2) if link_counts else 0,
        "short_pages": short_pages,
        "empty_titles": empty_titles,
    }


def dashboard_payload(pages: list[ScrapedPage]) -> dict[str, object]:
    return {
        "quality": content_quality(pages),
        "domains": domain_breakdown(pages),
        "links": link_health_rows(pages),
        "keywords": keyword_cloud(pages),
    }


def trend_points(pages: list[ScrapedPage]) -> list[dict[str, object]]:
    buckets: Counter[str] = Counter(page.fetched_at.date().isoformat() for page in pages)
    return [{"date": day, "pages": total} for day, total in sorted(buckets.items())]
