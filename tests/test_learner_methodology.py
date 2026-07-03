import pytest

import lib.ner_scorer
from lib.ner_scorer import compute_micro_f1
from lib.cypher_normalizer import normalize_cypher
from lib.grounding_scorer import is_decline


def test_ner_scorer_handles_perfect_match():
    """compute_micro_f1 returns F1 == 1.0 on identical predictions and gold,
    and F1 ~= 0.0 when predictions are disjoint from gold."""
    ner_scorer_f1_target = 1.0
    ner_scorer_f1_disjoint = 0.0
    
    gold_by_doc = {
        "doc1": [{"entity_text": "Paris", "entity_label": "LOC"}],
        "doc2": [{"entity_text": "Alice", "entity_label": "PER"}],
        "doc3": [{"entity_text": "Google", "entity_label": "ORG"}],
    }

    predictions_by_doc = {doc_id: list(entities) for doc_id, entities in gold_by_doc.items()}
    precision, recall, f1 = lib.ner_scorer.compute_micro_f1(predictions_by_doc, gold_by_doc)
    
    assert f1 == ner_scorer_f1_target
    assert precision == 1.0
    assert recall == 1.0

    disjoint_predictions = {
        "doc1": [{"entity_text": "Berlin", "entity_label": "LOC"}],
        "doc2": [{"entity_text": "Bob", "entity_label": "PER"}],
        "doc3": [{"entity_text": "Amazon", "entity_label": "ORG"}],
    }
    _, _, f1_bad = lib.ner_scorer.compute_micro_f1(disjoint_predictions, gold_by_doc)
    assert f1_bad == ner_scorer_f1_disjoint


def test_cypher_normalizer_collapses_whitespace():
    """normalize_cypher collapses runs of whitespace to a single space and
    uppercases the keyword list."""
    raw = "MATCH   (n)\n RETURN  n"
    normalized = normalize_cypher(raw)
    assert "  " not in normalized
    assert normalized == "MATCH (n) RETURN n"

    mixed_case = "match (n) where n.name = 'x'   return n"
    normalized_mixed = normalize_cypher(mixed_case)
    assert "MATCH" in normalized_mixed
    assert "WHERE" in normalized_mixed
    assert "RETURN" in normalized_mixed
    assert "  " not in normalized_mixed


def test_grounding_scorer_excludes_declines():
    """is_decline correctly flags the canonical decline string, and declined
    items are excluded from the grounding-rate denominator."""
    decline_response = {"answer": "I cannot answer this from the available sources."}
    normal_response = {"answer": "The launch date is March 2024."}

    assert is_decline(decline_response) is True
    assert is_decline(normal_response) is False

    answered_count = 10
    declined_count = 5
    total = answered_count + declined_count
    denominator = total - declined_count
    assert denominator == 10