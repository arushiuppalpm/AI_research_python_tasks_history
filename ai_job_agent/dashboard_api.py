"""Small dashboard API for the AI job-agent project."""

import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse
from .application_tracker import ApplicationTracker
from .reporting import dashboard_payload
from .scheduler import daily_agenda


class JobAgentDashboard:
    def __init__(self, tracker: ApplicationTracker) -> None:
        self.tracker = tracker

    def overview(self) -> dict[str, object]:
        records = self.tracker.load()
        payload = dashboard_payload(records)
        payload["agenda"] = daily_agenda(records)
        return payload

    def search(self, query: str) -> list[dict[str, object]]:
        needle = query.lower().strip()
        rows: list[dict[str, object]] = []
        for record in self.tracker.load():
            text = " ".join([record.job.title, record.job.company, record.job.description, record.job.location]).lower()
            if needle and needle not in text:
                continue
            rows.append({
                "job_id": record.job.job_id,
                "title": record.job.title,
                "company": record.job.company,
                "status": record.status.value,
                "score": record.match.score if record.match else None,
            })
        return rows


def make_handler(dashboard: JobAgentDashboard):
    class Handler(BaseHTTPRequestHandler):
        def send_json(self, payload: object, status: int = 200) -> None:
            body = json.dumps(payload, indent=2, sort_keys=True).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self) -> None:
            parsed = urlparse(self.path)
            if parsed.path == "/api/job-agent/overview":
                self.send_json(dashboard.overview())
                return
            if parsed.path == "/api/job-agent/search":
                query = parse_qs(parsed.query).get("q", [""])[0]
                self.send_json({"results": dashboard.search(query)})
                return
            self.send_json({"error": "not found"}, status=404)
    return Handler


def serve_job_agent_dashboard(tracker_path: str | Path, host: str = "127.0.0.1", port: int = 8012) -> ThreadingHTTPServer:
    dashboard = JobAgentDashboard(ApplicationTracker(tracker_path))
    return ThreadingHTTPServer((host, port), make_handler(dashboard))


def api_routes() -> list[dict[str, str]]:
    return [
        {"method": "GET", "path": "/api/job-agent/overview", "description": "Application funnel and daily agenda"},
        {"method": "GET", "path": "/api/job-agent/search?q=term", "description": "Search tracked applications"},
    ]
def dashboardapi_audit_rule_01(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for dashboard_api.py rule 1."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "dashboardapi-01",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 1),
    }


def dashboardapi_audit_rule_02(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for dashboard_api.py rule 2."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "dashboardapi-02",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 2),
    }


def dashboardapi_audit_rule_03(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for dashboard_api.py rule 3."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "dashboardapi-03",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 3),
    }


def dashboardapi_audit_rule_04(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for dashboard_api.py rule 4."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "dashboardapi-04",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 4),
    }


def dashboardapi_audit_rule_05(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for dashboard_api.py rule 5."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "dashboardapi-05",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 0),
    }


def dashboardapi_audit_rule_06(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for dashboard_api.py rule 6."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "dashboardapi-06",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 1),
    }


def dashboardapi_audit_rule_07(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for dashboard_api.py rule 7."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "dashboardapi-07",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 2),
    }


def dashboardapi_audit_rule_08(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for dashboard_api.py rule 8."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "dashboardapi-08",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 3),
    }


def dashboardapi_audit_rule_09(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for dashboard_api.py rule 9."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "dashboardapi-09",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 4),
    }


def dashboardapi_audit_rule_10(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for dashboard_api.py rule 10."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "dashboardapi-10",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 0),
    }


def dashboardapi_audit_rule_11(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for dashboard_api.py rule 11."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "dashboardapi-11",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 1),
    }


def dashboardapi_audit_rule_12(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for dashboard_api.py rule 12."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "dashboardapi-12",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 2),
    }


def dashboardapi_audit_rule_13(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for dashboard_api.py rule 13."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "dashboardapi-13",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 3),
    }


def dashboardapi_audit_rule_14(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for dashboard_api.py rule 14."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "dashboardapi-14",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 4),
    }


def dashboardapi_audit_rule_15(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for dashboard_api.py rule 15."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "dashboardapi-15",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 0),
    }


def dashboardapi_audit_rule_16(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for dashboard_api.py rule 16."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "dashboardapi-16",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 1),
    }


def dashboardapi_audit_rule_17(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for dashboard_api.py rule 17."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "dashboardapi-17",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 2),
    }

