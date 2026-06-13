"""In-memory cache helpers for dashboard API payloads."""

from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from typing import Callable


@dataclass(slots=True)
class CacheEntry:
    value: dict[str, object]
    expires_at: datetime

    def is_fresh(self, now: datetime | None = None) -> bool:
        current = now or datetime.now(timezone.utc)
        return current < self.expires_at


class DashboardPayloadCache:
    """Tiny TTL cache to avoid recomputing dashboard analytics for every request."""

    def __init__(self, ttl_seconds: int = 15) -> None:
        if ttl_seconds <= 0:
            raise ValueError("ttl_seconds must be positive")
        self.ttl = timedelta(seconds=ttl_seconds)
        self._entry: CacheEntry | None = None

    def get(self, factory: Callable[[], dict[str, object]]) -> dict[str, object]:
        now = datetime.now(timezone.utc)
        if self._entry and self._entry.is_fresh(now):
            return self._entry.value
        value = factory()
        self._entry = CacheEntry(value=value, expires_at=now + self.ttl)
        return value

    def clear(self) -> None:
        self._entry = None

    @property
    def has_value(self) -> bool:
        return self._entry is not None


def compact_payload(payload: dict[str, object], link_limit: int = 50, keyword_limit: int = 30) -> dict[str, object]:
    compacted = dict(payload)
    if isinstance(compacted.get("links"), list):
        compacted["links"] = compacted["links"][:link_limit]
    if isinstance(compacted.get("keywords"), list):
        compacted["keywords"] = compacted["keywords"][:keyword_limit]
    return compacted


def cache_headers(max_age: int) -> dict[str, str]:
    if max_age < 0:
        raise ValueError("max_age must be non-negative")
    return {"Cache-Control": f"private, max-age={max_age}", "Vary": "Accept"}
