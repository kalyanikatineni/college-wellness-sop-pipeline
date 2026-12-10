
from dataclasses import dataclass, field
from typing import List


@dataclass
class Evidence:
    evidence_id: str
    source: str
    section: str
    version: str
    jurisdiction: str
    status: str
    text: str
    score: float = 0.0


@dataclass
class Chapter:
    chapter_id: str
    title: str
    required_topics: List[str]
    content: str = ""
    evidence: List[Evidence] = field(default_factory=list)
    score: int = 0
    status: str = "PENDING"


@dataclass
class AuditResult:
    chapter_id: str
    score: int
    passed: bool
    issues: List[str]
    evidence_ids: List[str]
