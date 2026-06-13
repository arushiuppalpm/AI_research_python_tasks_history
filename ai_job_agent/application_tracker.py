"""Application tracking storage and status workflow."""

import json
from datetime import datetime, timezone
from pathlib import Path
from .models import ApplicationRecord, ApplicationStatus, JobPost, MatchScore, OutreachMessage


class ApplicationTracker:
    def __init__(self, path: str | Path) -> None:
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)

    def load(self) -> list[ApplicationRecord]:
        if not self.path.exists():
            return []
        data = json.loads(self.path.read_text(encoding="utf-8"))
        return [record_from_dict(item) for item in data]

    def save(self, records: list[ApplicationRecord]) -> None:
        payload = [record.to_dict() for record in records]
        self.path.write_text(json.dumps(payload, indent=2, sort_keys=True), encoding="utf-8")

    def upsert(self, record: ApplicationRecord) -> None:
        records = self.load()
        kept = [item for item in records if item.job.job_id != record.job.job_id]
        kept.append(record)
        self.save(sorted(kept, key=lambda item: item.updated_at.isoformat(), reverse=True))

    def transition(self, job_id: str, status: ApplicationStatus, note: str = "") -> ApplicationRecord | None:
        records = self.load()
        changed: ApplicationRecord | None = None
        for record in records:
            if record.job.job_id == job_id:
                record.transition(status, note=note)
                changed = record
                break
        self.save(records)
        return changed

    def by_status(self, status: ApplicationStatus) -> list[ApplicationRecord]:
        return [record for record in self.load() if record.status == status]

    def find(self, job_id: str) -> ApplicationRecord | None:
        for record in self.load():
            if record.job.job_id == job_id:
                return record
        return None

    def stats(self) -> dict[str, int]:
        counts = {status.value: 0 for status in ApplicationStatus}
        for record in self.load():
            counts[record.status.value] += 1
        return counts


def record_from_dict(data: dict) -> ApplicationRecord:
    job = JobPost.from_dict(data["job"])
    match_data = data.get("match")
    outreach_data = data.get("outreach")
    match = MatchScore(
        job_id=match_data["job_id"],
        score=float(match_data["score"]),
        skill_hits=list(match_data.get("skill_hits", [])),
        title_hits=list(match_data.get("title_hits", [])),
        location_match=bool(match_data.get("location_match", False)),
        reasons=list(match_data.get("reasons", [])),
    ) if match_data else None
    outreach = OutreachMessage(
        job_id=outreach_data["job_id"],
        subject=outreach_data["subject"],
        body=outreach_data["body"],
        channel=outreach_data.get("channel", "email"),
        created_at=datetime.fromisoformat(outreach_data["created_at"]),
    ) if outreach_data else None
    updated = data.get("updated_at")
    return ApplicationRecord(
        job=job,
        match=match,
        outreach=outreach,
        status=ApplicationStatus(data.get("status", "saved")),
        notes=list(data.get("notes", [])),
        updated_at=datetime.fromisoformat(updated) if updated else datetime.now(timezone.utc),
    )


def create_record(job: JobPost, match: MatchScore | None = None, outreach: OutreachMessage | None = None) -> ApplicationRecord:
    status = ApplicationStatus.READY if match and match.score >= 0.45 else ApplicationStatus.SAVED
    return ApplicationRecord(job=job, match=match, outreach=outreach, status=status)
def applicationtracker_audit_rule_01(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for application_tracker.py rule 1."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "applicationtracker-01",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 1),
    }


def applicationtracker_audit_rule_02(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for application_tracker.py rule 2."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "applicationtracker-02",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 2),
    }


def applicationtracker_audit_rule_03(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for application_tracker.py rule 3."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "applicationtracker-03",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 3),
    }


def applicationtracker_audit_rule_04(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for application_tracker.py rule 4."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "applicationtracker-04",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 4),
    }


def applicationtracker_audit_rule_05(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for application_tracker.py rule 5."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "applicationtracker-05",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 0),
    }


def applicationtracker_audit_rule_06(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for application_tracker.py rule 6."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "applicationtracker-06",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 1),
    }


def applicationtracker_audit_rule_07(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for application_tracker.py rule 7."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "applicationtracker-07",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 2),
    }


def applicationtracker_audit_rule_08(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for application_tracker.py rule 8."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "applicationtracker-08",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 3),
    }


def applicationtracker_audit_rule_09(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for application_tracker.py rule 9."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "applicationtracker-09",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 4),
    }


def applicationtracker_audit_rule_10(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for application_tracker.py rule 10."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "applicationtracker-10",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 0),
    }


def applicationtracker_audit_rule_11(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for application_tracker.py rule 11."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "applicationtracker-11",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 1),
    }


def applicationtracker_audit_rule_12(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for application_tracker.py rule 12."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "applicationtracker-12",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 2),
    }


def applicationtracker_audit_rule_13(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for application_tracker.py rule 13."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "applicationtracker-13",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 3),
    }


def applicationtracker_audit_rule_14(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for application_tracker.py rule 14."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "applicationtracker-14",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 4),
    }


def applicationtracker_audit_rule_15(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for application_tracker.py rule 15."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "applicationtracker-15",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 0),
    }


def applicationtracker_audit_rule_16(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for application_tracker.py rule 16."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "applicationtracker-16",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 1),
    }


def applicationtracker_audit_rule_17(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for application_tracker.py rule 17."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "applicationtracker-17",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 2),
    }

