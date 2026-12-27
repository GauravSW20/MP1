# MP1 - Prompt Lab
# Author: Gaurav Wadaskar

# ------------------------------------
# SETUP: Import required libraries
# ------------------------------------

import asyncio
import json
import os
import time
from pathlib import Path

import pandas as pd
from openai import AsyncOpenAI

# Check whether OpenAI API key is configured
assert os.environ.get("OPENAI_API_KEY"), "Set OPENAI_API_KEY first"

# Create OpenAI client
client = AsyncOpenAI()

# Model configuration
MODEL = "gpt-4o-mini"
JUDGE_MODEL = "gpt-4o"
TEMPERATURE = 0.0

# Token pricing from instructor template
RATES = {
    "gpt-4o-mini": {
        "in": 0.15 / 1_000_000,
        "out": 0.60 / 1_000_000
    },
    "gpt-4o": {
        "in": 2.50 / 1_000_000,
        "out": 10.00 / 1_000_000
    }
}

print("Setup complete.")

# ------------------------------------
# STEP 1: Load the datasets
# ------------------------------------

# Locate the data folder relative to this Python file
DATA_DIR = Path(__file__).resolve().parent / "data"

# Load job descriptions
snippets = [
    json.loads(line)
    for line in (DATA_DIR / "job_snippets.jsonl").read_text().splitlines()
    if line.strip()
]

# Load correct answers into a dictionary indexed by job ID
golden = {
    row["id"]: row
    for row in (
        json.loads(line)
        for line in (DATA_DIR / "golden_set.jsonl").read_text().splitlines()
        if line.strip()
    )
}

print(f"Loaded {len(snippets)} snippets, {len(golden)} golden entries.")


# ------------------------------------
# STEP 2: PROMPTING STRATEGIES
# ------------------------------------

def prompt_zero_shot(snippet_text: str) -> list[dict]:
    """
    Strategy 1: Zero-shot prompting.

    Extract information without providing examples.
    """

    prompt = f"""
Extract the following information from this job advertisement:

1. Company name
2. Job role
3. Minimum years of experience required

Return only valid JSON using these exact keys:
company, role, years_experience_required

Job advertisement:
{snippet_text}
"""

    return [
        {
            "role": "user",
            "content": prompt
        }
    ]


# ------------------------------------
# Strategy 2: Few-shot prompting
# ------------------------------------

def prompt_few_shot(snippet_text: str) -> list[dict]:
    """
    Few-shot prompting:
    Provide two worked examples before the actual job description.
    """

    prompt = f"""
Extract the following information from the job advertisement:

1. Company name
2. Job role
3. Minimum years of experience required

Return only valid JSON using these exact keys:
company, role, years_experience_required

Example 1:
Job: ExampleTech Ltd is hiring a Backend Developer with 3 years of experience.

Output:
{{"company": "ExampleTech Ltd", "role": "Backend Developer", "years_experience_required": 3}}

Example 2:
Job: SampleWorks Inc seeks a QA Engineer with 5+ years of experience.

Output:
{{"company": "SampleWorks Inc", "role": "QA Engineer", "years_experience_required": 5}}

Now extract the same information from this job advertisement:

{snippet_text}
"""

    return [
        {
            "role": "user",
            "content": prompt
        }
    ]


# ------------------------------------
# Strategy 3: Structured / Role-based
# ------------------------------------

def prompt_structured(snippet_text: str) -> list[dict]:
    """
    Strategy 3: Structured prompting.

    Assign a role and specify strict extraction rules.
    """

    system_prompt = """
You are an experienced recruitment data analyst.

Your task is to extract structured information
from job advertisements accurately.

Follow these rules:

1. Extract the hiring company name.
2. Extract the exact job title.
3. Extract the minimum required years of experience.
4. Convert experience into an integer.
5. For ranges, return the minimum value.
6. If no experience requirement is stated, return null.
7. Do not invent missing information.
8. Return only valid JSON.

Return a JSON object with these exact fields:

- company: string or null
- role: string or null
- years_experience_required: integer or null

Return only the JSON object, without additional explanations.
"""

    return [
        {
            "role": "system",
            "content": system_prompt
        },
        {
            "role": "user",
            "content": snippet_text
        }
    ]

# ------------------------------------
# Strategy 4: Chain-of-thought prompting
# ------------------------------------

def prompt_cot(snippet_text: str) -> list[dict]:
    """
    Strategy 4: Chain-of-thought prompting.

    Ask the model to analyse the job description carefully
    before producing the final JSON response.
    """

    prompt = f"""
Read the following job advertisement carefully.

Think through the extraction step by step:

Step 1: Identify the hiring company.
Step 2: Identify the exact job title.
Step 3: Find the minimum years of experience required.
Step 4: Check whether experience is expressed as a range,
        an approximate number, or a number written in words.
Step 5: If experience is not specified, use null.
Step 6: Verify that no information has been invented.

Return only the final valid JSON object with these exact keys:
company, role, years_experience_required

Do not include your reasoning or additional explanations.

Job advertisement:
{snippet_text}
"""

    return [
        {
            "role": "user",
            "content": prompt
        }
    ]
    
# ------------------------------------
# Register all four prompting strategies
# ------------------------------------

STRATEGIES = {
    "zero_shot": prompt_zero_shot,
    "few_shot": prompt_few_shot,
    "structured": prompt_structured,
    "cot": prompt_cot
}
   
# ------------------------------------
# STEP 3: Parse OpenAI responses
# ------------------------------------

def parse_response(text: str) -> dict | None:
    """
    Convert an AI response into a Python dictionary.
    Return None if parsing fails.
    """

    # Remove surrounding whitespace
    text = text.strip()

    # Remove Markdown JSON fences
    if text.startswith("```json"):
        text = text[7:]
    elif text.startswith("```"):
        text = text[3:]

    if text.endswith("```"):
        text = text[:-3]

    # Parse the JSON
    try:
        result = json.loads(text.strip())

        if isinstance(result, dict):
            return result

        return None

    except json.JSONDecodeError:
        return None


# ------------------------------------
# STEP 3: Test first OpenAI API call
# ------------------------------------

async def test_one_call():
    """
    Send one job description to OpenAI
    using the zero-shot prompting strategy.
    """

    # Select job j01
    snippet_text = snippets[0]["snippet"]

    # Generate the zero-shot prompt
    messages = prompt_zero_shot(snippet_text)

    # Send the request to OpenAI
    response = await client.chat.completions.create(
        model=MODEL,
        temperature=TEMPERATURE,
        messages=messages
    )

    # Extract the model's response
    answer = response.choices[0].message.content

    print("\nFIRST OPENAI RESPONSE:")
    print(answer)

    # Convert the response into a Python dictionary
    parsed = parse_response(answer)

    print("\nPARSED RESPONSE:")
    print(parsed)

    print("\nPARSE SUCCESS:")
    print(parsed is not None)

    # Display token usage
    print("\nTOKEN USAGE:")
    print("Input tokens:", response.usage.prompt_tokens)
    print("Output tokens:", response.usage.completion_tokens)

# ------------------------------------
# STEP 3: Run one strategy on one job
# ------------------------------------

async def run_one(strategy_name: str, snippet: dict) -> dict:
    """
    Execute one prompting strategy against one job description.
    """

    # Select the correct prompt function
    prompt_function = STRATEGIES[strategy_name]

    # Generate the messages
    messages = prompt_function(snippet["snippet"])

    # Start measuring response time
    start_time = time.perf_counter()

    # Send the API request
    response = await client.chat.completions.create(
        model=MODEL,
        temperature=TEMPERATURE,
        messages=messages
    )

    # Calculate response time
    latency = time.perf_counter() - start_time

    # Extract raw response
    raw_response = response.choices[0].message.content or ""

    # Convert response into Python dictionary
    parsed = parse_response(raw_response)

    # Read token usage
    input_tokens = response.usage.prompt_tokens
    output_tokens = response.usage.completion_tokens

    # Calculate API cost
    cost = (
        input_tokens * RATES[MODEL]["in"]
        + output_tokens * RATES[MODEL]["out"]
    )

    # Return all captured information
    return {
        "strategy": strategy_name,
        "snippet_id": snippet["id"],
        "raw_response": raw_response,
        "parsed": parsed,
        "cost_usd": cost,
        "latency_s": latency,
        "input_tokens": input_tokens,
        "output_tokens": output_tokens
    }

# ------------------------------------
# STEP 3: Run all strategies on all jobs
# ------------------------------------

async def run_all() -> list[dict]:
    """
    Execute all four strategies against all 10 job descriptions.
    """

    tasks = []

    for strategy_name in STRATEGIES:
        for snippet in snippets:
            task = run_one(strategy_name, snippet)
            tasks.append(task)

    print(f"\nPrepared {len(tasks)} API tasks.")

    results = await asyncio.gather(*tasks)

    return results   

# ------------------------------------
# Normalise years of experience
# ------------------------------------

def normalise_experience(value):
    """
    Convert common experience formats into integers.

    Examples:
    '5+' -> 5
    'around 6 years' -> 6
    '3-5' -> 3
    None -> None
    """

    if value is None:
        return None

    if isinstance(value, int) and not isinstance(value, bool):
        return value

    if isinstance(value, str):
        import re

        numbers = re.findall(r"\d+", value)

        if numbers:
            return int(numbers[0])

    return value

# ------------------------------------
# Normalise text for fair comparison
# ------------------------------------

def normalise_text(value):
    """
    Normalise text before comparing extracted values.

    - Remove surrounding whitespace
    - Convert to lowercase
    - Remove insignificant trailing punctuation
    """

    if not isinstance(value, str):
        return value

    return value.strip().lower().rstrip(".,;:")
    
# ------------------------------------
# STEP 4: Score extraction accuracy
# ------------------------------------

def score_accuracy(extracted: dict | None, gold: dict) -> int:
    """
    Compare extracted values against the golden answer.

    Return the number of correctly matched fields: 0 to 3.
    """

    # If JSON parsing failed, no fields can be evaluated
    if extracted is None:
        return 0

    fields = [
        "company",
        "role",
        "years_experience_required"
    ]

    score = 0

    for field in fields:

        # A missing field should not receive credit
        if field not in extracted:
            continue

        predicted = extracted[field]
        expected = gold[field]

         # Normalise company and role text
        if field in ["company", "role"]:
            predicted = normalise_text(predicted)
            expected = normalise_text(expected)

        # Normalise experience values before comparison
        if field == "years_experience_required":
            predicted = normalise_experience(predicted)
            expected = normalise_experience(expected)

        # Count matching fields
        if predicted == expected:
            score += 1

    return score 

# ------------------------------------
# STEP 4: LLM-as-a-judge
# ------------------------------------

async def score_llm_judge(
    snippet_text: str,
    extracted: dict | None,
    gold: dict
) -> int:
    """
    Use gpt-4o to evaluate an extracted job record.
    Return a score from 1 to 4.
    """

    judge_prompt = f"""
You are an impartial evaluator.

Evaluate how accurately the extracted information
matches the job advertisement and golden answer.

Original job advertisement:
{snippet_text}

Golden answer:
{json.dumps(gold)}

AI extraction:
{json.dumps(extracted)}

Use this scoring rubric:

4 = All three fields are correct.
3 = Two fields are correct, with no fabricated information.
2 = One field is correct, or there are significant errors.
1 = Extraction is incorrect, missing, or fabricated.

Return only one integer: 1, 2, 3, or 4.
"""

    response = await client.chat.completions.create(
        model=JUDGE_MODEL,
        temperature=TEMPERATURE,
        messages=[
            {
                "role": "user",
                "content": judge_prompt
            }
        ]
    )

    score_text = response.choices[0].message.content.strip()

    score = int(score_text)

    if score not in [1, 2, 3, 4]:
        raise ValueError("Judge returned an invalid score")

    return score

# ------------------------------------
# STEP 4: Score all extraction results
# ------------------------------------

async def score_all(results: list[dict]) -> list[dict]:
    """
    Evaluate all extraction results against the golden set.
    """

    scored = []

    for result in results:

        # Find the correct golden answer
        gold = golden[result["snippet_id"]]

        # Calculate deterministic accuracy
        accuracy = score_accuracy(result["parsed"], gold)

        # Check whether JSON parsing succeeded
        parse_success = result["parsed"] is not None

        # Find the original job description
        snippet_text = next(
            s["snippet"]
            for s in snippets
            if s["id"] == result["snippet_id"]
        )

        # Ask GPT-4o to evaluate the extraction
        judge_score = await score_llm_judge(
            snippet_text,
            result["parsed"],
            gold
        )

        # Attach scores to the existing result
        scored_result = {
            **result,
            "accuracy": accuracy,
            "parse_success": parse_success,
            "llm_judge_score": judge_score
        }

        scored.append(scored_result)

    return scored

# ------------------------------------
# STEP 5: Build strategy comparison
# ------------------------------------

def build_comparison(
    scored: list[dict],
    evaluation_type: str = "original"
) -> pd.DataFrame:
    """
    Compare prompting strategies using scored results.

    evaluation_type identifies the scoring method.
    """

    # Convert results into a Pandas table
    df = pd.DataFrame(scored)

    # Calculate metrics for each strategy
    summary = df.groupby("strategy").agg({
        "accuracy": "mean",
        "parse_success": "mean",
        "llm_judge_score": "mean",
        "cost_usd": "sum",
        "latency_s": "median"
    })

    # Rename columns
    summary.columns = [
        "Accuracy (mean of 3)",
        "Parse rate",
        "Judge score (mean of 4)",
        "Extraction cost ($)",
        "Latency p50 (s)"
    ]

    # Identify the evaluation method
    summary.insert(0, "Evaluation type", evaluation_type)

    return summary
# ------------------------------------
# Run the Python script
# ------------------------------------
# ------------------------------------
# MAIN: Load, score and save results
# ------------------------------------

if __name__ == "__main__":

    base_dir = Path(__file__).resolve().parent

    results_file = base_dir / "mp1_results.json"
    scored_file = base_dir / "mp1_scored.json"

    # Load saved extraction results
    results = json.loads(
        results_file.read_text(encoding="utf-8")
    )

    print(f"\nLoaded {len(results)} extraction results.")

    # Load previously scored results if available
    if scored_file.exists():

        print("\nLoading previously scored results...")

        scored = json.loads(
            scored_file.read_text(encoding="utf-8")
        )

    else:

        print("\nRunning LLM judge evaluation...")

        scored = asyncio.run(score_all(results))

        scored_file.write_text(
            json.dumps(scored, indent=2),
            encoding="utf-8"
        )

        print("\nScored results saved successfully.")

    print(f"\nTotal scored results: {len(scored)}")

    # Build the comparison table
    # ------------------------------------
    # Compare original and normalised results
    # ------------------------------------

    normalised_file = base_dir / "mp1_scored_normalised.json"

    # Load the normalised results
    normalised = json.loads(
        normalised_file.read_text(encoding="utf-8")
    )

    # Build both comparison tables
    original_summary = build_comparison(
        scored,
        evaluation_type="original"
    )

    normalised_summary = build_comparison(
        normalised,
        evaluation_type="normalised"
    )

    # Combine the tables
    combined_summary = pd.concat([
        original_summary,
        normalised_summary
    ])

    # Display results
    print("\nMP1 STRATEGY COMPARISON:")
    print(
        combined_summary.to_string(
            float_format=lambda x: f"{x:.6f}"
        )
    )

    # Save comparison
    combined_summary.to_csv(
        base_dir / "mp1_comparison.csv"
    )

    print("\nComparison saved to mp1_comparison.csv")