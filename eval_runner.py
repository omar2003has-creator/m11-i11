import argparse
import os
import sys

import eval_ner
import eval_kg
import eval_rag
from lib import metrics_reader


ENDPOINTS = ("/extract", "/kg/query", "/rag/answer")


def assemble_report(ner_result, kg_result, rag_result, metrics_signals) -> str:
    precision, recall, f1, ner_per_doc = ner_result
    kg_rate, kg_per_question = kg_result
    rag_rate, rag_per_question = rag_result

    lines = []

    lines.append("# Evaluation Report")
    lines.append("")
    lines.append("## Headline")
    lines.append("")
    lines.append(f"- **NER F1**: {f1:.4f}")
    lines.append(f"- **NER Precision**: {precision:.4f}")
    lines.append(f"- **NER Recall**: {recall:.4f}")
    lines.append(f"- **NL->Cypher EM**: {kg_rate:.4f}")
    lines.append(f"- **RAG Grounding Rate**: {rag_rate:.4f}")
    lines.append("")

    lines.append("## NER (/extract)")
    lines.append("")
    lines.append("| Document ID | TP | FP | FN | Precision | Recall | F1 |")
    lines.append("| --- | --- | --- | --- | --- | --- | --- |")
    for doc in ner_per_doc:
        doc_id = doc.get("document_id") or doc.get("doc_id", "unknown")
        tp = doc.get("tp", 0)
        fp = doc.get("fp", 0)
        fn = doc.get("fn", 0)
        doc_precision = doc.get("precision", 0.0)
        doc_recall = doc.get("recall", 0.0)
        doc_f1 = doc.get("f1", 0.0)
        lines.append(f"| {doc_id} | {tp} | {fp} | {fn} | {doc_precision:.4f} | {doc_recall:.4f} | {doc_f1:.4f} |")
    lines.append("")

    lines.append("## NL->Cypher (/kg/query)")
    lines.append("")
    lines.append("| Question ID | Status | Passed | Gold | Predicted |")
    lines.append("| --- | --- | --- | --- | --- |")
    for q in kg_per_question:
        q_id = q.get("question_id", "unknown")
        status = q.get("status", "scored")
        passed = str(q.get("passed", False))
        gold = (q.get("gold_cypher") or q.get("gold", "")).replace("\n", " ")
        pred = (q.get("predicted_cypher") or q.get("predicted", "")).replace("\n", " ")
        lines.append(f"| {q_id} | {status} | {passed} | {gold} | {pred} |")
    lines.append("")

    lines.append("## RAG (/rag/answer)")
    lines.append("")
    lines.append("| Question ID | Status | Grounded | Citations |")
    lines.append("| --- | --- | --- | --- |")
    for q in rag_per_question:
        q_id = q.get("question_id", "unknown")
        status = q.get("status", "answered")
        grounded = str(q.get("grounded", False))
        citations = str(q.get("citations", []))
        lines.append(f"| {q_id} | {status} | {grounded} | {citations} |")
    lines.append("")

    lines.append("## Methodologies")
    lines.append("")
    lines.append("### NER F1")
    lines.append("")
    lines.append(eval_ner.__doc__.strip())
    lines.append("")
    lines.append("### NL->Cypher EM")
    lines.append("")
    lines.append(eval_kg.__doc__.strip())
    lines.append("")
    lines.append("### RAG Grounding Rate")
    lines.append("")
    lines.append(eval_rag.__doc__.strip())
    lines.append("")

    lines.append("## Derived /metrics Signals")
    lines.append("")
    lines.append("| Endpoint | p95 latency (s) | error rate | request count |")
    lines.append("| --- | --- | --- | --- |")
    for path in ENDPOINTS:
        signal = metrics_signals.get(path, {"p95": 0.0, "error_rate": 0.0, "count": 0.0})
        lines.append(f"| {path} | {signal['p95']:.4f} | {signal['error_rate']:.4f} | {signal['count']:.0f} |")
    lines.append("")

    return "\n".join(lines)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output",
        default="reports/evaluation-report.md",
        help="Where to write the Markdown report.",
    )
    args = parser.parse_args(argv)

    ner_result = eval_ner.run()
    kg_result = eval_kg.run()
    rag_result = eval_rag.run()

    metrics_body = metrics_reader.scrape_metrics()
    metrics_signals = {}
    for path in ENDPOINTS:
        metrics_signals[path] = {
            "p95": metrics_reader.get_p95_latency(path, metrics_body),
            "error_rate": metrics_reader.get_error_rate(path, metrics_body),
            "count": metrics_reader.get_request_count(path, metrics_body),
        }

    report = assemble_report(ner_result, kg_result, rag_result, metrics_signals)

    output_dir = os.path.dirname(args.output)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    with open(args.output, "w", encoding="utf-8") as fh:
        fh.write(report)

    print(f"NER F1: {ner_result[2]:.4f}")
    print(f"NL->Cypher EM: {kg_result[0]:.4f}")
    print(f"RAG Grounding Rate: {rag_result[0]:.4f}")
    print(f"Report written to {args.output}")

    return 0


if __name__ == "__main__":
    sys.exit(main())