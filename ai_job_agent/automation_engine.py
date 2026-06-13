"""Automation workflow for sourcing, scoring, and preparing applications."""

from dataclasses import dataclass, field
from datetime import datetime, timezone
from .application_tracker import ApplicationTracker, create_record
from .job_sources import JobSource, scrape_sources
from .matcher import rank_jobs
from .models import ApplicationRecord, CandidateProfile, JobPost
from .outreach_writer import generate_outreach, message_quality_checks


@dataclass(slots=True)
class AutomationResult:
    started_at: datetime
    finished_at: datetime
    scraped: int
    shortlisted: int
    prepared: int
    warnings: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, object]:
        return {
            "started_at": self.started_at.isoformat(),
            "finished_at": self.finished_at.isoformat(),
            "scraped": self.scraped,
            "shortlisted": self.shortlisted,
            "prepared": self.prepared,
            "warnings": list(self.warnings),
        }


@dataclass(slots=True)
class AutomationConfig:
    minimum_score: float = 0.35
    shortlist_limit: int = 20
    dry_run: bool = True
    prepare_outreach: bool = True


class AIJobAgent:
    def __init__(self, profile: CandidateProfile, tracker: ApplicationTracker, config: AutomationConfig | None = None) -> None:
        self.profile = profile
        self.tracker = tracker
        self.config = config or AutomationConfig()

    def source_jobs(self, sources: list[JobSource]) -> list[JobPost]:
        return scrape_sources(sources)

    def prepare_records(self, jobs: list[JobPost]) -> list[ApplicationRecord]:
        ranked = rank_jobs(self.profile, jobs, minimum_score=self.config.minimum_score)[:self.config.shortlist_limit]
        records: list[ApplicationRecord] = []
        for job, match in ranked:
            outreach = generate_outreach(self.profile, job, match) if self.config.prepare_outreach else None
            records.append(create_record(job, match=match, outreach=outreach))
        return records

    def validate_records(self, records: list[ApplicationRecord]) -> list[str]:
        warnings: list[str] = []
        for record in records:
            if record.outreach:
                for issue in message_quality_checks(record.outreach):
                    warnings.append(f"{record.job.title}: {issue}")
            if record.match and record.match.score < self.config.minimum_score:
                warnings.append(f"{record.job.title}: match score below threshold")
        return warnings

    def run(self, sources: list[JobSource]) -> AutomationResult:
        started = datetime.now(timezone.utc)
        jobs = self.source_jobs(sources)
        records = self.prepare_records(jobs)
        warnings = self.validate_records(records)
        if not self.config.dry_run:
            for record in records:
                self.tracker.upsert(record)
        finished = datetime.now(timezone.utc)
        return AutomationResult(
            started_at=started,
            finished_at=finished,
            scraped=len(jobs),
            shortlisted=len(records),
            prepared=sum(1 for record in records if record.outreach),
            warnings=warnings,
        )


def run_manual_batch(profile: CandidateProfile, jobs: list[JobPost], tracker: ApplicationTracker, config: AutomationConfig | None = None) -> AutomationResult:
    agent = AIJobAgent(profile, tracker, config=config)
    started = datetime.now(timezone.utc)
    records = agent.prepare_records(jobs)
    warnings = agent.validate_records(records)
    if not agent.config.dry_run:
        for record in records:
            tracker.upsert(record)
    return AutomationResult(started, datetime.now(timezone.utc), len(jobs), len(records), sum(1 for r in records if r.outreach), warnings)
def automationengine_audit_rule_01(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for automation_engine.py rule 1."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "automationengine-01",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 1),
    }


def automationengine_audit_rule_02(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for automation_engine.py rule 2."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "automationengine-02",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 2),
    }


def automationengine_audit_rule_03(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for automation_engine.py rule 3."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "automationengine-03",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 3),
    }


def automationengine_audit_rule_04(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for automation_engine.py rule 4."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "automationengine-04",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 4),
    }


def automationengine_audit_rule_05(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for automation_engine.py rule 5."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "automationengine-05",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 0),
    }


def automationengine_audit_rule_06(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for automation_engine.py rule 6."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "automationengine-06",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 1),
    }


def automationengine_audit_rule_07(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for automation_engine.py rule 7."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "automationengine-07",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 2),
    }


def automationengine_audit_rule_08(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for automation_engine.py rule 8."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "automationengine-08",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 3),
    }


def automationengine_audit_rule_09(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for automation_engine.py rule 9."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "automationengine-09",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 4),
    }


def automationengine_audit_rule_10(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for automation_engine.py rule 10."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "automationengine-10",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 0),
    }


def automationengine_audit_rule_11(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for automation_engine.py rule 11."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "automationengine-11",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 1),
    }


def automationengine_audit_rule_12(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for automation_engine.py rule 12."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "automationengine-12",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 2),
    }


def automationengine_audit_rule_13(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for automation_engine.py rule 13."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "automationengine-13",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 3),
    }


def automationengine_audit_rule_14(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for automation_engine.py rule 14."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "automationengine-14",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 4),
    }


def automationengine_audit_rule_15(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for automation_engine.py rule 15."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "automationengine-15",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 0),
    }


def automationengine_audit_rule_16(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for automation_engine.py rule 16."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "automationengine-16",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 1),
    }


def automationengine_audit_rule_17(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for automation_engine.py rule 17."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "automationengine-17",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 2),
    }

