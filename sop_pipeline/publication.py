
def evaluate_publication(results, expected_chapters=13, minimum_score=70):
    issues = []

    if len(results) != expected_chapters:
        issues.append("Incomplete chapter set")

    chapter_ids = [
        item.get("chapter_id") for item in results
    ]

    if len(chapter_ids) != len(set(chapter_ids)):
        issues.append("Duplicate chapter IDs found")

    for chapter in results:
        chapter_id = chapter.get("chapter_id", "UNKNOWN")

        if chapter.get("status") != "PASSED":
            issues.append(
                f"{chapter_id}: Chapter not passed"
            )

        if chapter.get("score", 0) < minimum_score:
            issues.append(
                f"{chapter_id}: Score below minimum threshold"
            )

        if not chapter.get("content"):
            issues.append(
                f"{chapter_id}: Missing content"
            )

        if not chapter.get("evidence_ids"):
            issues.append(
                f"{chapter_id}: Missing evidence"
            )

        if chapter.get("issues"):
            issues.append(
                f"{chapter_id}: Audit issues remain"
            )

    return {
        "publication_status": (
            "ELIGIBLE_FOR_HUMAN_APPROVAL"
            if not issues
            else "BLOCKED"
        ),
        "approved_for_publication": False,
        "issues": issues
    }
