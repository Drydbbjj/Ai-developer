# AI DEVELOPER ASSIGNMENT

## 1. PROJECT OVERVIEW

This project focuses on building two Python-based prototypes: a medical college chatbot and a doctor resume matching system.

The chatbot helps users find information about college fees and state bond rules using keyword-based and semantic search. It also provides document references and checks whether numerical information is supported by the retrieved documents.

The resume matching system compares doctor resumes with job descriptions and ranks candidates based on qualifications, medical specialty, skills and work experience. It also considers fairness by ensuring that career breaks due to maternity, illness or caregiving do not reduce a candidate's score.

The project uses synthetic data created for development and testing.

## 2. TOOLS AND TECHNOLOGIES

- Python 3.12
- Sentence Transformers
- BM25 and Hybrid Retrieval
- Pandas and NumPy
- Scikit-learn
- Pytest
- JSON for storing test datasets

## 3. PROJECT STRUCTURE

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
│   ├── test_numeric_guard.py
│   └── test_resume_matcher.py
│
├── run_all.py
├── README.md
└── requirements.txt
```

## 4. INSTALLATION AND SETUP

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

## 5. HOW TO RUN THE PROJECT

Run the complete project using one command:

```powershell
python run_all.py
```

This command automatically:

- Generates synthetic documents, resumes and job descriptions.
- Runs chatbot evaluation.
- Performs resume matching and candidate ranking.
- Generates the fairness report.
- Executes all automated unit tests.

To run only the automated tests separately:

```powershell
python -m pytest -v
```

## 6. EVALUATION RESULTS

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

The resume matching system was tested with 30 synthetic doctor profiles and 5 job descriptions. It successfully generated candidate rankings for all five job roles.

The fairness evaluation showed an overall selection rate ratio of 1.0 between Group A and Group B. Career breaks and maternity leave did not reduce candidate matching scores. However, selection rates varied across individual job roles, so further job-specific fairness monitoring is required.

### Testing and Limitations

All 9 automated unit tests passed successfully.

Although the chatbot achieved strong results on the synthetic evaluation dataset, its performance on unseen real-world scanned documents, outdated notices and unfamiliar Romanized Bengali queries has not been fully validated. These cases require further testing before production use.

The current prototypes use synthetic data and are intended for development and evaluation. Further validation is required before real-world deployment.