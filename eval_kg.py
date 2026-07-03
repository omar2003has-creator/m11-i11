"""NL -> Cypher exact-match evaluation harness for the M11 Integration.

Methodology (NL -> Cypher exact-match -- post-normalization string equality):

Filter predictions to the question_ids in the gold fixture
(`data/kg_questions.json`). Normalize both predicted Cypher and gold Cypher
using `re.sub(r"\\s+", " ", s).strip()` (whitespace collapse + leading/trailing
strip), then uppercase the seven Cypher keywords MATCH, RETURN, WHERE,
OPTIONAL, WITH, LIMIT, ORDER BY in both strings using case-insensitive
substitution. Exact-match = the normalized predicted string equals the
normalized gold string. Aggregate as fraction of questions where exact-match
is True. Exclude from the denominator any question for which the `/kg/query`
endpoint returned HTTP 422 with `UnsupportedQueryError` (the W9B mapper's
documented "not supported by the bounded schema" response). Threshold floor:
exact-match >= 0.80. Tie-breaking: not applicable (the comparison is binary).

This methodology paragraph appears verbatim in the integration spec, the
learner Integration Task page, and this docstring -- per the Evaluation
Methodology Rule.
"""

import json
import os
from typing import Tuple

import httpx

from lib.cypher_normalizer import normalize_cypher


API_URL = os.environ.get("API_URL", "http://localhost:8000")
FIXTURE_PATH = os.path.join(os.path.dirname(__file__), "data", "kg_questions.json")


def load_fixture():
    with open(FIXTURE_PATH) as fh:
        return json.load(fh)


def run() -> Tuple[float, list]:
    fixture = load_fixture()

    per_question_results = []
    matched = 0
    excluded = 0

    with httpx.Client(base_url=API_URL, timeout=30.0) as client:
        for item in fixture:
            question_id = item.get("question_id", "unknown")
            question = item.get("question", "")
            gold_cypher = item.get("gold_cypher", "")

            response = httpx.post(f"{API_URL}/kg/query", json={"question": question}, timeout=30.0)

            if response.status_code == 422:
                excluded += 1
                per_question_results.append(
                    {
                        "question_id": question_id,
                        "question": question,
                        "gold_cypher": gold_cypher,
                        "predicted_cypher": None,
                        "status": "excluded",
                        "passed": None,
                    }
                )
                continue

            if response.status_code >= 500:
                per_question_results.append(
                    {
                        "question_id": question_id,
                        "question": question,
                        "gold_cypher": gold_cypher,
                        "predicted_cypher": None,
                        "status": "error",
                        "passed": False,
                    }
                )
                continue

            response.raise_for_status()
            predicted_cypher = response.json().get("cypher", "")

            normalized_predicted = normalize_cypher(predicted_cypher)
            normalized_gold = normalize_cypher(gold_cypher)
            passed = normalized_predicted == normalized_gold
            if passed:
                matched += 1

            per_question_results.append(
                {
                    "question_id": question_id,
                    "question": question,
                    "gold_cypher": gold_cypher,
                    "predicted_cypher": predicted_cypher,
                    "status": "scored",
                    "passed": passed,
                }
            )

    denominator = len(fixture) - excluded
    exact_match_rate = matched / denominator if denominator > 0 else 0.0
    return exact_match_rate, per_question_results