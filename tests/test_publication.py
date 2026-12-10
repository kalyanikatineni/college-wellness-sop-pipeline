
from sop_pipeline.publication import evaluate_publication


def test_publication_blocked_for_failed_chapter():
    results = [
        {
            "chapter_id": "CH-01",
            "status": "FAILED",
            "score": 40,
            "content": "Test content",
            "evidence_ids": ["SRC-01"],
            "issues": ["Missing evidence"]
        }
    ]

    decision = evaluate_publication(
        results, expected_chapters=1
    )

    assert decision["publication_status"] == "BLOCKED"
    assert decision["approved_for_publication"] is False


def test_publication_eligible_for_human_approval():
    results = [
        {
            "chapter_id": "CH-01",
            "status": "PASSED",
            "score": 90,
            "content": "Complete chapter content",
            "evidence_ids": ["SRC-01"],
            "issues": []
        }
    ]

    decision = evaluate_publication(
        results, expected_chapters=1
    )

    assert decision["publication_status"] == "ELIGIBLE_FOR_HUMAN_APPROVAL"
    assert decision["approved_for_publication"] is False


def test_publication_blocked_for_missing_evidence():
    results = [
        {
            "chapter_id": "CH-01",
            "status": "PASSED",
            "score": 90,
            "content": "Complete chapter content",
            "evidence_ids": [],
            "issues": []
        }
    ]

    decision = evaluate_publication(
        results, expected_chapters=1
    )

    assert decision["publication_status"] == "BLOCKED"
