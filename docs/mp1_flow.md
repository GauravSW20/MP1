# Prompt Lab: flow and Python concepts

```mermaid
flowchart TD
    A[Load 10 JSONL snippets and golden answers] --> B[Build four prompts per snippet]
    B --> C[40 asynchronous gpt-4o-mini calls]
    C --> D[Save raw answers, parsed JSON, token cost and latency]
    D --> E[Compare three fields with the golden set]
    D --> F[40 asynchronous gpt-4o judge calls]
    E --> G[Combine scores and group by strategy]
    F --> G
    G --> H[Save results JSON and comparison table]
    H --> I[Write your own reflection]
    I --> J[Use the evidence to complete the provisional ADR]
```

1. **Data:** `json.loads` converts each JSONL line into a Python dictionary.
   A dictionary keyed by snippet ID connects each prediction to its answer.
2. **Prompts:** Functions take a snippet and return message dictionaries.
   `STRATEGIES` associates each strategy name with its function.
3. **Batching:** `async def`, `await`, and `asyncio.gather` let requests
   progress concurrently while they wait for network responses.
4. **Scoring:** Count matching fields, track JSON-object parsing, and ask the
   judge for a 1-4 score. Compare strings without case or surrounding spaces;
   numeric strings such as `5+` match the integer `5`.
5. **Aggregation:** pandas groups results by strategy. Cost is a token-based
   estimate using the starter's prices; verify current prices and provider billing.
   Judge costs are separate from extraction costs.
6. **Reflection:** Use the actual comparison and individual failures. Ten
   examples are a small sample, so avoid claiming a universally best strategy.

## Running

Put `OPENAI_API_KEY` in `MP1_PromptLab/.env` or set it in the PowerShell
environment. The script also supports the existing `MP1_PromptLab.env` file
in the workspace root. Existing environment variables take precedence.
From the workspace root, run:

```powershell
.\.venv\Scripts\python.exe .\MP1_PromptLab\mp1_prompt_lab.py
```

The script makes 40 extraction and 40 judge requests. These may incur charges.
It saves `mp1_extractions.json` before judging and writes `mp1_results.json`
and `mp1_comparison.md` after a successful run. Running it again makes new
requests and overwrites these files. If IITM specifies a custom OpenAI-compatible
endpoint, follow its instructions for the endpoint and verify its model names.
Do not put the API key in the script or commit it.

The brief specifies a 1-25 judge score, but the starter notebook specifies 1-4.
This project follows the learner's choice of the starter's 1-4 rubric; confirm
with the instructor if grading requires the brief's scale.
