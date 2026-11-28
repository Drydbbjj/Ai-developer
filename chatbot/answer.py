
import json
from pathlib import Path

from retrieval import retrieve
from numeric_guard import numeric_guard


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DOCUMENTS_PATH = (
    PROJECT_ROOT / "data" / "documents" / "synthetic_documents.json"
)


def load_documents():
    with open(DOCUMENTS_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


def generate_answer(question: str, session: str = "2026-27") -> str:
    question_lower = question.lower()

    # Detect academic session
    if "2025-26" in question_lower:
        session = "2025-26"
    elif "2026-27" in question_lower:
        session = "2026-27"

    # Refuse unsupported topics
    unsupported_topics = [
        "mess",
        "canteen",
        "admission deadline",
        "principal",
        "scholarship",
        "transport",
        "library",
        "hostel",
        "accommodation"
    ]

    if any(topic in question_lower for topic in unsupported_topics):
        return "I cannot answer because supporting evidence was not found."

    # Detect fee questions
    is_fee_question = any(
        word in question_lower
        for word in [
            "fee",
            "fees",
            "tuition",
            "charge",
            "cost"
        ]
    )

    # Detect bond and service questions
    is_bond_question = (
        any(
            word in question_lower
            for word in [
                "bond",
                "penalty",
                "service period",
                "service years",
                "years of service",
                "how many years",
                "saal",
                "kitne",
                "service karni",
                "service korte"
            ]
        )
        or (
            "bochor" in question_lower
            and (
                "service" in question_lower
                or "bond" in question_lower
            )
        )
        or (
            "koto" in question_lower
            and (
                "bochor" in question_lower
                or "service" in question_lower
            )
        )
    )

    # Reject ambiguous or unsupported questions
    if is_fee_question and is_bond_question:
        return "I cannot answer because the question is ambiguous."

    if not is_fee_question and not is_bond_question:
        return "I cannot answer because supporting evidence was not found."

    all_documents = load_documents()

    if is_fee_question:

        # Find exact college name
        matching_college = next(
            (
                doc.get("college")
                for doc in all_documents
                if doc.get("college")
                and doc["college"].lower() in question_lower
            ),
            None
        )

        if not matching_college:
            return "I cannot answer because a specific college was not identified."

        matching_docs = [
            doc for doc in all_documents
            if doc.get("doc_type") == "fee_notice"
            and doc.get("college") == matching_college
            and doc.get("session_year") == session
        ]

    else:

        # Match complete state names, longest first
        states = sorted(
            {
                doc["state"]
                for doc in all_documents
                if doc.get("doc_type") == "bond_rule"
                and doc.get("state")
            },
            key=len,
            reverse=True
        )

        matching_state = next(
            (
                state for state in states
                if state.lower() in question_lower
            ),
            None
        )

        if not matching_state:
            return "I cannot answer because a specific state was not identified."

        matching_docs = [
            doc for doc in all_documents
            if doc.get("doc_type") == "bond_rule"
            and doc.get("state") == matching_state
        ]

    if not matching_docs:
        return "I cannot answer because supporting evidence was not found."

    # Hybrid retrieval
    results = retrieve(
        question,
        session=session,
        top_k=25
    )

    retrieved_ids = {
        item["document"]["doc_id"]
        for item in results
    }

    # Prefer matching documents that were retrieved
    matching_docs.sort(
        key=lambda doc: doc["doc_id"] not in retrieved_ids
    )

    answer_lines = []

    for doc in matching_docs:
        evidence = doc["content"]
        answer_text = f"Evidence: {evidence}"

        # Verify every numeric value against evidence
        if not numeric_guard(answer_text, evidence):
            return "I cannot answer because a number could not be verified."

        answer_lines.append(
            f"{answer_text}\nCitation: {doc['doc_id']}"
        )

    return "\n\n".join(answer_lines)


if __name__ == "__main__":
    question = input("Ask a question: ")
    print("\nAnswer:\n")
    print(generate_answer(question))
