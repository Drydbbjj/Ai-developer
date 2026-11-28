import subprocess
import sys

commands = [
    ("Generate synthetic documents", [sys.executable, "data/generate_data.py"]),
    ("Generate synthetic resumes and jobs", [sys.executable, "data/generate_resumes.py"]),
    ("Run chatbot evaluation", [sys.executable, "evaluation/run_evaluation.py"]),
    ("Run resume ranking", [sys.executable, "-m", "resume_matcher.ranker"]),
    ("Run fairness report", [sys.executable, "-m", "resume_matcher.fairness_report"]),
    ("Run unit tests", [sys.executable, "-m", "pytest", "-v"]),
]

print("\nAI DEVELOPER ASSIGNMENT - FULL PROJECT RUN\n")

for name, command in commands:
    print(f"\n{'=' * 60}")
    print(f"STEP: {name}")
    print(f"{'=' * 60}")

    result = subprocess.run(command)

    if result.returncode != 0:
        print(f"\nFAILED: {name}")
        sys.exit(result.returncode)

print("\n" + "=" * 60)
print("SUCCESS: All project tasks completed.")
print("=" * 60)
