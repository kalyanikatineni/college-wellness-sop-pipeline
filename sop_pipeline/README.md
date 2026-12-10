# College Wellness SOP Generation and Validation Pipeline

## 1. Project Overview

This project implements a Python-based pipeline for generating, validating, auditing, and evaluating college wellness Standard Operating Procedure (SOP) chapters.

The system is designed around 13 SOP chapters and includes evidence retrieval, content validation, safety checks, checkpoint storage, and publication eligibility evaluation.

**Important:** This is a prototype. It does not replace institutional review, legal review, or professional mental-health guidance.

## 2. Key Features

- Generation of 13 structured SOP chapters.
- Knowledge-base retrieval using keyword matching.
- Filtering of outdated and out-of-jurisdiction sources.
- Detection of instruction-like malicious content.
- Basic source-conflict flagging for human review.
- JSON and content validation.
- Chapter-level scoring and auditing.
- Checkpoint saving with SHA-256 integrity verification.
- Publication eligibility checks.
- Automated tests using pytest.

## 3. Technology Stack

- Python 3.9
- pytest
- Pydantic
- python-dotenv
- JSON-based knowledge base

## 4. Project Structure

```text
college_wellness_sop/
│
├── examples/
├── knowledge_base/
│   └── public_health.json
│
├── sop_pipeline/
│   ├── __init__.py
│   ├── config.py
│   ├── models.py
│   ├── chapters.py
│   ├── rag.py
│   ├── provider.py
│   ├── validation.py
│   ├── audit.py
│   ├── checkpoint.py
│   ├── publication.py
│   └── pipeline.py
│
├── tests/
│   ├── test_pipeline.py
│   ├── test_rag.py
│   ├── test_conflicts.py
│   ├── test_prompt_injection.py
│   ├── test_safety_gate.py
│   └── test_publication.py
│
├── outputs/
├── checkpoints/
├── requirements.txt
└── README.md
```

## 5. Installation

Clone the repository and navigate to the project directory.

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## 6. Run the Pipeline

```bash
python -m sop_pipeline.pipeline
```

The pipeline generates chapter results and a publication decision.

## 7. Run Automated Tests

```bash
python -m pytest -v
```

Generate an HTML test report:

```bash
python -m pytest -v --html=outputs/test_report.html
```

**Latest test result:** 14 tests passed.

## 8. Generated Outputs

- `outputs/sop_results.json` – generated chapter results.
- `outputs/publication_decision.json` – publication eligibility decision.
- `outputs/test_report.html` – automated test report.
- `checkpoints/run_state.json` – saved pipeline checkpoint.

## 9. Safety and Publication Controls

The prototype includes basic validation, evidence checks, prompt-injection pattern detection, source-conflict flagging, and publication eligibility checks.

Publication eligibility does not mean final approval. Human review and authorised institutional approval are required before any SOP can be published or used.

## 10. Current Limitations

- The generation provider is a deterministic mock provider; a live LLM integration is not implemented.
- Retrieval currently uses keyword-overlap scoring, not hybrid vector and BM25 retrieval.
- Conflict detection flags multiple sources in the same section; it does not establish semantic contradictions.
- Checkpoints are saved, but automatic resume is not implemented.
- The knowledge-base entries are sample data and must be replaced with verified, approved sources.
- The current scoring logic is a prototype and requires stronger evidence-based evaluation.

## 11. Future Improvements

- Integrate a production LLM provider.
- Implement hybrid retrieval and reranking.
- Improve semantic conflict detection.
- Implement checkpoint resume and retry handling.
- Add stronger evidence-grounded evaluation.
- Add authorised human approval and audit trails.

## 12. Disclaimer

This software is an assessment prototype. Its generated content must not be treated as an approved institutional SOP, medical advice, or emergency-response instruction.