# Technical Manual
## College Wellness SOP Generation and Validation Pipeline

**Version:** 1.0  
**Language:** Python 3.9  
**Project Type:** Assessment Prototype

---

## 1. Introduction

The College Wellness SOP Generation and Validation Pipeline is a Python-based prototype designed to generate and validate structured Standard Operating Procedure (SOP) chapters for college wellness operations.

The pipeline processes 13 predefined chapters. It retrieves relevant knowledge-base records, generates draft content, validates the content, performs basic safety checks, audits chapters, saves checkpoints, and evaluates publication eligibility.

The system is designed to support human reviewers. It does not independently approve or publish institutional policies.

## 2. System Architecture

The pipeline follows these stages:

1. Chapter initialization
2. Knowledge-base retrieval
3. Source filtering
4. Safety and conflict checks
5. Chapter generation
6. Content validation
7. Chapter auditing
8. Checkpoint saving
9. Publication eligibility evaluation
10. Output generation

### Architecture Flow

```text
13 SOP Chapters
       |
       v
Knowledge Base Retrieval
       |
       v
Source and Safety Checks
       |
       v
Mock Content Generation
       |
       v
Content Validation
       |
       v
Chapter Audit and Scoring
       |
       v
Checkpoint Storage
       |
       v
Publication Eligibility Check
       |
       v
JSON Outputs and Human Review
```

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.9 | Core implementation |
| JSON | Knowledge-base records and outputs |
| pytest | Automated testing |
| pytest-html | HTML test reports |
| SHA-256 | Checkpoint integrity verification |
| pathlib | File and directory handling |

## 4. Module Description

### 4.1 chapters.py

Defines the 13 SOP chapters and their required topics.

### 4.2 models.py

Defines the data structures used by the pipeline:

- Evidence
- Chapter
- AuditResult

### 4.3 rag.py

Implements basic knowledge-base retrieval.

Responsibilities:

- Load JSON knowledge-base records.
- Match query terms against document text.
- Filter records by jurisdiction and current status.
- Rank results using keyword-overlap scores.
- Flag potential source conflicts.
- Detect predefined instruction-like malicious patterns.

**Current limitation:** This is keyword-based retrieval, not hybrid vector and BM25 retrieval.

### 4.4 provider.py

Contains the MockProvider.

It generates deterministic draft chapter content using chapter information and retrieved evidence.

**Important:** A live LLM API integration is not implemented.

### 4.5 validation.py

Validates structured JSON responses and chapter content.

Checks include:

- Valid JSON structure.
- Required fields.
- Empty content.
- Unresolved placeholders.
- Minimum content length.

### 4.6 audit.py

Performs basic chapter-level auditing.

It checks content length, evidence availability, and required-topic presence. It calculates a prototype score and determines whether the chapter passes the configured threshold.

The current scoring approach is preliminary and does not establish factual accuracy.

### 4.7 checkpoint.py

Saves pipeline state after chapter processing.

Checkpoint data includes a SHA-256 hash to detect changes to saved data.

Automatic resume from a checkpoint is not implemented.

### 4.8 publication.py

Evaluates whether the generated chapters meet basic publication eligibility conditions.

Checks include:

- Expected chapter count.
- Duplicate chapter IDs.
- Chapter status.
- Minimum score.
- Content availability.
- Evidence availability.
- Remaining audit issues.

The output can be `BLOCKED` or `ELIGIBLE_FOR_HUMAN_APPROVAL`.

Eligibility is not final approval.

### 4.9 pipeline.py

Coordinates the complete workflow, handles chapter-level errors, saves results, and prints a final execution summary.

## 5. SOP Chapter Structure

The system defines these 13 chapters:

1. Introduction and Scope
2. Governance and Responsibilities
3. Early Identification
4. Reporting and Initial Assessment
5. Crisis Classification and Triage
6. Immediate Crisis Response
7. Counselling and Professional Support
8. Communication and Coordination
9. Confidentiality and Data Protection
10. Recovery and Follow-up
11. Prevention and Awareness
12. Documentation and Evaluation
13. Emergency Contacts and Appendices

## 6. Installation and Configuration

### Prerequisites

- Python 3.9 or later.
- Windows, Linux, or macOS.
- VS Code or another Python-compatible editor.

### Create a virtual environment

```bash
python -m venv venv
```

### Activate on Windows PowerShell

```powershell
venv\Scripts\Activate.ps1
```

### Install dependencies

```bash
python -m pip install -r requirements.txt
```

## 7. Running the Application

From the project root directory:

```bash
python -m sop_pipeline.pipeline
```

The application processes all 13 chapters and saves the results.

## 8. Output Files

| File | Description |
|---|---|
| outputs/sop_results.json | Generated chapter results |
| outputs/publication_decision.json | Publication eligibility decision |
| outputs/test_report.html | HTML test report |
| checkpoints/run_state.json | Saved checkpoint and integrity hash |

## 9. Testing and Validation

The project uses pytest for automated testing.

Run the complete test suite:

```bash
python -m pytest -v
```

Generate an HTML report:

```bash
python -m pytest -v --html=outputs/test_report.html
```

### Implemented test scenarios

1. Malformed JSON response.
2. Missing required JSON fields.
3. Unresolved placeholders.
4. Empty content.
5. Truncated JSON response.
6. Potential source conflicts.
7. Instruction-like content detection.
8. Publication blocked for failed chapters.
9. Publication eligibility evaluation.
10. Publication blocked for missing evidence.
11. Low-confidence retrieval.
12. Superseded source exclusion.
13. Malicious evidence safety check.
14. Clean evidence safety check.

**Verified test result:** 14 tests passed.

## 10. Safety and Evidence Controls

The prototype includes:

- Jurisdiction filtering.
- Current-source filtering.
- Evidence ID tracking.
- Basic malicious instruction-pattern detection.
- Potential conflict flagging.
- Missing-evidence checks.
- Publication eligibility blocking.
- Human approval requirement.

Knowledge-base sample records are demonstration data, not verified official institutional or government guidance.

Actual deployment requires verified and approved sources, privacy review, institutional review, and professional oversight.

## 11. Error Handling

The pipeline catches chapter-level exceptions and records an `ERROR` status with the associated message.

JSON validation rejects malformed or incomplete responses.

Publication evaluation blocks chapters that fail the configured checks.

## 12. Current Limitations

The following features are not yet implemented:

- Live LLM provider integration.
- Hybrid vector and BM25 retrieval.
- Retrieval reranking.
- Semantic contradiction detection.
- Automatic checkpoint resume.
- Provider timeout and retry management.
- Production-grade evidence-grounded scoring.
- Full institutional approval workflow.
- Production-grade audit logging.

These limitations must be addressed before production deployment.

## 13. Future Enhancements

- Integrate a live LLM provider.
- Add hybrid retrieval and reranking.
- Improve evidence verification and citation accuracy.
- Implement automatic checkpoint recovery.
- Add retry and timeout handling.
- Improve chapter-level and cross-chapter evaluation.
- Introduce authorised reviewer approval and version management.

## 14. Conclusion

This project demonstrates a modular Python pipeline for structured SOP draft generation, basic retrieval, validation, auditing, checkpoint storage, automated testing, and publication eligibility evaluation.

It is an assessment prototype and requires further engineering and authorised human review before institutional use.

---

**End of Technical Manual**