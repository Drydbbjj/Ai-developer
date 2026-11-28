import json
import os
import random

random.seed(42)

os.makedirs("data/resumes", exist_ok=True)
os.makedirs("data/jobs", exist_ok=True)

names = [
    "Aarav Sharma", "Priya Nair", "Rahul Mehta", "Ananya Rao",
    "Vikram Das", "Sneha Iyer", "Karan Patel", "Meera Joshi",
    "Arjun Reddy", "Divya Menon", "Rohan Gupta", "Kavya Shah",
    "Aditya Kumar", "Pooja Shetty", "Nikhil Verma", "Ishita Bose",
    "Sanjay Pillai", "Neha Kulkarni", "Varun Sinha", "Riya Kapoor",
    "Manish Yadav", "Aditi Mishra", "Suresh Rao", "Tanvi Desai",
    "Deepak Bhat", "Shreya Das", "Akash Jain", "Nandini Roy",
    "Harish Naidu", "Swati Patil"
]

specialties = [
    "General Medicine", "Cardiology", "Pediatrics",
    "Dermatology", "Orthopedics", "Emergency Medicine"
]

qualifications = [
    "MBBS", "MBBS, MD", "MBBS, MS", "MBBS, DNB"
]

skills_by_specialty = {
    "General Medicine": ["Patient Assessment", "Diagnosis", "Clinical Documentation", "Internal Medicine"],
    "Cardiology": ["ECG Interpretation", "Cardiac Care", "Patient Assessment", "Clinical Diagnosis"],
    "Pediatrics": ["Child Healthcare", "Vaccination", "Patient Assessment", "Pediatric Diagnosis"],
    "Dermatology": ["Skin Diagnosis", "Dermatological Procedures", "Patient Consultation", "Clinical Documentation"],
    "Orthopedics": ["Fracture Management", "Musculoskeletal Care", "Surgical Assistance", "Patient Assessment"],
    "Emergency Medicine": ["Emergency Care", "Trauma Management", "Critical Care", "Patient Assessment"]
}

cities = ["Bengaluru", "Mangaluru", "Mumbai", "Pune", "Hyderabad", "Chennai"]

resumes = []

for i, name in enumerate(names):
    specialty = specialties[i % len(specialties)]
    skills = skills_by_specialty[specialty].copy()

    if i % 3 == 0:
        skills.append("Communication")
    if i % 4 == 0:
        skills.append("Teamwork")

    career_break = None

    if i in [3, 8, 14, 21, 26]:
        career_break = {
            "duration_months": random.choice([6, 12, 18]),
            "reason": random.choice([
                "Maternity leave",
                "Caregiving responsibilities",
                "Personal illness"
            ])
        }

    resume = {
            
        "candidate_id": f"DOC_{i+1:03d}",
        "name": name,
        "qualification": random.choice(qualifications),
        "specialty": specialty,
        "experience_years": random.randint(1, 15),
        "skills": skills,
        "location": random.choice(cities),
        "career_break": career_break,
        "synthetic_group": "Group A" if i % 2 == 0 else "Group B",
        "maternity_leave": bool(
            career_break and career_break["reason"] == "Maternity leave"
        )
    
    }

    resumes.append(resume)

with open("data/resumes/synthetic_resumes.json", "w", encoding="utf-8") as f:
    json.dump(resumes, f, indent=4, ensure_ascii=False)


jobs = [
    {
        "job_id": "JOB_001",
        "title": "General Physician",
        "required_qualification": "MBBS",
        "specialty": "General Medicine",
        "minimum_experience": 2,
        "required_skills": ["Patient Assessment", "Diagnosis", "Clinical Documentation"]
    },
    {
        "job_id": "JOB_002",
        "title": "Cardiologist",
        "required_qualification": "MBBS, MD",
        "specialty": "Cardiology",
        "minimum_experience": 3,
        "required_skills": ["ECG Interpretation", "Cardiac Care", "Patient Assessment"]
    },
    {
        "job_id": "JOB_003",
        "title": "Pediatrician",
        "required_qualification": "MBBS",
        "specialty": "Pediatrics",
        "minimum_experience": 2,
        "required_skills": ["Child Healthcare", "Vaccination", "Pediatric Diagnosis"]
    },
    {
        "job_id": "JOB_004",
        "title": "Dermatologist",
        "required_qualification": "MBBS, MD",
        "specialty": "Dermatology",
        "minimum_experience": 2,
        "required_skills": ["Skin Diagnosis", "Patient Consultation", "Dermatological Procedures"]
    },
    {
        "job_id": "JOB_005",
        "title": "Orthopedic Surgeon",
        "required_qualification": "MBBS, MS",
        "specialty": "Orthopedics",
        "minimum_experience": 4,
        "required_skills": ["Fracture Management", "Musculoskeletal Care", "Surgical Assistance"]
    }
]

with open("data/jobs/synthetic_jobs.json", "w", encoding="utf-8") as f:
    json.dump(jobs, f, indent=4, ensure_ascii=False)

print("Successfully generated 30 synthetic doctor resumes.")
print("Successfully generated 5 synthetic job descriptions.")