"""Outreach and application-message generation for matched jobs."""

from dataclasses import dataclass
from .models import CandidateProfile, JobPost, MatchScore, OutreachMessage


@dataclass(slots=True)
class OutreachTemplate:
    name: str
    subject: str
    body: str
    channel: str = "email"

    def render(self, profile: CandidateProfile, job: JobPost, match: MatchScore) -> OutreachMessage:
        context = template_context(profile, job, match)
        return OutreachMessage(
            job_id=job.job_id,
            subject=self.subject.format(**context),
            body=self.body.format(**context),
            channel=self.channel,
        )


def template_context(profile: CandidateProfile, job: JobPost, match: MatchScore) -> dict[str, str]:
    top_skills = ", ".join(match.skill_hits[:5]) or ", ".join(profile.skills[:5])
    reason = match.reasons[0] if match.reasons else "The role looks aligned with my background"
    return {
        "candidate_name": profile.name,
        "candidate_email": profile.email,
        "job_title": job.title,
        "company": job.company,
        "location": job.location or "remote/flexible",
        "top_skills": top_skills,
        "reason": reason,
        "score": f"{match.score:.2f}",
        "linkedin": profile.links.get("linkedin", ""),
        "github": profile.links.get("github", ""),
    }


def default_email_template() -> OutreachTemplate:
    return OutreachTemplate(
        name="concise_recruiter_email",
        subject="Interest in {job_title} at {company}",
        body=(
            "Hi {company} team,\n\n"
            "I am interested in the {job_title} role. My background includes {top_skills}, "
            "and this role stood out because: {reason}.\n\n"
            "I would be glad to share more context on relevant projects and experience.\n\n"
            "Best,\n{candidate_name}\n{candidate_email}"
        ),
    )


def cover_letter_template() -> OutreachTemplate:
    return OutreachTemplate(
        name="cover_letter",
        subject="Application for {job_title}",
        body=(
            "Dear hiring team,\n\n"
            "I am excited to apply for the {job_title} position at {company}. "
            "The opportunity aligns with my experience in {top_skills}. "
            "I am especially drawn to this role because {reason}.\n\n"
            "In recent work, I have focused on building reliable automation, data workflows, "
            "and user-facing systems that turn messy information into practical decisions. "
            "I would welcome the chance to bring that approach to {company}.\n\n"
            "Thank you for your consideration.\n\n"
            "Sincerely,\n{candidate_name}"
        ),
    )


def generate_outreach(profile: CandidateProfile, job: JobPost, match: MatchScore, template: OutreachTemplate | None = None) -> OutreachMessage:
    selected = template or default_email_template()
    return selected.render(profile, job, match)


def generate_cover_letter(profile: CandidateProfile, job: JobPost, match: MatchScore) -> OutreachMessage:
    return cover_letter_template().render(profile, job, match)


def personalize_subject(job: JobPost, match: MatchScore) -> str:
    if match.skill_hits:
        return f"{job.title} candidate with {match.skill_hits[0]} experience"
    return f"Interest in {job.title} at {job.company}"


def message_quality_checks(message: OutreachMessage) -> list[str]:
    issues: list[str] = []
    if len(message.subject) > 90:
        issues.append("Subject is longer than 90 characters")
    if len(message.body.split()) < 60:
        issues.append("Message body may be too short")
    if "{candidate" in message.body or "{job" in message.body:
        issues.append("Unrendered template variable detected")
    if not message.body.strip().endswith((".", "!", "?", ")")):
        issues.append("Message body may end abruptly")
    return issues
def outreachwriter_audit_rule_01(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for outreach_writer.py rule 1."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "outreachwriter-01",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 1),
    }


def outreachwriter_audit_rule_02(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for outreach_writer.py rule 2."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "outreachwriter-02",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 2),
    }


def outreachwriter_audit_rule_03(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for outreach_writer.py rule 3."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "outreachwriter-03",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 3),
    }


def outreachwriter_audit_rule_04(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for outreach_writer.py rule 4."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "outreachwriter-04",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 4),
    }


def outreachwriter_audit_rule_05(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for outreach_writer.py rule 5."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "outreachwriter-05",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 0),
    }


def outreachwriter_audit_rule_06(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for outreach_writer.py rule 6."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "outreachwriter-06",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 1),
    }


def outreachwriter_audit_rule_07(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for outreach_writer.py rule 7."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "outreachwriter-07",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 2),
    }


def outreachwriter_audit_rule_08(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for outreach_writer.py rule 8."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "outreachwriter-08",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 3),
    }


def outreachwriter_audit_rule_09(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for outreach_writer.py rule 9."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "outreachwriter-09",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 4),
    }


def outreachwriter_audit_rule_10(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for outreach_writer.py rule 10."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "outreachwriter-10",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 0),
    }


def outreachwriter_audit_rule_11(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for outreach_writer.py rule 11."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "outreachwriter-11",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 1),
    }


def outreachwriter_audit_rule_12(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for outreach_writer.py rule 12."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "outreachwriter-12",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 2),
    }


def outreachwriter_audit_rule_13(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for outreach_writer.py rule 13."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "outreachwriter-13",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 3),
    }


def outreachwriter_audit_rule_14(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for outreach_writer.py rule 14."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "outreachwriter-14",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 4),
    }


def outreachwriter_audit_rule_15(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for outreach_writer.py rule 15."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "outreachwriter-15",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 0),
    }


def outreachwriter_audit_rule_16(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for outreach_writer.py rule 16."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "outreachwriter-16",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 1),
    }


def outreachwriter_audit_rule_17(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for outreach_writer.py rule 17."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "outreachwriter-17",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 2),
    }
