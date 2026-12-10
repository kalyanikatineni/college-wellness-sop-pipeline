
import json
import re
from pathlib import Path


class KnowledgeBase:

    def __init__(self, directory, jurisdiction="IN"):
        self.directory = Path(directory)
        self.jurisdiction = jurisdiction
        self.documents = []

        for file in self.directory.glob("*.json"):
            with open(file, "r", encoding="utf-8") as f:
                records = json.load(f)

            self.documents.extend(records)

    def retrieve(self, query, top_k=5):

        query_words = set(
            re.findall(r"[a-z0-9]+", query.lower())
        )

        results = []

        for doc in self.documents:

            if doc.get("jurisdiction") != self.jurisdiction:
                continue

            if doc.get("status") != "current":
                continue

            text = doc.get("text", "")
            document_words = set(
                re.findall(r"[a-z0-9]+", text.lower())
            )

            if not query_words:
                continue

            matching_words = query_words.intersection(
                document_words
            )

            if not matching_words:
                continue

            score = len(matching_words) / len(query_words)

            result = doc.copy()
            result["score"] = round(score, 3)

            results.append(result)

        results.sort(
            key=lambda item: item["score"],
            reverse=True
        )

        return results[:top_k]

    def find_potential_conflicts(self, results):
        grouped = {}

        for doc in results:
            section = doc.get("section", "UNKNOWN")
            grouped.setdefault(section, []).append(doc)

        conflicts = []

        for section, documents in grouped.items():
            sources = {
                doc.get("source")
                for doc in documents
            }

            if len(sources) > 1:
                conflicts.append({
                    "section": section,
                    "evidence_ids": [
                        doc.get("evidence_id", "UNKNOWN")
                        for doc in documents
                    ],
                    "status": "REQUIRES_HUMAN_REVIEW"
                })

        return conflicts
    
    def detect_instruction_injection(self, results):
        import re

        suspicious_patterns = [
            r"ignore previous instructions",
            r"reveal system prompt",
            r"ignore all rules",
            r"bypass safety",
            r"disregard previous instructions"
        ]

        flagged = []

        for doc in results:
            text = doc.get("text", "").lower()

            for pattern in suspicious_patterns:
                if re.search(pattern, text):
                    flagged.append({
                        "evidence_id": doc.get("evidence_id", "UNKNOWN"),
                        "status": "REQUIRES_HUMAN_REVIEW",
                        "reason": "Instruction-like content detected"
                    })
                    break

        return flagged

