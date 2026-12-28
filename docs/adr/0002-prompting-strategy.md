# ADR-0002: Prompt Strategy Choice for MP1

- **Author:** Gaurav Wadaskar
- **Status:** Accepted as MP1 baseline decision; capstone applicability remains unverified
- **Scope:** Structured job-advertisement extraction, not production RAG

## Context

MP1 compared four prompt strategies on ten supplied job postings. The objective was to extract `company`, `role` and `years_experience_required` using `gpt-4o-mini` at temperature 0.0, then evaluate against a golden set and a `gpt-4o` judge (starter-template 1–4 scale). The experiment generated 40 extraction results.

## Evidence

| Strategy | Original accuracy /3 | Normalised accuracy /3 | Parse rate | Judge /4 | Extraction cost (USD) | Median latency (s) |
|---|---:|---:|---:|---:|---:|---:|
| Zero-shot | 2.8 | 3.0 | 100% | 4.0 | 0.000351 | 1.560 |
| Few-shot | 3.0 | 3.0 | 100% | 4.0 | 0.000448 | 1.614 |
| Structured | 2.7 | 2.9 | 100% | 3.9 | 0.000469 | 1.893 |
| Chain-of-thought | 2.7 | 2.9 | 100% | 3.7 | 0.000450 | 1.839 |

Normalised accuracy ignores insignificant trailing punctuation and converts equivalent minimum-experience formats. Extraction costs exclude judge calls. Twelve local tests passed.

## Decision

Use **zero-shot** as the initial baseline for this specific task. It ties few-shot at 3.0/3 after normalisation, with lower measured extraction cost and median latency. Retain **few-shot** as a challenger for harder examples. Do not assume the same prompt will be optimal for the Enterprise Knowledge Assistant; conduct separate RAG evaluation.

## Alternatives and trade-offs

- **Few-shot:** strongest original accuracy, but longer input and higher extraction cost.
- **Structured:** clearer role and output instructions, but lower measured accuracy on these ten snippets.
- **Chain-of-thought:** more explicit checking steps, without better observed accuracy; some experience values were returned as strings.

## Consequences, risks and next review

- Exact-match scoring was sensitive to trailing periods; keep original and normalised results distinct.
- GPT-4o judge scores sometimes differed from deterministic accuracy; investigate rather than forcing agreement.
- JSON-object parse success is not the same as schema compliance.
- The sample is too small to generalise; test more edge cases and capstone-specific grounded answers.
- The Week 5 starter uses a 1–4 judge scale, while the separate graded brief displays 1–25; clarify before grading.
- Keep cached reporting local by default to prevent accidental paid API reruns.

## Reproducibility

`data/job_snippets.jsonl`, `data/golden_set.jsonl`, `mp1_results.json`, `mp1_scored.json`, `mp1_scored_normalised.json`, `mp1_comparison.csv`, and `tests/test_scoring.py`.

## References and credits

- **Course guidance:** IITM Pravartak–Emeritus, *Advanced Certificate Programme in Agentic AI & RAG Engineering*, Week 5 MP1 Prompt Lab brief, starter template and evaluation guidance.
- **Instructor reference:** Indrajeet Singh's [RAGProject](https://github.com/IsinghGitHub/RAGProject), consulted for async pipeline, testing and reproducibility practices; the MP1 extraction experiment is a separate learner implementation.
- **AI assistance:** Microsoft Copilot helped explain Python and Git, suggest tests, troubleshoot issues, analyse results and prepare documentation. Actual MP1 API runs and terminal tests were performed by Gaurav in Vocareum.
- **Learner:** Gaurav Wadaskar reviewed the outputs and is responsible for the final submission.

Visual in this file was generated with Microsoft Copilot (companion flow diagram).
