# MP1 Documentation Package

**Project:** Week 5 Graded Mini Project: Prompt Lab
**Learner:** Gaurav Wadaskar
**Programme:** IITM Pravartak–Emeritus, Advanced Certificate Programme in Agentic AI & RAG Engineering

## Overview

This documentation package supports the MP1 Prompt Lab experiment, which compares four prompting strategies for extracting structured information from job advertisements.

The complete MP1 repository contains the Python implementation, input datasets, saved experiment results, automated tests and supporting documentation.

## Documentation Files

All documentation is maintained under the `docs/` directory.

- `docs/mp1_comparison.md`: Original and normalised results, methodology, performance comparison and interpretation.
- `docs/mp1_writeup.md`: One-page learner reflection answering the four assignment questions.
- `docs/mp1_flow.md`: Markdown-based experiment workflow diagram.
- `docs/adr/0002-prompting-strategy.md`: Optional architecture decision record explaining the prompting strategy selection.
- `docs/diagrams/mp1-flow.svg`: Visual representation of the experiment, evaluation and reporting workflow.
- `docs/PACKAGE_README.md`: Documentation package overview.

## Main Project Components

- `mp1_prompt_lab.py`: Main Python implementation containing four prompting strategies, extraction, evaluation and comparison logic.
- `data/`: Input job snippets and golden reference answers.
- `output/`: Saved extraction results, original and normalised evaluation results, and comparison CSV.
- `tests/`: Automated Python tests.
- `requirements.txt`: Required Python dependencies.
- `README.md`: Main project documentation.

## Experiment Execution and Validation

The experiment covers:

- 10 job advertisements.
- Four prompting strategies: zero-shot, few-shot, structured and chain-of-thought.
- 40 extraction results.
- Deterministic accuracy, JSON parsing success and LLM-as-a-judge evaluation.
- Cost and response-latency comparisons.

The experiment was executed in Vocareum.

The default script execution loads previously saved results from `output/` to avoid unnecessary paid API calls.

The extraction and evaluation functions remain available in the Python implementation.

**Validation:** All 12 automated tests passed.

All four strategies correctly handled the j10 missing-experience edge case by returning `null`.

## Evaluation Convention

The implementation uses the 1–4 LLM judge scoring convention from the starter template.

A separate Week 5 graded brief specifies a 1–25 judge scoring convention. This difference should be clarified against the instructor's final grading expectations.

## Repository and Submission

The complete project is maintained in the `MP1` Git repository.

The final submission package should preserve the project directory structure and include:

- Python source code.
- Input datasets.
- Saved experiment results.
- Automated tests.
- Comparison report and reflection.
- Supporting documentation and diagrams.

Exclude virtual environments, Git internals, temporary cache files and sensitive credentials from the ZIP archive.

## References and Credits

- **Course guidance:** IITM Pravartak–Emeritus, *Advanced Certificate Programme in Agentic AI & RAG Engineering*, Week 5 MP1 Prompt Lab assignment, starter template and evaluation guidance.
- **Instructor reference:** Indrajeet Singh's [RAGProject](https://github.com/IsinghGitHub/RAGProject), consulted for asynchronous programming, testing and reproducibility practices. The MP1 extraction experiment is a separate learner implementation.
- **AI assistance:** Microsoft Copilot supported Python and Git learning, troubleshooting, test suggestions, result interpretation and documentation preparation.
- **Learner contribution:** Gaurav Wadaskar executed the MP1 experiments and terminal tests in Vocareum, reviewed the outputs and takes responsibility for the final submission.
