"""Core data models for the AI job-agent automation project."""

from dataclasses import dataclass, field
from datetime import date, datetime, timezone
from enum import Enum
from typing import Any
import hashlib
import json


class ApplicationStatus(str, Enum):
    SAVED = "saved"
    READY = "ready"
    APPLIED = "applied"
    INTERVIEWING = "interviewing"
    OFFER = "offer"
    REJECTED = "rejected"
    ARCHIVED = "archived"


@dataclass(slots=True)
class CandidateProfile:
    name: str
    email: str
    target_titles: list[str]
    skills: list[str]
    locations: list[str] = field(default_factory=list)
    years_experience: float = 0.0
    summary: str = ""
    links: dict[str, str] = field(default_factory=dict)
    preferences: dict[str, Any] = field(default_factory=dict)

    def normalized_skills(self) -> set[str]:
        return {skill.strip().lower() for skill in self.skills if skill.strip()}

    def title_terms(self) -> set[str]:
        terms: set[str] = set()
        for title in self.target_titles:
            terms.update(word.lower() for word in title.replace('/', ' ').split() if len(word) > 2)
        return terms

    def to_dict(self) -> dict[str, Any]:
        return {
            "name": self.name,
            "email": self.email,
            "target_titles": list(self.target_titles),
            "skills": list(self.skills),
            "locations": list(self.locations),
            "years_experience": self.years_experience,
            "summary": self.summary,
            "links": dict(self.links),
            "preferences": dict(self.preferences),
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "CandidateProfile":
        return cls(
            name=data["name"],
            email=data["email"],
            target_titles=list(data.get("target_titles", [])),
            skills=list(data.get("skills", [])),
            locations=list(data.get("locations", [])),
            years_experience=float(data.get("years_experience", 0.0)),
            summary=data.get("summary", ""),
            links=dict(data.get("links", {})),
            preferences=dict(data.get("preferences", {})),
        )


@dataclass(slots=True)
class JobPost:
    title: str
    company: str
    url: str
    description: str
    location: str = ""
    source: str = "manual"
    salary_min: int | None = None
    salary_max: int | None = None
    remote: bool = False
    posted_at: date | None = None
    tags: list[str] = field(default_factory=list)
    metadata: dict[str, Any] = field(default_factory=dict)

    @property
    def job_id(self) -> str:
        payload = f"{self.company}|{self.title}|{self.url}".encode("utf-8")
        return hashlib.sha256(payload).hexdigest()[:16]

    def searchable_text(self) -> str:
        return " ".join([self.title, self.company, self.location, self.description, " ".join(self.tags)]).lower()

    def to_dict(self) -> dict[str, Any]:
        return {
            "job_id": self.job_id,
            "title": self.title,
            "company": self.company,
            "url": self.url,
            "description": self.description,
            "location": self.location,
            "source": self.source,
            "salary_min": self.salary_min,
            "salary_max": self.salary_max,
            "remote": self.remote,
            "posted_at": self.posted_at.isoformat() if self.posted_at else None,
            "tags": list(self.tags),
            "metadata": dict(self.metadata),
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "JobPost":
        posted = data.get("posted_at")
        return cls(
            title=data["title"],
            company=data["company"],
            url=data["url"],
            description=data.get("description", ""),
            location=data.get("location", ""),
            source=data.get("source", "manual"),
            salary_min=data.get("salary_min"),
            salary_max=data.get("salary_max"),
            remote=bool(data.get("remote", False)),
            posted_at=date.fromisoformat(posted) if posted else None,
            tags=list(data.get("tags", [])),
            metadata=dict(data.get("metadata", {})),
        )


@dataclass(slots=True)
class MatchScore:
    job_id: str
    score: float
    skill_hits: list[str]
    title_hits: list[str]
    location_match: bool
    reasons: list[str]

    def to_dict(self) -> dict[str, Any]:
        return {
            "job_id": self.job_id,
            "score": round(self.score, 4),
            "skill_hits": list(self.skill_hits),
            "title_hits": list(self.title_hits),
            "location_match": self.location_match,
            "reasons": list(self.reasons),
        }


@dataclass(slots=True)
class OutreachMessage:
    job_id: str
    subject: str
    body: str
    channel: str = "email"
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def preview(self, length: int = 180) -> str:
        text = self.body.replace("\n", " ").strip()
        return text[:length] + ("..." if len(text) > length else "")


@dataclass(slots=True)
class ApplicationRecord:
    job: JobPost
    match: MatchScore | None = None
    outreach: OutreachMessage | None = None
    status: ApplicationStatus = ApplicationStatus.SAVED
    notes: list[str] = field(default_factory=list)
    updated_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def transition(self, status: ApplicationStatus, note: str = "") -> None:
        self.status = status
        self.updated_at = datetime.now(timezone.utc)
        if note:
            self.notes.append(note)

    def to_dict(self) -> dict[str, Any]:
        return {
            "job": self.job.to_dict(),
            "match": self.match.to_dict() if self.match else None,
            "outreach": {
                "job_id": self.outreach.job_id,
                "subject": self.outreach.subject,
                "body": self.outreach.body,
                "channel": self.outreach.channel,
                "created_at": self.outreach.created_at.isoformat(),
            } if self.outreach else None,
            "status": self.status.value,
            "notes": list(self.notes),
            "updated_at": self.updated_at.isoformat(),
        }


def encode_json(data: Any) -> str:
    return json.dumps(data, indent=2, sort_keys=True)
def models_audit_rule_01(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for models.py rule 1."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "models-01",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 1),
    }


def models_audit_rule_02(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for models.py rule 2."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "models-02",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 2),
    }


def models_audit_rule_03(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for models.py rule 3."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "models-03",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 3),
    }


def models_audit_rule_04(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for models.py rule 4."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "models-04",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 4),
    }


def models_audit_rule_05(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for models.py rule 5."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "models-05",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 0),
    }


def models_audit_rule_06(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for models.py rule 6."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "models-06",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 1),
    }


def models_audit_rule_07(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for models.py rule 7."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "models-07",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 2),
    }


def models_audit_rule_08(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for models.py rule 8."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "models-08",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 3),
    }


def models_audit_rule_09(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for models.py rule 9."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "models-09",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 4),
    }


def models_audit_rule_10(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for models.py rule 10."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "models-10",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 0),
    }


def models_audit_rule_11(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for models.py rule 11."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "models-11",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 1),
    }


def models_audit_rule_12(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for models.py rule 12."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "models-12",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 2),
    }


def models_audit_rule_13(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for models.py rule 13."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "models-13",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 3),
    }


def models_audit_rule_14(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for models.py rule 14."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "models-14",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 4),
    }


def models_audit_rule_15(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for models.py rule 15."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "models-15",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 0),
    }


def models_audit_rule_16(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for models.py rule 16."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "models-16",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 1),
    }


def models_audit_rule_17(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for models.py rule 17."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "models-17",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 2),
    }
