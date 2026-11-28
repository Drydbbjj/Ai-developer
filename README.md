AI DEVELOPER ASSIGNMENT

1. PROJECT OVERVIEW

This project focuses on building two Python-based prototypes: a medical college chatbot and a doctor resume matching system.

The chatbot helps users find information about college fees and state bond rules using keyword-based and semantic search. It also provides document references and checks whether numerical information is supported by the retrieved documents.

The resume matching system compares doctor resumes with job descriptions and ranks candidates based on qualifications, medical specialty, skills and work experience. It also considers fairness by ensuring that career breaks due to maternity, illness or caregiving do not reduce a candidate's score.

The project uses synthetic data created for development and testing.

2. TOOLS AND TECHNOLOGIES

- Python 3.12
- Sentence Transformers
- BM25 and hybrid retrieval
- Pandas and NumPy
- Scikit-learn
- Pytest
- JSON for storing test datasets

3. PROJECT STRUCTURE

```text
AI_Developer_Assignment/
│
├── data/
│   ├── documents/
│   ├── resumes/
│   ├── jobs/
│   ├── generate_data.py
│   └── generate_resumes.py
│
├── chatbot/
│   ├── retrieval.py
│   ├── answer.py
│   └── numeric_guard.py
│
├── resume_matcher/
│   ├── ranker.py
│   ├── fairness_report.py
│   └── results/
│
├── evaluation/
│   ├── test_questions.py
│   └── run_evaluation.py
│
├── tests/
│   └── test_resume_matcher.py
│
├── README.md
└── requirements.txt
```

4. INSTALLATION AND SETUP

The project was developed using Python 3.12.

Create and activate a virtual environment:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Install the required libraries:

```powershell
python -m pip install -r requirements.txt
```

5. HOW TO RUN THE PROJECT

Generate the synthetic datasets:

```powershell
python data/generate_data.py
python data/generate_resumes.py
```

Run the chatbot evaluation:

```powershell
python evaluation/run_evaluation.py
```

Run the resume matching system:

```powershell
python resume_matcher/ranker.py
```

Generate the fairness report:

```powershell
python resume_matcher/fairness_report.py
```

Run the automated tests:

```powershell
python -m pytest tests/test_resume_matcher.py -v
```

6. EVALUATION RESULTS

The chatbot was tested with 41 questions, including 33 answerable questions and 8 questions that required the system to refuse an answer.

The evaluation produced the following results:

| Evaluation Metric | Result |
|---|---:|
| Recall@5 | 100% |
| Mean Reciprocal Rank (MRR) | 100% |
| Citation Precision | 100% |
| Numeric Faithfulness | 100% |
| Refusal Accuracy | 100% |

These results are based on the synthetic test dataset used during development.

The resume matching system was tested with 30 synthetic doctor profiles and 5 job descriptions. It successfully generated candidate rankings based