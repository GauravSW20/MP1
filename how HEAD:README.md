[1mdiff --git a/README.md b/README.md[m
[1mdeleted file mode 100644[m
[1mindex 2b1cf2a..0000000[m
[1m--- a/README.md[m
[1m+++ /dev/null[m
[36m@@ -1,95 +0,0 @@[m
[31m-# MP1 · Prompt Lab — Compare LLM Strategies on a Task[m
[31m-[m
[31m-> *Mini Project 1 · Week 5 deliverable · Foundations phase closing.[m
[31m-> Doable in 3 days. Revision of W1-W5 skills via one integrative build.*[m
[31m-[m
[31m----[m
[31m-[m
[31m-## What this package contains[m
[31m-[m
[31m-### For learners[m
[31m-[m
[31m-| File | Purpose |[m
[31m-|---|---|[m
[31m-| `learner/MP1_Brief.md` | Project brief — what to build, in what shape, what to submit |[m
[31m-| `learner/MP1_Starter_Template.ipynb` | Notebook skeleton with TODOs |[m
[31m-| `learner/MP1_FAQ.md` | Anticipated questions + answers |[m
[31m-| `data/job_snippets.jsonl` | 10 job postings (the task input) |[m
[31m-| `data/golden_set.jsonl` | Reference extractions for scoring |[m
[31m-| `requirements.txt` | Python dependencies |[m
[31m-[m
[31m-### For instructors / graders[m
[31m-[m
[31m-| File | Purpose |[m
[31m-|---|---|[m
[31m-| `instructor/MP1_Rubric.md` | Scoring rubric (1-4 scale, four dimensions) |[m
[31m-| `instructor/MP1_Solution_Document.md` | Reference solution walk-through + expected numbers + what to look for |[m
[31m-| `instructor/MP1_Reference_Solution.ipynb` | Complete working solution notebook |[m
[31m-| `instructor/MP1_Reference_Solution.py` | Same as runnable script (for CI spot-checks) |[m
[31m-| `instructor/MP1_Sample_Submission.md` | What a strong learner's writeup looks like |[m
[31m-[m
[31m----[m
[31m-[m
[31m-## At a glance[m
[31m-[m
[31m-- **Project:** Compare 4 prompting strategies (zero-shot, few-shot, structured, chain-of-thought) on a structured extraction task.[m
[31m-- **Task:** Extract `company`, `role`, and `years_experience_required` from a job posting snippet.[m
[31m-- **Inputs:** 10 job snippets (provided)[m
[31m-- **Golden set:** 10 reference extractions (provided)[m
[31m-- **Effort:** ~5-8 hours over 3 days[m
[31m-- **Spend:** ~$0.05 to $0.20 on OpenAI API calls[m
[31m-- **Submission:** Notebook + 1-page writeup[m
[31m-[m
[31m----[m
[31m-[m
[31m-## Where this fits in the curriculum[m
[31m-[m
[31m-MP1 sits at the **closing of Phase 1 (Foundations)** — the same week as M1 / DR #1.[m
[31m-[m
[31m-It's deliberately small. The point isn't to test new skills; it's to give learners one integrative build that touches everything they learned in W1-W5:[m
[31m-[m
[31m-| W1-W5 skill | How MP1 exercises it |[m
[31m-|---|---|[m
[31m-| W1 — System prompt leverage | The 4 strategies *are* 4 different prompting choices |[m
[31m-| W2 — Async batch pipeline | Run 10 inputs × 4 strategies = 40 calls in parallel |[m
[31m-| W3 — Clean code structure | Single notebook with logical section breaks |[m
[31m-| W4 — Cost + latency tracking | Each strategy reports cost/latency for comparison |[m
[31m-| W5 — Golden set + LLM judge | The scoring step uses the W5 judge pattern |[m
[31m-[m
[31m-No new concepts. No new tools. Just revision via integration.[m
[31m-[m
[31m----[m
[31m-[m
[31m-## How to grade[m
[31m-[m
[31m-Open `instructor/MP1_Solution_Document.md` first — it walks through what a strong submission looks like, with expected numbers and common mistakes to watch for.[m
[31m-[m
[31m-Then use `instructor/MP1_Rubric.md` for the actual scoring. Four dimensions (Completion · Correctness · Reflection · Code Quality), each 1-4. Generous rubric — effort and clarity over perfection.[m
[31m-[m
[31m----[m
[31m-[m
[31m-## Where this lives in the cohort's repo[m
[31m-[m
[31m-```[m
[31m-capstone-repo/[m
[31m-├── (W1-W5 lab work)[m
[31m-├── mp1/[m
[31m-│   ├── mp1_prompt_lab.ipynb       # or .py[m
[31m-│   ├── data/                       # symlink or copy of provided data[m
[31m-│   └── mp1_writeup.md              # the 1-page reflection[m
[31m-└── docs/[m
[31m-    └── adr/0002-prompting-strategy.md   # optional ADR if they want one[m
[31m-```[m
[31m-[m
[31m----[m
[31m-[m
[31m-## Constraints (locked by the curriculum)[m
[31m-[m
[31m-- **Vocareum-compatible** — runs in the cohort lab environment[m
[31m-- **OpenAI API only** — no Anthropic, no local models in MP1[m
[31m-- **Default model: gpt-4o-mini** — `gpt-4o` used only for the LLM-as-judge step[m
[31m-- **British spelling** throughout cohort-facing docs[m
[31m-[m
[31m----[m
[31m-[m
[31m-*Six mini projects total across the 30-week programme. MP1 sits here, in W5.*[m
