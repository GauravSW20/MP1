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

print("\nSample job description:")
print(snippets[0])

print("\nCorresponding golden answer:")
print(golden[snippets[0]["id"]])