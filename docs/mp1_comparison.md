# MP1 Prompt Strategy Comparison

**Author:** Gaurav Wadaskar
**Scope:** 10 provided job snippets, four prompt strategies, 40 extraction calls
**Models:** `gpt-4o-mini` for extraction; `gpt-4o` as judge; temperature 0.0

## Results

| Strategy | Original accuracy /3 | Normalised accuracy /3 | JSON parse rate | Judge /4 | Extraction cost (USD) | Median latency (s) |
|---|---:|---:|---:|---:|---:|---:|
| Zero-shot | 2.8 | **3.0** | 100% | 4.0 | **0.000351** | **1.560** |
| Few-shot | **3.0** | **3.0** | 100% | 4.0 | 0.000448 | 1.614 |
| Structured / role-based | 2.7 | 2.9 | 100% | 3.9 | 0.000469 | 1.893 |
| Chain-of-thought | 2.7 | 2.9 | 100% | 3.7 | 0.000450 | 1.839 |

## Evaluation methodology

- **Original accuracy:** Three-field count using case-insensitive, whitespace-trimmed matching, with experience normalisation in the saved baseline.
- **Normalised accuracy:** Additionally ignores insignificant trailing punctuation in company and role names; accepts equivalent experience formats such as `7+` → `7` and `3-5` → `3`. Missing fields earn no credit; `null` and `0` are different.
- **Parse rate:** Whether model text could be parsed into a JSON object. It is not full schema validation.
- **Judge score:** Saved GPT-4o scores on the starter-template 1–4 rubric; not recalculated when deterministic accuracy was normalised.
- **Cost:** Extraction calls only, total across ten calls per strategy. Judge calls are excluded.
- **Latency:** Median extraction-call duration (p50).

## Interpretation

Under original scoring, few-shot had the highest accuracy. After punctuation normalisation, zero-shot and few-shot tied at 3.0/3. Zero-shot was the cheapest and fastest in this experiment. All four strategies parsed successfully, while structured and chain-of-thought reached 2.9/3 after normalisation.

Differences in company names (`Northwind Ltd.` versus `Northwind Ltd`, and `Wonka Confectionery Ltd.` versus `Wonka Confectionery Ltd`) explain the changes in deterministic accuracy. Some CoT outputs used experience strings (`7+`, `3-5`) that the local normaliser accepted but the judge scored lower. Evaluation rules can change the apparent winner.

## Limitations and reproducibility

These conclusions apply to ten job snippets, not production RAG question-answering. Preserve `mp1_results.json`, `mp1_scored.json`, and `mp1_scored_normalised.json` as separate records. Twelve automated tests passed in Vocareum. The starter template specifies judge scoring 1–4, but a separate graded brief displays 1–25; confirm the grading convention before submission. The main script's default execution should load caches only and avoid paid judge calls when a cache is missing.

## References and credits

- **Course guidance:** IITM Pravartak–Emeritus, *Advanced Certificate Programme in Agentic AI & RAG Engineering*, Week 5 MP1 Prompt Lab brief, starter template and evaluation guidance.
- **Instructor reference:** Indrajeet Singh's [RAGProject](https://github.com/IsinghGitHub/RAGProject), consulted for async pipeline, testing and reproducibility practices; the MP1 extraction experiment is a separate learner implementation.
- **AI assistance:** Microsoft Copilot helped explain Python and Git, suggest tests, troubleshoot issues, analyse results and prepare documentation. Actual MP1 API runs and terminal tests were performed by Gaurav in Vocareum.
- **Learner:** Gaurav Wadaskar reviewed the outputs and is responsible for the final submission.
