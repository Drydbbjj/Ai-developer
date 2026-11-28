
import re


def extract_numbers(text: str) -> set[str]:
    """Extract numeric values from text."""
    return set(re.findall(r"\d+(?:,\d+)*(?:\.\d+)?", text))


def numeric_guard(answer: str, evidence: str) -> bool:
    """
    Check that every number in the answer
    is supported by the retrieved evidence.
    """
    answer_numbers = extract_numbers(answer)
    evidence_numbers = extract_numbers(evidence)

    return answer_numbers.issubset(evidence_numbers)


if __name__ == "__main__":
    evidence = "The tuition fee is INR 1350000 for 2026-27."

    correct_answer = "The tuition fee is INR 1350000."
    incorrect_answer = "The tuition fee is INR 1500000."

    print("Correct answer:", numeric_guard(correct_answer, evidence))
    print("Incorrect answer:", numeric_guard(incorrect_answer, evidence))

