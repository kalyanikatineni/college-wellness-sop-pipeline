
import json
from pathlib import Path

from .chapters import build_chapters
from .rag import KnowledgeBase
from .provider import MockProvider
from .audit import audit_chapter
from .checkpoint import CheckpointManager
from .publication import evaluate_publication


def run_pipeline():
    output_dir = Path("outputs")
    output_dir.mkdir(parents=True, exist_ok=True)

    knowledge_base = KnowledgeBase("knowledge_base")
    provider = MockProvider()
    checkpoint = CheckpointManager()

    chapters = build_chapters()
    results = []

    print("=" * 55)
    print("COLLEGE WELLNESS SOP GENERATION PIPELINE")
    print("=" * 55)

    for chapter in chapters:
        print(
            f"\nProcessing {chapter.chapter_id}: "
            f"{chapter.title}"
        )

        try:
            query = (
                chapter.title + " " +
                " ".join(chapter.required_topics)
            )

            # Step 1: Retrieve evidence
            evidence = knowledge_base.retrieve(
                query, top_k=5
            )

            # Step 2: Safety checks
            conflicts = (
                knowledge_base.find_potential_conflicts(
                    evidence
                )
            )

            malicious = (
                knowledge_base.detect_instruction_injection(
                    evidence
                )
            )

            # Step 3: Block unsafe evidence
            if conflicts or malicious:
                issues = []

                if conflicts:
                    issues.append(
                        "Potential source conflict detected"
                    )

                if malicious:
                    issues.append(
                        "Instruction-like content detected"
                    )

                result = {
                    "chapter_id": chapter.chapter_id,
                    "title": chapter.title,
                    "status": "PENDING_HUMAN_REVIEW",
                    "score": 0,
                    "issues": issues,
                    "evidence_ids": [
                        item.get("evidence_id", "UNKNOWN")
                        for item in evidence
                    ]
                }

            else:
                # Step 4: Generate chapter
                chapter.evidence = evidence

                chapter.content = provider.generate(
                    chapter, evidence
                )

                # Step 5: Audit chapter
                audit = audit_chapter(chapter)

                chapter.score = audit["score"]

                chapter.status = (
                    "PASSED"
                    if audit["passed"]
                    else "FAILED"
                )

                result = {
                    "chapter_id": chapter.chapter_id,
                    "title": chapter.title,
                    "content": chapter.content,
                    "score": audit["score"],
                    "status": chapter.status,
                    "issues": audit["issues"],
                    "evidence_ids": audit["evidence_ids"]
                }

        except Exception as error:
            result = {
                "chapter_id": chapter.chapter_id,
                "title": chapter.title,
                "status": "ERROR",
                "score": 0,
                "issues": [str(error)],
                "evidence_ids": []
            }

        results.append(result)

        # Step 6: Save checkpoint after each chapter
        checkpoint.save({
            "completed_chapters": results
        })

        print(
            f"Status: {result['status']} | "
            f"Score: {result.get('score', 0)}"
        )

    # Step 7: Save chapter results
    output_file = output_dir / "sop_results.json"

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(results, file, indent=4)

    # Step 8: Evaluate publication eligibility
    publication = evaluate_publication(
        results,
        expected_chapters=13,
        minimum_score=70
    )

    publication_file = (
        output_dir / "publication_decision.json"
    )

    with open(
        publication_file, "w", encoding="utf-8"
    ) as file:
        json.dump(publication, file, indent=4)

    # Step 9: Print summary
    passed = sum(
        1 for item in results
        if item.get("status") == "PASSED"
    )

    failed = sum(
        1 for item in results
        if item.get("status") == "FAILED"
    )

    pending = sum(
        1 for item in results
        if item.get("status") == "PENDING_HUMAN_REVIEW"
    )

    errors = sum(
        1 for item in results
        if item.get("status") == "ERROR"
    )

    print("\n" + "=" * 55)
    print("PIPELINE SUMMARY")
    print("=" * 55)

    print(f"Total chapters: {len(results)}")
    print(f"Passed: {passed}")
    print(f"Failed: {failed}")
    print(f"Pending human review: {pending}")
    print(f"Errors: {errors}")

    print("\nPublication Decision:")
    print(publication["publication_status"])

    for issue in publication["issues"]:
        print("Issue:", issue)

    print("\nGenerated files:")
    print(output_file)
    print(publication_file)
    print("checkpoints/run_state.json")

    print("\nPipeline execution completed.")

    return results


if __name__ == "__main__":
    run_pipeline()
