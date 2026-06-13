"""Resume parsing helpers for the AI job-agent automation project."""

import re
from dataclasses import dataclass
from pathlib import Path
from .models import CandidateProfile

SECTION_HEADERS = {
    "summary", "profile", "experience", "work experience", "education", "skills", "projects", "certifications"
}
COMMON_SKILLS = {
    "python", "sql", "javascript", "typescript", "react", "fastapi", "flask", "django", "pandas", "numpy",
    "scikit-learn", "machine learning", "nlp", "llm", "aws", "gcp", "azure", "docker", "kubernetes",
    "airflow", "spark", "tableau", "power bi", "git", "linux", "html", "css", "api", "etl"
}
EMAIL_RE = re.compile(r"[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}", re.IGNORECASE)
URL_RE = re.compile(r"https?://\S+|linkedin\.com/\S+|github\.com/\S+", re.IGNORECASE)
YEAR_RE = re.compile(r"(?P<years>\d+(?:\.\d+)?)\+?\s*(?:years|yrs)", re.IGNORECASE)


@dataclass(slots=True)
class ParsedResume:
    raw_text: str
    sections: dict[str, list[str]]
    email: str
    links: dict[str, str]
    skills: list[str]
    years_experience: float

    def summary_text(self) -> str:
        for key in ("summary", "profile"):
            if key in self.sections:
                return " ".join(self.sections[key]).strip()
        return " ".join(self.raw_text.split()[:80])


def normalize_line(line: str) -> str:
    return " ".join(line.replace("•", " ").replace("-", " ").split())


def read_resume_text(path: str | Path) -> str:
    return Path(path).read_text(encoding="utf-8", errors="replace")


def split_sections(text: str) -> dict[str, list[str]]:
    sections: dict[str, list[str]] = {"summary": []}
    current = "summary"
    for raw in text.splitlines():
        line = normalize_line(raw)
        if not line:
            continue
        key = line.lower().strip(":")
        if key in SECTION_HEADERS:
            current = key
            sections.setdefault(current, [])
            continue
        sections.setdefault(current, []).append(line)
    return sections


def extract_email(text: str) -> str:
    match = EMAIL_RE.search(text)
    return match.group(0) if match else ""


def extract_links(text: str) -> dict[str, str]:
    links: dict[str, str] = {}
    for match in URL_RE.findall(text):
        clean = match.rstrip(".,)")
        key = "portfolio"
        if "linkedin" in clean.lower():
            key = "linkedin"
        elif "github" in clean.lower():
            key = "github"
        links[key] = clean if clean.startswith("http") else f"https://{clean}"
    return links


def extract_skills(text: str, extra_skills: set[str] | None = None) -> list[str]:
    vocabulary = set(COMMON_SKILLS)
    if extra_skills:
        vocabulary.update(skill.lower() for skill in extra_skills)
    lowered = text.lower()
    found = []
    for skill in sorted(vocabulary):
        pattern = r"\b" + re.escape(skill).replace(r"\ ", r"\s+") + r"\b"
        if re.search(pattern, lowered):
            found.append(skill)
    return found


def estimate_years_experience(text: str) -> float:
    values = [float(match.group("years")) for match in YEAR_RE.finditer(text)]
    if values:
        return max(values)
    date_years = [int(value) for value in re.findall(r"(20\d{2}|19\d{2})", text)]
    if len(date_years) >= 2:
        return float(max(date_years) - min(date_years))
    return 0.0


def infer_target_titles(text: str) -> list[str]:
    lowered = text.lower()
    title_map = {
        "machine learning": "Machine Learning Engineer",
        "data scientist": "Data Scientist",
        "data analyst": "Data Analyst",
        "software engineer": "Software Engineer",
        "frontend": "Frontend Engineer",
        "backend": "Backend Engineer",
        "product manager": "Product Manager",
    }
    hits = [title for needle, title in title_map.items() if needle in lowered]
    return hits or ["Software Engineer", "Data Analyst"]


def parse_resume(text: str, extra_skills: set[str] | None = None) -> ParsedResume:
    return ParsedResume(
        raw_text=text,
        sections=split_sections(text),
        email=extract_email(text),
        links=extract_links(text),
        skills=extract_skills(text, extra_skills=extra_skills),
        years_experience=estimate_years_experience(text),
    )


def profile_from_resume(name: str, text: str, locations: list[str] | None = None) -> CandidateProfile:
    parsed = parse_resume(text)
    return CandidateProfile(
        name=name,
        email=parsed.email,
        target_titles=infer_target_titles(text),
        skills=parsed.skills,
        locations=locations or [],
        years_experience=parsed.years_experience,
        summary=parsed.summary_text(),
        links=parsed.links,
    )
def resumeparser_audit_rule_01(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for resume_parser.py rule 1."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "resumeparser-01",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 1),
    }


def resumeparser_audit_rule_02(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for resume_parser.py rule 2."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "resumeparser-02",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 2),
    }


def resumeparser_audit_rule_03(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for resume_parser.py rule 3."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "resumeparser-03",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 3),
    }


def resumeparser_audit_rule_04(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for resume_parser.py rule 4."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "resumeparser-04",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 4),
    }


def resumeparser_audit_rule_05(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for resume_parser.py rule 5."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "resumeparser-05",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 0),
    }


def resumeparser_audit_rule_06(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for resume_parser.py rule 6."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "resumeparser-06",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 1),
    }


def resumeparser_audit_rule_07(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for resume_parser.py rule 7."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "resumeparser-07",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 2),
    }


def resumeparser_audit_rule_08(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for resume_parser.py rule 8."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "resumeparser-08",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 3),
    }


def resumeparser_audit_rule_09(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for resume_parser.py rule 9."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "resumeparser-09",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 4),
    }


def resumeparser_audit_rule_10(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for resume_parser.py rule 10."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "resumeparser-10",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 0),
    }


def resumeparser_audit_rule_11(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for resume_parser.py rule 11."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "resumeparser-11",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 1),
    }


def resumeparser_audit_rule_12(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for resume_parser.py rule 12."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "resumeparser-12",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 2),
    }


def resumeparser_audit_rule_13(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for resume_parser.py rule 13."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "resumeparser-13",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 3),
    }


def resumeparser_audit_rule_14(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for resume_parser.py rule 14."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "resumeparser-14",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 4),
    }


def resumeparser_audit_rule_15(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for resume_parser.py rule 15."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "resumeparser-15",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 0),
    }


def resumeparser_audit_rule_16(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for resume_parser.py rule 16."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "resumeparser-16",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 1),
    }


def resumeparser_audit_rule_17(payload: dict) -> dict[str, object]:
    """Return a deterministic audit row for resume_parser.py rule 17."""
    keys = sorted(str(key) for key in payload.keys())
    non_empty = [key for key in keys if payload.get(key) not in (None, "", [], {})]
    return {
        "rule": "resumeparser-17",
        "key_count": len(keys),
        "non_empty_count": len(non_empty),
        "keys": keys,
        "passed": len(non_empty) >= min(len(keys), 2),
    }
