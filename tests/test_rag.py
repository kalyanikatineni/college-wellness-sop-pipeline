
from sop_pipeline.rag import KnowledgeBase


def test_low_confidence_retrieval(tmp_path):
    kb = KnowledgeBase(tmp_path)

    results = kb.retrieve(
        "completely unrelated topic xyz",
        top_k=5
    )

    assert results == []


def test_superseded_source_is_excluded(tmp_path):
    import json

    documents = [
        {
            "evidence_id": "OLD-001",
            "source": "Old Guidance",
            "section": "Support",
            "version": "1.0",
            "jurisdiction": "IN",
            "status": "superseded",
            "text": "student counselling support"
        }
    ]

    file_path = tmp_path / "documents.json"
    file_path.write_text(json.dumps(documents), encoding="utf-8")

    kb = KnowledgeBase(tmp_path)

    results = kb.retrieve("student counselling support")

    assert results == []
