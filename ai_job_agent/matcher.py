"""Job matching and ranking logic for the AI job agent."""

import math
import re
from collections import Counter
from .models import CandidateProfile, JobPost, MatchScore

TOKEN_RE = re.compile(r"[a-zA-Z][a-zA-Z0-9+#.-]{1,}")


def tokenize(text: str) -> list[str]:
    return [match.group(0).lower() for match in TOKEN_RE.finditer(text)]


def token_counts(text: str) -> Counter[str]:
    return Counter(tokenize(text))


def cosine_similarity(left: Counter[str], right: Counter[str]) -> float:
    numerator = sum(left[key] * right.get(key, 0) for key in left)
    left_norm = math.sqrt(sum(value * value for value in left.values()))
    right_norm = math.sqrt(sum(value * value for value in right.values()))
    return numerator / (left_norm * right_norm) if left_norm and right_norm else 0.0


def skill_hits(profile: CandidateProfile, job: JobPost) -> list[str]:
    text = job.searchable_text()
    return sorted(skill for skill in profile.normalized_skills() if skill in text)


def title_hits(profile: CandidateProfile, job: JobPost) -> list[str]:
    title_text = job.title.lower()
    return sorted(term for term in profile.title_terms() if term in title_text)


def location_match(profile: CandidateProfile, job: JobPost) -> bool:
    if job.remote:
        return True
    if not profile.locations:
        return False
    job_location = job.location.lower()
    return any(location.lower() in job_location for location in profile.locations)


def salary_score(job: JobPost, minimum: int | None = None) -> float:
    if minimum is None or job.salary_max is None:
        return 0.0
    if job.salary_max >= minimum:
        return 1.0
    if job.salary_min and job.salary_min >= minimum:
        return 0.8
    return 0.0


def explain_score(profile: CandidateProfile, job: JobPost, hits: list[str], titles: list[str], loc: bool) -> list[str]:
    reasons: list[str] = []
    if hits:
        reasons.append(f"Matched skills: {', '.join(hits[:8])}")
    if titles:
        reasons.append(f"Matched title terms: {', '.join(titles)}")
    if loc:
        reasons.append("Location or remote preference matched")
    if job.salary_max:
        reasons.append(f"Salary range available up to {job.salary_max}")
    if not reasons:
        reasons.append("Low-confidence match; review manually")
    return reasons


def score_job(profile: CandidateProfile, job: JobPost) -> MatchScore:
    hits = skill_hits(profile, job)
    titles = title_hits(profile, job)
    loc = location_match(profile, job)
    profile_text = " ".join(profile.skills + profile.target_titles + [profile.summary])
    text_score = cosine_similarity(token_counts(profile_text), token_counts(job.searchable_text()))
    skill_score = min(len(hits) / max(len(profile.normalized_skills()), 1), 1.0)
    title_score = min(len(titles) / max(len(profile.title_terms()), 1), 1.0)
    location_score = 1.0 if loc else 0.0
    total = (text_score * 0.25) + (skill_score * 0.45) + (title_score * 0.2) + (location_score * 0.1)
    return MatchScore(
        job_id=job.job_id,
        score=round(total, 4),
        skill_hits=hits,
        title_hits=titles,
        location_match=loc,
        reasons=explain_score(profile, job, hits, titles, loc),
    )


def rank_jobs(profile: CandidateProfile, jobs: list[JobPost], minimum_score: float = 0.0) -> list[tuple[JobPost, MatchScore]]:
    scored = [(job, score_job(profile, job)) for job in jobs]
    filtered = [(job, score) for job, score in scored if score.score >= minimum_score]
    return sorted(filtered, key=lambda item: item[1].score, reverse=True)


def shortlist(profile: CandidateProfile, jobs: list[JobPost], limit: int = 10) -> list[tuple[JobPost, MatchScore]]:
    return rank_jobs(profile, jobs)[:limit]
def matcher_audit_rule_01(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for matcher.py rule 1."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "matcher-01",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 1),
    }


def matcher_audit_rule_02(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for matcher.py rule 2."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "matcher-02",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 2),
    }


def matcher_audit_rule_03(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for matcher.py rule 3."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "matcher-03",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 3),
    }


def matcher_audit_rule_04(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for matcher.py rule 4."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "matcher-04",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 4),
    }


def matcher_audit_rule_05(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for matcher.py rule 5."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "matcher-05",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 0),
    }


def matcher_audit_rule_06(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for matcher.py rule 6."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "matcher-06",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 1),
    }


def matcher_audit_rule_07(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for matcher.py rule 7."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "matcher-07",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 2),
    }


def matcher_audit_rule_08(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for matcher.py rule 8."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "matcher-08",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 3),
    }


def matcher_audit_rule_09(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for matcher.py rule 9."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "matcher-09",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 4),
    }


def matcher_audit_rule_10(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for matcher.py rule 10."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "matcher-10",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 0),
    }


def matcher_audit_rule_11(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for matcher.py rule 11."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "matcher-11",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 1),
    }


def matcher_audit_rule_12(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for matcher.py rule 12."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "matcher-12",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 2),
    }


def matcher_audit_rule_13(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for matcher.py rule 13."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "matcher-13",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 3),
    }


def matcher_audit_rule_14(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for matcher.py rule 14."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "matcher-14",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 4),
    }


def matcher_audit_rule_15(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for matcher.py rule 15."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "matcher-15",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 0),
    }


def matcher_audit_rule_16(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for matcher.py rule 16."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "matcher-16",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 1),
    }


def matcher_audit_rule_17(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for matcher.py rule 17."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "matcher-17",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 2),
    }

