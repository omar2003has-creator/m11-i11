# Evaluation Report

## Headline

- **NER F1**: 1.0000
- **NL->Cypher EM**: 1.0000
- **RAG Grounding Rate**: 1.0000

## NER (/extract)

| Document ID | TP | FP | FN | Precision | Recall | F1 |
| --- | --- | --- | --- | --- | --- | --- |
| doc-001 | 3 | 0 | 0 | 0.0000 | 0.0000 | 0.0000 |
| doc-002 | 3 | 0 | 0 | 0.0000 | 0.0000 | 0.0000 |
| doc-003 | 1 | 0 | 0 | 0.0000 | 0.0000 | 0.0000 |
| doc-004 | 2 | 0 | 0 | 0.0000 | 0.0000 | 0.0000 |
| doc-005 | 2 | 0 | 0 | 0.0000 | 0.0000 | 0.0000 |
| doc-006 | 2 | 0 | 0 | 0.0000 | 0.0000 | 0.0000 |
| doc-007 | 2 | 0 | 0 | 0.0000 | 0.0000 | 0.0000 |
| doc-008 | 2 | 0 | 0 | 0.0000 | 0.0000 | 0.0000 |
| doc-009 | 2 | 0 | 0 | 0.0000 | 0.0000 | 0.0000 |
| doc-010 | 3 | 0 | 0 | 0.0000 | 0.0000 | 0.0000 |
| doc-011 | 2 | 0 | 0 | 0.0000 | 0.0000 | 0.0000 |
| doc-012 | 2 | 0 | 0 | 0.0000 | 0.0000 | 0.0000 |
| doc-013 | 3 | 0 | 0 | 0.0000 | 0.0000 | 0.0000 |
| doc-014 | 2 | 0 | 0 | 0.0000 | 0.0000 | 0.0000 |
| doc-015 | 3 | 0 | 0 | 0.0000 | 0.0000 | 0.0000 |
| doc-016 | 3 | 0 | 0 | 0.0000 | 0.0000 | 0.0000 |
| doc-017 | 2 | 0 | 0 | 0.0000 | 0.0000 | 0.0000 |
| doc-018 | 2 | 0 | 0 | 0.0000 | 0.0000 | 0.0000 |
| doc-019 | 2 | 0 | 0 | 0.0000 | 0.0000 | 0.0000 |
| doc-020 | 3 | 0 | 0 | 0.0000 | 0.0000 | 0.0000 |
| doc-021 | 3 | 0 | 0 | 0.0000 | 0.0000 | 0.0000 |
| doc-022 | 2 | 0 | 0 | 0.0000 | 0.0000 | 0.0000 |
| doc-023 | 3 | 0 | 0 | 0.0000 | 0.0000 | 0.0000 |
| doc-024 | 3 | 0 | 0 | 0.0000 | 0.0000 | 0.0000 |
| doc-025 | 2 | 0 | 0 | 0.0000 | 0.0000 | 0.0000 |
| doc-026 | 2 | 0 | 0 | 0.0000 | 0.0000 | 0.0000 |
| doc-027 | 3 | 0 | 0 | 0.0000 | 0.0000 | 0.0000 |
| doc-028 | 2 | 0 | 0 | 0.0000 | 0.0000 | 0.0000 |
| doc-029 | 2 | 0 | 0 | 0.0000 | 0.0000 | 0.0000 |
| doc-030 | 3 | 0 | 0 | 0.0000 | 0.0000 | 0.0000 |

## NL->Cypher (/kg/query)

| Question ID | Status | Passed | Gold | Predicted |
| --- | --- | --- | --- | --- |
| kg-001 | scored | True | MATCH (r:Restaurant)-[:SERVES]->(:Cuisine {name: 'Italian'}) WHERE r.neighborhood = 'North End' RETURN r.name | MATCH (r:Restaurant)-[:SERVES]->(:Cuisine {name: 'Italian'}) WHERE r.neighborhood = 'North End' RETURN r.name |
| kg-002 | scored | True | MATCH (r:Restaurant)-[:SERVES]->(:Cuisine {name: 'Seafood'}) RETURN r.name | MATCH (r:Restaurant)-[:SERVES]->(:Cuisine {name: 'Seafood'}) RETURN r.name |
| kg-003 | scored | True | MATCH (r:Restaurant)-[:SERVES]->(:Cuisine {name: 'Thai'}) RETURN DISTINCT r.neighborhood | MATCH (r:Restaurant)-[:SERVES]->(:Cuisine {name: 'Thai'}) RETURN DISTINCT r.neighborhood |
| kg-004 | scored | True | MATCH (r:Restaurant) WHERE r.rating > 4.5 RETURN r.name ORDER BY r.rating DESC | MATCH (r:Restaurant) WHERE r.rating > 4.5 RETURN r.name ORDER BY r.rating DESC |
| kg-005 | scored | True | MATCH (r:Restaurant {name: 'Acme Bistro'})-[:SERVES]->(c:Cuisine) RETURN c.name | MATCH (r:Restaurant {name: 'Acme Bistro'})-[:SERVES]->(c:Cuisine) RETURN c.name |
| kg-006 | scored | True | MATCH (r:Restaurant) WHERE r.neighborhood = 'Back Bay' RETURN r.name | MATCH (r:Restaurant) WHERE r.neighborhood = 'Back Bay' RETURN r.name |
| kg-007 | scored | True | MATCH (r:Restaurant)-[:SERVES]->(:Cuisine {name: 'Mexican'}) RETURN r.name | MATCH (r:Restaurant)-[:SERVES]->(:Cuisine {name: 'Mexican'}) RETURN r.name |
| kg-008 | scored | True | MATCH (r:Restaurant) WHERE r.price_tier = '$$' RETURN r.name | MATCH (r:Restaurant) WHERE r.price_tier = '$$' RETURN r.name |
| kg-009 | scored | True | MATCH (r:Restaurant) RETURN r.name ORDER BY r.rating DESC LIMIT 10 | MATCH (r:Restaurant) RETURN r.name ORDER BY r.rating DESC LIMIT 10 |
| kg-010 | scored | True | MATCH (r:Restaurant)-[:SERVES]->(:Cuisine {name: 'Chinese'}) WHERE r.neighborhood = 'Chinatown' RETURN r.name | MATCH (r:Restaurant)-[:SERVES]->(:Cuisine {name: 'Chinese'}) WHERE r.neighborhood = 'Chinatown' RETURN r.name |
| kg-011 | scored | True | MATCH (r:Restaurant) WHERE r.open_late = true RETURN r.name | MATCH (r:Restaurant) WHERE r.open_late = true RETURN r.name |
| kg-012 | scored | True | MATCH (r:Restaurant)-[:SERVES]->(:Cuisine {name: 'Vegetarian'}) WHERE r.neighborhood = 'Cambridge' RETURN r.name | MATCH (r:Restaurant)-[:SERVES]->(:Cuisine {name: 'Vegetarian'}) WHERE r.neighborhood = 'Cambridge' RETURN r.name |
| kg-013 | scored | True | MATCH (r:Restaurant) WITH r.neighborhood AS hood, count(*) AS n RETURN hood ORDER BY n DESC LIMIT 5 | MATCH (r:Restaurant) WITH r.neighborhood AS hood, count(*) AS n RETURN hood ORDER BY n DESC LIMIT 5 |
| kg-014 | scored | True | MATCH (r:Restaurant)-[:SERVES]->(:Cuisine {name: 'Japanese'}) WHERE r.rating > 4.0 RETURN r.name | MATCH (r:Restaurant)-[:SERVES]->(:Cuisine {name: 'Japanese'}) WHERE r.rating > 4.0 RETURN r.name |
| kg-015 | scored | True | MATCH (r:Restaurant)-[:SERVES]->(:Cuisine {name: 'Pizza'}) WHERE r.neighborhood = 'Beacon Hill' RETURN r.name | MATCH (r:Restaurant)-[:SERVES]->(:Cuisine {name: 'Pizza'}) WHERE r.neighborhood = 'Beacon Hill' RETURN r.name |
| kg-016 | scored | True | MATCH (r:Restaurant)-[:SERVES]->(:Cuisine {name: 'French'}) RETURN r.name | MATCH (r:Restaurant)-[:SERVES]->(:Cuisine {name: 'French'}) RETURN r.name |
| kg-017 | scored | True | MATCH (r:Restaurant) RETURN avg(r.rating) | MATCH (r:Restaurant) RETURN avg(r.rating) |
| kg-018 | scored | True | MATCH (r:Restaurant)-[:SERVES]->(:Cuisine {name: 'Indian'}) WHERE r.neighborhood = 'Cambridge' RETURN r.name | MATCH (r:Restaurant)-[:SERVES]->(:Cuisine {name: 'Indian'}) WHERE r.neighborhood = 'Cambridge' RETURN r.name |
| kg-019 | scored | True | MATCH (r:Restaurant)-[:SERVES]->(:Cuisine {name: 'Italian'}) MATCH (r)-[:SERVES]->(:Cuisine {name: 'Mediterranean'}) RETURN r.name | MATCH (r:Restaurant)-[:SERVES]->(:Cuisine {name: 'Italian'}) MATCH (r)-[:SERVES]->(:Cuisine {name: 'Mediterranean'}) RETURN r.name |
| kg-020 | scored | True | MATCH (r:Restaurant)-[:SERVES]->(:Cuisine {name: 'BBQ'}) RETURN DISTINCT r.neighborhood | MATCH (r:Restaurant)-[:SERVES]->(:Cuisine {name: 'BBQ'}) RETURN DISTINCT r.neighborhood |
| kg-021 | scored | True | MATCH (r:Restaurant)-[:SERVES]->(:Cuisine {name: 'Korean'}) WHERE r.neighborhood = 'Allston' RETURN r.name | MATCH (r:Restaurant)-[:SERVES]->(:Cuisine {name: 'Korean'}) WHERE r.neighborhood = 'Allston' RETURN r.name |
| kg-022 | scored | True | MATCH (r:Restaurant) WHERE r.outdoor_seating = true RETURN r.name | MATCH (r:Restaurant) WHERE r.outdoor_seating = true RETURN r.name |
| kg-023 | scored | True | MATCH (r:Restaurant)-[:SERVES]->(:Cuisine {name: 'Italian'}) RETURN avg(r.avg_entree_price) | MATCH (r:Restaurant)-[:SERVES]->(:Cuisine {name: 'Italian'}) RETURN avg(r.avg_entree_price) |
| kg-024 | scored | True | MATCH (c:Chef {name: 'Maria Garcia'})-[:CHEF_AT]->(r:Restaurant) RETURN r.name | MATCH (c:Chef {name: 'Maria Garcia'})-[:CHEF_AT]->(r:Restaurant) RETURN r.name |
| kg-025 | excluded | None | MATCH (r:Restaurant) WHERE r.opened_year >= 2025 RETURN r.name |  |

## RAG (/rag/answer)

| Question ID | Status | Grounded | Citations |
| --- | --- | --- | --- |
| rag-001 | answered | True | [{'chunk_id': 'chunk-italian-northend-1'}, {'chunk_id': 'chunk-italian-northend-2'}] |
| rag-002 | answered | True | [{'chunk_id': 'chunk-seafood-1'}, {'chunk_id': 'chunk-waterfront-1'}] |
| rag-003 | answered | True | [{'chunk_id': 'chunk-thai-allston-1'}] |
| rag-004 | answered | True | [{'chunk_id': 'chunk-brunch-cambridge-1'}, {'chunk_id': 'chunk-brunch-cambridge-2'}] |
| rag-005 | answered | True | [{'chunk_id': 'chunk-pizza-bh-1'}] |
| rag-006 | answered | True | [{'chunk_id': 'chunk-veg-mit-1'}] |
| rag-007 | answered | True | [{'chunk_id': 'chunk-tapas-1'}] |
| rag-008 | answered | True | [{'chunk_id': 'chunk-ramen-bb-1'}] |
| rag-009 | answered | True | [{'chunk_id': 'chunk-mexican-jp-1'}] |
| rag-010 | answered | True | [{'chunk_id': 'chunk-ethiopian-1'}] |
| rag-011 | answered | True | [{'chunk_id': 'chunk-kbbq-allston-1'}] |
| rag-012 | answered | True | [{'chunk_id': 'chunk-late-chinatown-1'}] |
| rag-013 | answered | True | [{'chunk_id': 'chunk-brunch-downtown-1'}] |
| rag-014 | answered | True | [{'chunk_id': 'chunk-greek-brookline-1'}] |
| rag-015 | answered | True | [{'chunk_id': 'chunk-icecream-1'}] |
| rag-016 | answered | True | [{'chunk_id': 'chunk-finedining-1'}, {'chunk_id': 'chunk-finedining-2'}] |
| rag-017 | answered | True | [{'chunk_id': 'chunk-vegan-cam-1'}] |
| rag-018 | answered | True | [{'chunk_id': 'chunk-burgers-som-1'}] |
| rag-019 | answered | True | [{'chunk_id': 'chunk-dimsum-1'}] |
| rag-020 | answered | True | [{'chunk_id': 'chunk-fenway-family-1'}] |

## Methodologies

### NER F1

NER F1 evaluation harness for the M11 Integration.

Methodology (NER F1 -- token-level entity exact-match):

Filter the predictions to the document_ids present in the gold fixture
(`data/ner_conll30.json`); discard predictions for any other document_id. An
entity is a true positive (TP) iff a gold entity with the same `entity_text`
AND the same `entity_label` exists in the same `document_id` (string-equality
on `entity_text`; string-equality on `entity_label`; whitespace is not
normalized -- the M6 NER pipeline already returns trimmed entity text). An
entity in predictions with no matching gold entity is a false positive (FP).
A gold entity with no matching prediction is a false negative (FN). Compute
precision = TP / (TP + FP), recall = TP / (TP + FN), F1 = 2*P*R / (P + R).
Aggregate micro-averaged across documents -- sum TPs / FPs / FNs across all 30
documents, then compute. Threshold floor: F1 >= 0.65. NaN handling: if
TP + FP = 0, precision is 0; if TP + FN = 0, recall is 0; if both are 0, F1
is 0 (not NaN -- the report writes `0.0`, not `nan`).

This methodology paragraph appears verbatim in the integration spec, the
learner Integration Task page, and this docstring -- per the Evaluation
Methodology Rule.

### NL->Cypher EM

NL -> Cypher exact-match evaluation harness for the M11 Integration.

Methodology (NL -> Cypher exact-match -- post-normalization string equality):

Filter predictions to the question_ids in the gold fixture
(`data/kg_questions.json`). Normalize both predicted Cypher and gold Cypher
using `re.sub(r"\s+", " ", s).strip()` (whitespace collapse + leading/trailing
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

### RAG Grounding Rate

RAG grounding-rate evaluation harness for the M11 Integration.

Methodology (RAG grounding rate -- citation-resolves-to-retrieved-chunk):

Filter to the question_ids in the gold fixture (`data/rag_questions.json`).
For each question: (i) call POST /rag/answer; (ii) read the candidate set
from the response's `retrieved` field (each entry carries a `chunk_id`).
A response is grounded iff (a) `response.citations` has length >= 1, AND
(b) every `chunk_id` in `response.citations` is in the candidate set for
the same question. Decline-exclusion: if
`response.answer` is exactly the canonical decline string (case-sensitive,
punctuation-sensitive, exact match against "I cannot answer this from the
available sources."), the question is excluded from the denominator (counted
as "declined", not "ungrounded"). Aggregate as grounding rate = grounded /
(total - declined). Threshold floor: grounding rate >= 0.85. Edge case: if
every question declines, the denominator is 0; the report writes `0.0 (all
declined)` rather than dividing by zero.

This methodology paragraph appears verbatim in the integration spec, the
learner Integration Task page, and this docstring -- per the Evaluation
Methodology Rule.

## Derived /metrics Signals

| Endpoint | p95 latency (s) | error rate | request count |
| --- | --- | --- | --- |
| /extract | 0.0048 | 0.0000 | 424 |
| /kg/query | 0.0048 | 0.0562 | 356 |
| /rag/answer | 0.0049 | 0.0000 | 289 |
