# MP1 Prompt Lab: One-page Reflection

**Author:** Gaurav Wadaskar

## 1. Which strategy won, and on what dimension?

Few-shot had the highest original deterministic accuracy (3.0/3), versus 2.8/3 for zero-shot and 2.7/3 for structured and chain-of-thought prompts. All strategies had a 100% JSON-object parse rate. After normalising insignificant punctuation and experience formats, zero-shot and few-shot tied at 3.0/3. Zero-shot was cheaper ($0.000351 extraction cost for ten calls) and faster (1.560-second median) than few-shot ($0.000448 and 1.614 seconds). These costs exclude the GPT-4o judge calls.

## 2. What surprised me?

The evaluation rules changed the apparent winner. The model sometimes extracted `Northwind Ltd.` and `Wonka Confectionery Ltd.` with a final period, whereas the golden answers omitted it. The original strict comparison marked those company fields wrong even though their meaning was unchanged. After text normalisation, zero-shot tied with few-shot. I also observed that the GPT-4o judge sometimes deducted points from CoT outputs like `7+` and `3-5`, even when the deterministic scorer correctly converted them to minimum years. Longer prompts did not necessarily improve this extraction task.

## 3. Which strategy would I try first for my capstone?

For my Enterprise Knowledge Assistant, I would start with zero-shot as an efficient baseline and compare it with structured and few-shot prompting on real employee questions over approved documents. RAG success depends on retrieval, citations, confidence and appropriate escalation, so the winner in job extraction should not automatically become the capstone choice.

## 4. What would I try with another day?

I would add more ambiguous postings, separate JSON parsing from schema validation, test the stability of judge scores and track judge costs. I would retain the original scoring baseline while documenting any normalisation changes. This would make the evaluation more reproducible without hiding errors or rerunning paid calls unnecessarily.

## References and credits

- **Course guidance:** IITM Pravartak–Emeritus, *Advanced Certificate Programme in Agentic AI & RAG Engineering*, Week 5 MP1 Prompt Lab brief, starter template and evaluation guidance.
- **Instructor reference:** Indrajeet Singh's [RAGProject](https://github.com/IsinghGitHub/RAGProject), consulted for async pipeline, testing and reproducibility practices; the MP1 extraction experiment is a separate learner implementation.
- **AI assistance:** Microsoft Copilot helped explain Python and Git, suggest tests, troubleshoot issues, analyse results and prepare documentation. Actual MP1 API runs and terminal tests were performed by Gaurav in Vocareum.
- **Learner:** Gaurav Wadaskar reviewed the outputs and is responsible for the final submission.
