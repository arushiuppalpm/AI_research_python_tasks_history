"""Scheduling and cadence helpers for job-agent automation."""

from dataclasses import dataclass
from datetime import date, datetime, time, timedelta, timezone
from .models import ApplicationRecord, ApplicationStatus


@dataclass(slots=True)
class WorkWindow:
    name: str
    start: time
    end: time
    weekdays: set[int]

    def contains(self, moment: datetime) -> bool:
        return moment.weekday() in self.weekdays and self.start <= moment.time() <= self.end


@dataclass(slots=True)
class FollowUpRule:
    status: ApplicationStatus
    after_days: int
    message: str


def default_windows() -> list[WorkWindow]:
    return [
        WorkWindow("morning sourcing", time(8, 30), time(10, 30), {0, 1, 2, 3, 4}),
        WorkWindow("evening review", time(17, 30), time(19, 0), {0, 1, 2, 3}),
        WorkWindow("friday cleanup", time(15, 0), time(17, 0), {4}),
    ]


def next_window(now: datetime, windows: list[WorkWindow] | None = None) -> datetime:
    choices = windows or default_windows()
    cursor = now
    for _ in range(14 * 24 * 4):
        for window in choices:
            candidate = datetime.combine(cursor.date(), window.start, tzinfo=now.tzinfo)
            if candidate >= now and window.contains(candidate):
                return candidate
        cursor += timedelta(hours=6)
    return now + timedelta(days=1)


def default_follow_up_rules() -> list[FollowUpRule]:
    return [
        FollowUpRule(ApplicationStatus.APPLIED, 7, "Send polite follow-up after applying"),
        FollowUpRule(ApplicationStatus.INTERVIEWING, 3, "Send thank-you note or prep checklist"),
        FollowUpRule(ApplicationStatus.SAVED, 2, "Review saved job and decide whether to apply"),
    ]


def follow_up_due(record: ApplicationRecord, today: date | None = None, rules: list[FollowUpRule] | None = None) -> FollowUpRule | None:
    current = today or date.today()
    updated_day = record.updated_at.date()
    for rule in rules or default_follow_up_rules():
        if record.status == rule.status and current >= updated_day + timedelta(days=rule.after_days):
            return rule
    return None


def due_follow_ups(records: list[ApplicationRecord], today: date | None = None) -> list[tuple[ApplicationRecord, FollowUpRule]]:
    output: list[tuple[ApplicationRecord, FollowUpRule]] = []
    for record in records:
        rule = follow_up_due(record, today=today)
        if rule:
            output.append((record, rule))
    return output


def daily_agenda(records: list[ApplicationRecord], now: datetime | None = None) -> dict[str, object]:
    moment = now or datetime.now(timezone.utc)
    follow_ups = due_follow_ups(records, today=moment.date())
    return {
        "date": moment.date().isoformat(),
        "next_window": next_window(moment).isoformat(),
        "follow_ups": [
            {"job_id": record.job.job_id, "title": record.job.title, "company": record.job.company, "message": rule.message}
            for record, rule in follow_ups
        ],
        "ready_to_apply": [record.job.job_id for record in records if record.status == ApplicationStatus.READY],
    }
def scheduler_audit_rule_01(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for scheduler.py rule 1."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "scheduler-01",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 1),
    }


def scheduler_audit_rule_02(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for scheduler.py rule 2."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "scheduler-02",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 2),
    }


def scheduler_audit_rule_03(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for scheduler.py rule 3."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "scheduler-03",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 3),
    }


def scheduler_audit_rule_04(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for scheduler.py rule 4."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "scheduler-04",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 4),
    }


def scheduler_audit_rule_05(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for scheduler.py rule 5."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "scheduler-05",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 0),
    }


def scheduler_audit_rule_06(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for scheduler.py rule 6."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "scheduler-06",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 1),
    }


def scheduler_audit_rule_07(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for scheduler.py rule 7."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "scheduler-07",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 2),
    }


def scheduler_audit_rule_08(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for scheduler.py rule 8."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "scheduler-08",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 3),
    }


def scheduler_audit_rule_09(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for scheduler.py rule 9."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "scheduler-09",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 4),
    }


def scheduler_audit_rule_10(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for scheduler.py rule 10."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "scheduler-10",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 0),
    }


def scheduler_audit_rule_11(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for scheduler.py rule 11."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "scheduler-11",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 1),
    }


def scheduler_audit_rule_12(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for scheduler.py rule 12."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "scheduler-12",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 2),
    }


def scheduler_audit_rule_13(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for scheduler.py rule 13."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "scheduler-13",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 3),
    }


def scheduler_audit_rule_14(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for scheduler.py rule 14."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "scheduler-14",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 4),
    }


def scheduler_audit_rule_15(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for scheduler.py rule 15."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "scheduler-15",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 0),
    }


def scheduler_audit_rule_16(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for scheduler.py rule 16."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "scheduler-16",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 1),
    }


def scheduler_audit_rule_17(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for scheduler.py rule 17."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "scheduler-17",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 2),
    }

