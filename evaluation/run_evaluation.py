
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
CHATBOT_PATH = PROJECT_ROOT / "chatbot"

sys.path.insert(0, str(CHATBOT_PATH))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from retrieval import retrieve
from answer import generate_answer
from numeric_guard import extract_numbers


def get_expected_doc(question: str):
    q = question.lower()

    colleges = [
        "sunrise medical college",
        "green valley medical college",
        "national health medical college",
        "eastern medical institute",
        "city care medical college",
        "bright future medical college",
    ]

    for index, college in enumerate(colleges, start=1):
        if college in q:
            year = "2025-26" if "2025-26" in q else "2026-27"
            return f"FEE_{year}_{index:02d}"

    states = [
        "synthetic state a",
        "synthetic state b",
        "synthetic state c",
        "synthetic state d",
    ]

    for index, state in enumerate(states, start=1):
        if state in q:
            return f"BOND_{index:03d}"

    return None


def is_refusal(answer: str) -> bool:
    refusal_phrases = [
        "cannot answer",
        "supporting evidence was not found",
        "could not be verified",
    ]

    return any(
        phrase in answer.lower()
        for phrase in refusal_phrases
    )


def evaluate():
    from test_questions import test_questions

    recall_scores = []
    reciprocal_ranks = []

    citation_correct = 0
    citation_total = 0

    numeric_correct = 0
    numeric_total = 0

    refusal_correct = 0
    refusal_total = 0

    failures = []

    for test in test_questions:
        question = test["question"]
        answerable = test["answerable"]

        expected_doc = get_expected_doc(question)

        # Select the session specified in the question
        session = (
            "2025-26"
            if "2025-26" in question.lower()
            else "2026-27"
        )

        # Retrieve top 25 documents for comparison with the answer
        results = retrieve(
            question,
            session=session,
            top_k=25
        )

        retrieved_ids = [
            item["document"]["doc_id"]
            for item in results
        ]

        # Recall@5 and MRR
        if answerable and expected_doc:
            top_five_ids = retrieved_ids[:5]

            if expected_doc in top_five_ids:
                found_rank = top_five_ids.index(expected_doc) + 1
                recall_scores.append(1)
                reciprocal_ranks.append(1 / found_rank)
            else:
                recall_scores.append(0)
                reciprocal_ranks.append(0)
                failures.append(
                    f"Retrieval failure: {question}"
                )

        # Generate answer using the same session
        answer = generate_answer(
            question,
            session=session
        )

        # Refusal accuracy
        refusal_total += 1

        if is_refusal(answer) == (not answerable):
            refusal_correct += 1
        else:
            failures.append(
                f"Refusal failure: {question}"
            )

        # Citation precision
        if answerable and not is_refusal(answer):
            cited_ids = [
                line.replace("Citation:", "").strip()
                for line in answer.splitlines()
                if line.startswith("Citation:")
            ]

            for cited_id in cited_ids:
                citation_total += 1

                if cited_id in retrieved_ids:
                    citation_correct += 1
                else:
                    failures.append(
                        f"Invalid citation: {question}"
                    )

        # Numeric faithfulness
        if answerable and not is_refusal(answer):
            # Remove citation lines before extracting numbers
            answer_without_citations = "\n".join(
                line
                for line in answer.splitlines()
                if not line.startswith("Citation:")
            )

            cited_ids = [
                line.replace("Citation:", "").strip()
                for line in answer.splitlines()
                if line.startswith("Citation:")
            ]

            # Use only evidence from documents actually cited
            cited_evidence = " ".join(
                item["document"]["content"]
                for item in results
                if item["document"]["doc_id"] in cited_ids
            )

            answer_numbers = extract_numbers(
                answer_without_citations
            )

            evidence_numbers = extract_numbers(
                cited_evidence
            )

            numeric_total += 1

            if answer_numbers.issubset(evidence_numbers):
                numeric_correct += 1
            else:
                failures.append(
                    f"Numeric faithfulness failure: {question}"
                )

    # Calculate metrics
    recall = (
        sum(recall_scores) / len(recall_scores)
        if recall_scores else 0
    )

    mrr = (
        sum(reciprocal_ranks) / len(reciprocal_ranks)
        if reciprocal_ranks else 0
    )

    citation_precision = (
        citation_correct / citation_total
        if citation_total else 0
    )

    numeric_faithfulness = (
        numeric_correct / numeric_total
        if numeric_total else 0
    )

    refusal_accuracy = (
        refusal_correct / refusal_total
        if refusal_total else 0
    )

    # Print results
    print("\n========== EVALUATION RESULTS ==========")
    print(f"{'Metric':<30}{'Score':>10}")
    print("-" * 40)

    print(f"{'Recall@5':<30}{recall:>9.2%}")
    print(f"{'MRR':<30}{mrr:>9.2%}")
    print(f"{'Citation precision':<30}{citation_precision:>9.2%}")
    print(f"{'Numeric faithfulness':<30}{numeric_faithfulness:>9.2%}")
    print(f"{'Refusal accuracy':<30}{refusal_accuracy:>9.2%}")

    print("\n========== UNRESOLVED FAILURES ==========")

    if failures:
        for failure in failures[:20]:
            print("-", failure)
    else:
        print("No failures detected by these checks.")

    print("\nTotal test questions:", len(test_questions))
    print("Answerable questions:", sum(
        1 for item in test_questions if item["answerable"]
    ))
    print("Unanswerable questions:", sum(
        1 for item in test_questions if not item["answerable"]
    ))


if __name__ == "__main__":
    evaluate()
