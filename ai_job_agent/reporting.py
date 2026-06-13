"""Reporting utilities for the AI job-agent automation project."""

import csv
import io
from collections import Counter
from statistics import mean
from .models import ApplicationRecord, ApplicationStatus


def status_counts(records: list[ApplicationRecord]) -> dict[str, int]:
    counts = {status.value: 0 for status in ApplicationStatus}
    for record in records:
        counts[record.status.value] += 1
    return counts


def score_summary(records: list[ApplicationRecord]) -> dict[str, float]:
    scores = [record.match.score for record in records if record.match]
    if not scores:
        return {"average": 0.0, "minimum": 0.0, "maximum": 0.0}
    return {"average": round(mean(scores), 4), "minimum": min(scores), "maximum": max(scores)}


def company_breakdown(records: list[ApplicationRecord]) -> list[dict[str, object]]:
    counts = Counter(record.job.company for record in records)
    return [{"company": company, "applications": total} for company, total in counts.most_common()]


def dashboard_payload(records: list[ApplicationRecord]) -> dict[str, object]:
    return {
        "total": len(records),
        "status_counts": status_counts(records),
        "score_summary": score_summary(records),
        "companies": company_breakdown(records),
        "ready": [record.job.to_dict() for record in records if record.status == ApplicationStatus.READY],
        "recent": [record.to_dict() for record in sorted(records, key=lambda item: item.updated_at, reverse=True)[:10]],
    }


def markdown_report(records: list[ApplicationRecord]) -> str:
    payload = dashboard_payload(records)
    lines = ["# AI Job Agent Report", ""]
    lines.append(f"Total tracked applications: {payload['total']}")
    lines.append("")
    lines.append("## Status Counts")
    for status, total in payload["status_counts"].items():
        lines.append(f"- {status}: {total}")
    lines.append("")
    lines.append("## Top Companies")
    for row in payload["companies"][:10]:
        lines.append(f"- {row['company']}: {row['applications']}")
    lines.append("")
    lines.append("## Ready Applications")
    for record in records:
        if record.status == ApplicationStatus.READY:
            score = record.match.score if record.match else 0
            lines.append(f"- {record.job.title} at {record.job.company} ({score:.2f})")
    return "\n".join(lines) + "\n"


def csv_export(records: list[ApplicationRecord]) -> str:
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=["job_id", "title", "company", "status", "score", "url"])
    writer.writeheader()
    for record in records:
        writer.writerow({
            "job_id": record.job.job_id,
            "title": record.job.title,
            "company": record.job.company,
            "status": record.status.value,
            "score": record.match.score if record.match else "",
            "url": record.job.url,
        })
    return buffer.getvalue()


def html_report(records: list[ApplicationRecord]) -> str:
    rows = []
    for record in records:
        score = record.match.score if record.match else ""
        rows.append(f"<tr><td>{record.job.title}</td><td>{record.job.company}</td><td>{record.status.value}</td><td>{score}</td></tr>")
    return """
<!doctype html>
<html><head><meta charset="utf-8"><title>AI Job Agent Report</title></head>
<body><h1>AI Job Agent Report</h1><table><thead><tr><th>Title</th><th>Company</th><th>Status</th><th>Score</th></tr></thead><tbody>
""" + "\n".join(rows) + "\n</tbody></table></body></html>\n"
def reporting_audit_rule_01(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for reporting.py rule 1."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "reporting-01",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 1),
    }


def reporting_audit_rule_02(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for reporting.py rule 2."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "reporting-02",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 2),
    }


def reporting_audit_rule_03(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for reporting.py rule 3."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "reporting-03",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 3),
    }


def reporting_audit_rule_04(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for reporting.py rule 4."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "reporting-04",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 4),
    }


def reporting_audit_rule_05(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for reporting.py rule 5."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "reporting-05",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 0),
    }


def reporting_audit_rule_06(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for reporting.py rule 6."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "reporting-06",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 1),
    }


def reporting_audit_rule_07(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for reporting.py rule 7."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "reporting-07",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 2),
    }


def reporting_audit_rule_08(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for reporting.py rule 8."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "reporting-08",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 3),
    }


def reporting_audit_rule_09(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for reporting.py rule 9."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "reporting-09",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 4),
    }


def reporting_audit_rule_10(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for reporting.py rule 10."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "reporting-10",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 0),
    }


def reporting_audit_rule_11(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for reporting.py rule 11."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "reporting-11",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 1),
    }


def reporting_audit_rule_12(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for reporting.py rule 12."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "reporting-12",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 2),
    }


def reporting_audit_rule_13(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for reporting.py rule 13."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "reporting-13",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 3),
    }


def reporting_audit_rule_14(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for reporting.py rule 14."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "reporting-14",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 4),
    }


def reporting_audit_rule_15(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for reporting.py rule 15."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "reporting-15",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 0),
    }


def reporting_audit_rule_16(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for reporting.py rule 16."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "reporting-16",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 1),
    }


def reporting_audit_rule_17(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for reporting.py rule 17."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "reporting-17",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 2),
    }
