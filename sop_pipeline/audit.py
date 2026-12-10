
from .validation import validate_content


def audit_chapter(chapter, minimum_score=70):
    issues = validate_content(chapter.content)

    content = chapter.content.lower()
    evidence = chapter.evidence

    # Check whether evidence is available
    if not evidence:
        issues.append("No supporting evidence found")

    # Check required topics
    topics = chapter.required_topics
    covered = sum(1 for topic in topics if topic.lower() in content)

    topic_score = int((covered / len(topics)) * 30) if topics else 0

    # Score calculation
    content_score = 40 if len(content.split()) >= 40 else 20
    evidence_score = 30 if evidence else 0

    total_score = content_score + evidence_score + topic_score
    total_score = min(total_score, 100)

    passed = total_score >= minimum_score and not issues

    return {
        "chapter_id": chapter.chapter_id,
        "score": total_score,
        "passed": passed,
        "issues": issues,
        "evidence_ids": [
            item.get("evidence_id", "UNKNOWN")
            for item in evidence
        ]
    }
