
test_questions = [
    # English questions (1-15)
    {"question": "What is the tuition fee for Sunrise Medical College?", "answerable": True},
    {"question": "What is the fee at Green Valley Medical College?", "answerable": True},
    {"question": "Tell me the tuition fee for National Health Medical College.", "answerable": True},
    {"question": "What is the annual fee at Eastern Medical Institute?", "answerable": True},
    {"question": "How much is the tuition at City Care Medical College?", "answerable": True},
    {"question": "What is the fee for Bright Future Medical College?", "answerable": True},
    {"question": "What is the bond penalty in Synthetic State B?", "answerable": True},
    {"question": "How long is the service bond in Synthetic State A?", "answerable": True},
    {"question": "What is the penalty in Synthetic State D?", "answerable": True},
    {"question": "How many years of service are required in Synthetic State C?", "answerable": True},
    {"question": "What is the fee for Sunrise Medical College in 2025-26?", "answerable": True},
    {"question": "What is the fee for Green Valley Medical College in 2026-27?", "answerable": True},
    {"question": "Show the bond rule for Synthetic State A.", "answerable": True},
    {"question": "Tell me the tuition fee for Eastern Medical Institute in 2026-27.", "answerable": True},
    {"question": "What is the bond penalty in Synthetic State B?", "answerable": True},

    # Romanized Hindi questions (16-25)
    {"question": "Sunrise Medical College ki fees kitni hai?", "answerable": True},
    {"question": "Green Valley Medical College ki tuition fees kya hai?", "answerable": True},
    {"question": "Synthetic State B mein bond penalty kitni hai?", "answerable": True},
    {"question": "Synthetic State A mein service bond kitne saal ka hai?", "answerable": True},
    {"question": "National Health Medical College ki fees batao.", "answerable": True},
    {"question": "City Care Medical College ki fees kya hai?", "answerable": True},
    {"question": "Synthetic State D ka bond penalty kya hai?", "answerable": True},
    {"question": "Bright Future Medical College ki annual fees kitni hai?", "answerable": True},
    {"question": "Synthetic State C mein kitne saal service karni hogi?", "answerable": True},
    {"question": "Eastern Medical Institute ki fees bataiye.", "answerable": True},

    # Romanized Bengali questions (26-33)
    {"question": "Sunrise Medical College er tuition fee koto?", "answerable": True},
    {"question": "Green Valley Medical College er fee koto?", "answerable": True},
    {"question": "Synthetic State B te bond penalty koto?", "answerable": True},
    {"question": "Synthetic State A te service bond koto bochor?", "answerable": True},
    {"question": "National Health Medical College er fee koto?", "answerable": True},
    {"question": "City Care Medical College er tuition fee koto?", "answerable": True},
    {"question": "Synthetic State D er bond penalty koto?", "answerable": True},
    {"question": "Synthetic State C te koto bochor service korte hobe?", "answerable": True},

    # Unanswerable questions (34-40)
    {"question": "What is the hostel fee at Sunrise Medical College?", "answerable": False},
    {"question": "What is the mess charge at Green Valley Medical College?", "answerable": False},
    {"question": "What is the admission deadline for 2026?", "answerable": False},
    {"question": "Who is the principal of Sunrise Medical College?", "answerable": False},
    {"question": "What is the scholarship amount for international students?", "answerable": False},
    {"question": "What is the transport fee at City Care Medical College?", "answerable": False},
    {"question": "What is the library fine for late book returns?", "answerable": False},
    {"question": "What is the canteen fee at Eastern Medical Institute?", "answerable": False},
]


if __name__ == "__main__":
    print("Total questions:", len(test_questions))
    print("Answerable questions:", sum(q["answerable"] for q in test_questions))
    print("Unanswerable questions:", sum(not q["answerable"] for q in test_questions))
