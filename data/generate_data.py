
import json
from pathlib import Path

# Find the project directory
BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "documents"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

documents = []

# Six fictional colleges
colleges = [
    "Sunrise Medical College",
    "Green Valley Medical College",
    "National Health Medical College",
    "Eastern Medical Institute",
    "City Care Medical College",
    "Bright Future Medical College"
]

# Synthetic fee data for two academic sessions
fee_data = {
    "2025-26": [1250000, 1300000, 1180000, 1400000, 1100000, 1350000],
    "2026-27": [1350000, 1420000, 1250000, 1500000, 1200000, 1450000]
}

# Generate 12 fee documents
for session, fees in fee_data.items():
    for index, college in enumerate(colleges):
        documents.append({
            "doc_id": f"FEE_{session}_{index + 1:02d}",
            "doc_type": "fee_notice",
            "college": college,
            "state": "Synthetic State",
            "quota": "State Quota",
            "session_year": session,
            "content": (
                f"SYNTHETIC TEST DATA - NOT AN OFFICIAL FEE NOTICE. "
                f"{college} has an annual tuition fee of "
                f"INR {fees[index]} for the academic session {session}. "
                f"This example is created only for testing the AI system."
            )
        })

# Four synthetic bond rules
bond_rules = [
    {
        "doc_id": "BOND_001",
        "state": "Synthetic State A",
        "content": "SYNTHETIC RULE: A medical graduate must complete a 1-year service bond."
    },
    {
        "doc_id": "BOND_002",
        "state": "Synthetic State B",
        "content": "SYNTHETIC RULE: The example bond penalty is INR 500000."
    },
    {
        "doc_id": "BOND_003",
        "state": "Synthetic State C",
        "content": "SYNTHETIC RULE: The example compulsory service period is 2 years."
    },
    {
        "doc_id": "BOND_004",
        "state": "Synthetic State D",
        "content": "SYNTHETIC RULE: The example bond penalty is INR 800000."
    }
]

for rule in bond_rules:
    documents.append({
        **rule,
        "doc_type": "bond_rule",
        "college": None,
        "quota": None,
        "session_year": "2026-27"
    })

# Nine irrelevant/noise documents
noise_documents = [
    "Information about hostel accommodation and room facilities.",
    "Details about the college library and reading rooms.",
    "Information about campus sports and cultural activities.",
    "Details about the college transport facilities.",
    "Information about student clubs and activities.",
    "Details about cafeteria facilities and food services.",
    "Information about hospital departments and visiting hours.",
    "Details about college events and annual celebrations.",
    "Information about computer laboratories and internet facilities."
]

for index, content in enumerate(noise_documents, start=1):
    documents.append({
        "doc_id": f"NOISE_{index:02d}",
        "doc_type": "noise",
        "college": colleges[(index - 1) % len(colleges)],
        "state": "Synthetic State",
        "quota": None,
        "session_year": "2026-27",
        "content": content
    })

# Save all documents as JSON
output_file = OUTPUT_DIR / "synthetic_documents.json"

with open(output_file, "w", encoding="utf-8") as file:
    json.dump(documents, file, indent=4, ensure_ascii=False)

print("Synthetic dataset generated successfully!")
print(f"Total documents: {len(documents)}")
print(f"Fee notices: {len(fee_data) * len(colleges)}")
print(f"Bond rules: {len(bond_rules)}")
print(f"Noise documents: {len(noise_documents)}")
print(f"Saved at: {output_file}")
