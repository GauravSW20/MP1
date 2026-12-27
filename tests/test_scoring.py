# MP1 - Automated scoring tests

from mp1_prompt_lab import (
    parse_response,
    normalise_experience,
    score_accuracy
)


# Test 1: Parse valid JSON
def test_parse_valid_json():

    response = '{"company": "Acme Corp", "role": "Engineer", "years_experience_required": 5}'

    result = parse_response(response)

    assert result["company"] == "Acme Corp"
    assert result["years_experience_required"] == 5


# Test 2: Normalise experience
def test_normalise_experience():

    assert normalise_experience("5+") == 5
    assert normalise_experience("around 6 years") == 6
    assert normalise_experience("3-5") == 3
    assert normalise_experience(0) == 0
    assert normalise_experience(None) is None


# Test 3: All fields correct
def test_accuracy_all_correct():

    extracted = {
        "company": "Acme Corp",
        "role": "Senior Software Engineer",
        "years_experience_required": 5
    }

    golden = extracted.copy()

    assert score_accuracy(extracted, golden) == 3


# Test 4: Missing experience is not zero
def test_missing_experience():

    extracted = {
        "company": "Cyberdyne Systems",
        "role": "AI/ML Research Scientist",
        "years_experience_required": 0
    }

    golden = {
        "company": "Cyberdyne Systems",
        "role": "AI/ML Research Scientist",
        "years_experience_required": None
    }

    assert score_accuracy(extracted, golden) == 2
# ------------------------------------
# EDGE CASE TESTS: Malformed JSON
# ------------------------------------

# Test 5: Invalid JSON syntax
def test_malformed_json():
    response = '{"company": "Acme Corp", "role": "Engineer",}'

    result = parse_response(response)

    assert result is None

# Test 6: JSON wrapped in Markdown fences
def test_json_with_markdown_fences():

    response = (
        "```json\n"
        "{\n"
        '  "company": "Acme Corp",\n'
        '  "role": "Engineer",\n'
        '  "years_experience_required": 5\n'
        "}\n"
        "```"
    )

    result = parse_response(response)

    assert result is not None
    assert result["company"] == "Acme Corp"
    assert result["years_experience_required"] == 5
# ------------------------------------
# Additional edge-case tests
# ------------------------------------

def test_json_array():
    response = '[{"company": "Acme Corp"}]'

    assert parse_response(response) is None


def test_missing_experience_field():
    extracted = {
        "company": "Cyberdyne Systems",
        "role": "AI/ML Research Scientist"
    }

    golden = {
        "company": "Cyberdyne Systems",
        "role": "AI/ML Research Scientist",
        "years_experience_required": None
    }

    assert score_accuracy(extracted, golden) == 2


def test_missing_company_field():
    extracted = {
        "role": "Senior Software Engineer",
        "years_experience_required": 5
    }

    golden = {
        "company": "Acme Corp",
        "role": "Senior Software Engineer",
        "years_experience_required": 5
    }

    assert score_accuracy(extracted, golden) == 2


def test_empty_extraction():
    extracted = {}

    golden = {
        "company": "Acme Corp",
        "role": "Senior Software Engineer",
        "years_experience_required": 5
    }

    assert score_accuracy(extracted, golden) == 0
def test_company_trailing_period():
    extracted = {
        "company": "Northwind Ltd.",
        "role": "Data Analyst",
        "years_experience_required": 2
    }

    golden = {
        "company": "Northwind Ltd",
        "role": "Data Analyst",
        "years_experience_required": 2
    }

    assert score_accuracy(extracted, golden) == 3


def test_company_trailing_period_wonka():
    extracted = {
        "company": "Wonka Confectionery Ltd.",
        "role": "Senior UX Researcher",
        "years_experience_required": 5
    }

    golden = {
        "company": "Wonka Confectionery Ltd",
        "role": "Senior UX Researcher",
        "years_experience_required": 5
    }

    assert score_accuracy(extracted, golden) == 3
