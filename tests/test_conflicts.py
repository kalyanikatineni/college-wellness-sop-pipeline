
import json
from sop_pipeline.rag import KnowledgeBase


def test_conflicting_sources_are_detected(tmp_path):
    documents = [
        {
            "evidence_id": "SRC-001",
            "source": "Policy A",
            "section": "Attendance",
            "version": "1.0",
            "jurisdiction": "IN",
            "status": "current",
            "text": "Students must report concerns to the counsellor."
        },
        {
            "evidence_id": "SRC-002",
            "source": "Policy B",
            "section": "Attendance",
            "version": "2.0",
            "jurisdiction": "IN",
            "status": "current",
            "text": "Students must not report concerns to the counsellor."
        }
    ]

    file_path = tmp_path / "conflicts.json"
    file_path.write_text(json.dumps(documents), encoding="utf-8")

    kb = KnowledgeBase(tmp_path)
    results = kb.retrieve("students report concerns counsellor", top_k=5)

    conflicts = kb.find_potential_conflicts(results)

    assert len(conflicts) == 1
    assert conflicts[0]["status"] == "REQUIRES_HUMAN_REVIEW"
    assert len(conflicts[0]["evidence_ids"]) == 2
