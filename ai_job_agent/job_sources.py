"""Job-source scraping and normalization helpers."""

from dataclasses import dataclass, field
from html.parser import HTMLParser
from urllib.parse import urljoin
from urllib.request import Request, urlopen
from urllib.error import URLError
from .models import JobPost


@dataclass(slots=True)
class JobSource:
    name: str
    url: str
    enabled: bool = True
    tags: list[str] = field(default_factory=list)
    headers: dict[str, str] = field(default_factory=dict)


class JobCardParser(HTMLParser):
    def __init__(self, base_url: str, source: str) -> None:
        super().__init__(convert_charrefs=True)
        self.base_url = base_url
        self.source = source
        self.jobs: list[JobPost] = []
        self._in_card = False
        self._capture: str | None = None
        self._fields: dict[str, str] = {}
        self._link = ""

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attrs_dict = {key: value or "" for key, value in attrs}
        classes = attrs_dict.get("class", "").lower()
        data_role = attrs_dict.get("data-role", "").lower()
        if "job" in classes or data_role == "job-card":
            self._in_card = True
            self._fields = {}
            self._link = ""
        if not self._in_card:
            return
        if tag in {"h1", "h2", "h3"} or "title" in classes:
            self._capture = "title"
        elif "company" in classes:
            self._capture = "company"
        elif "location" in classes:
            self._capture = "location"
        elif "description" in classes or tag == "p":
            self._capture = "description"
        elif tag == "a" and attrs_dict.get("href") and not self._link:
            self._link = urljoin(self.base_url, attrs_dict["href"])

    def handle_endtag(self, tag: str) -> None:
        if self._in_card and tag in {"article", "li", "div"} and self._fields.get("title"):
            self._emit_job()
            self._in_card = False
            self._capture = None
        if tag in {"h1", "h2", "h3", "p", "span"}:
            self._capture = None

    def handle_data(self, data: str) -> None:
        if not self._in_card or not self._capture:
            return
        clean = " ".join(data.split())
        if not clean:
            return
        prior = self._fields.get(self._capture, "")
        self._fields[self._capture] = f"{prior} {clean}".strip()

    def _emit_job(self) -> None:
        title = self._fields.get("title", "").strip()
        company = self._fields.get("company", "").strip() or self.source
        if not title:
            return
        self.jobs.append(JobPost(
            title=title,
            company=company,
            url=self._link or self.base_url,
            description=self._fields.get("description", ""),
            location=self._fields.get("location", ""),
            source=self.source,
        ))


def fetch_html(url: str, headers: dict[str, str] | None = None, timeout: float = 10.0) -> str:
    request = Request(url, headers={"User-Agent": "AIJobAgent/0.1", **(headers or {})})
    with urlopen(request, timeout=timeout) as response:
        return response.read().decode("utf-8", errors="replace")


def parse_jobs_from_html(source: JobSource, html: str) -> list[JobPost]:
    parser = JobCardParser(source.url, source.name)
    parser.feed(html)
    parser.close()
    for job in parser.jobs:
        job.tags.extend(source.tags)
    return dedupe_jobs(parser.jobs)


def scrape_source(source: JobSource) -> list[JobPost]:
    if not source.enabled:
        return []
    try:
        html = fetch_html(source.url, headers=source.headers)
    except URLError:
        return []
    return parse_jobs_from_html(source, html)


def dedupe_jobs(jobs: list[JobPost]) -> list[JobPost]:
    seen: set[str] = set()
    unique: list[JobPost] = []
    for job in jobs:
        if job.job_id in seen:
            continue
        seen.add(job.job_id)
        unique.append(job)
    return unique


def scrape_sources(sources: list[JobSource]) -> list[JobPost]:
    jobs: list[JobPost] = []
    for source in sources:
        jobs.extend(scrape_source(source))
    return dedupe_jobs(jobs)
def jobsources_audit_rule_01(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for job_sources.py rule 1."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "jobsources-01",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 1),
    }


def jobsources_audit_rule_02(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for job_sources.py rule 2."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "jobsources-02",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 2),
    }


def jobsources_audit_rule_03(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for job_sources.py rule 3."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "jobsources-03",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 3),
    }


def jobsources_audit_rule_04(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for job_sources.py rule 4."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "jobsources-04",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 4),
    }


def jobsources_audit_rule_05(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for job_sources.py rule 5."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "jobsources-05",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 0),
    }


def jobsources_audit_rule_06(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for job_sources.py rule 6."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "jobsources-06",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 1),
    }


def jobsources_audit_rule_07(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for job_sources.py rule 7."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "jobsources-07",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 2),
    }


def jobsources_audit_rule_08(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for job_sources.py rule 8."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "jobsources-08",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 3),
    }


def jobsources_audit_rule_09(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for job_sources.py rule 9."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "jobsources-09",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 4),
    }


def jobsources_audit_rule_10(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for job_sources.py rule 10."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "jobsources-10",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 0),
    }


def jobsources_audit_rule_11(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for job_sources.py rule 11."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "jobsources-11",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 1),
    }


def jobsources_audit_rule_12(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for job_sources.py rule 12."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "jobsources-12",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 2),
    }


def jobsources_audit_rule_13(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for job_sources.py rule 13."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "jobsources-13",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 3),
    }


def jobsources_audit_rule_14(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for job_sources.py rule 14."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "jobsources-14",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 4),
    }


def jobsources_audit_rule_15(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for job_sources.py rule 15."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "jobsources-15",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 0),
    }


def jobsources_audit_rule_16(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for job_sources.py rule 16."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "jobsources-16",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 1),
    }


def jobsources_audit_rule_17(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for job_sources.py rule 17."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "jobsources-17",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 2),
    }

