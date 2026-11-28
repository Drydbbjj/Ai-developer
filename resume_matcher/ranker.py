
import json
import os


BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

RESUME_FILE = os.path.join(
    BASE_DIR, "data", "resumes", "synthetic_resumes.json"
)

JOB_FILE = os.path.join(
    BASE_DIR, "data", "jobs", "synthetic_jobs.json"
)


def load_data():
    with open(RESUME_FILE, "r", encoding="utf-8") as file:
        resumes = json.load(file)

    with open(JOB_FILE, "r", encoding="utf-8") as file:
        jobs = json.load(file)

    return resumes, jobs


def calculate_match(resume, job):
    matched_skills = set(resume["skills"]) & set(job["required_skills"])
    missing_skills = set(job["required_skills"]) - set(resume["skills"])

    total_skills = len(job["required_skills"])
    skill_score = (len(matched_skills) / total_skills) * 50

    qualification_score = (
        25 if resume["qualification"] == job["required_qualification"]
        else 0
    )

    specialty_score = (
        15 if resume["specialty"] == job["specialty"]
        else 0
    )

    experience_score = (
        10 if resume["experience_years"] >= job["minimum_experience"]
        else 0
    )

    total_score = (
        skill_score
        + qualification_score
        + specialty_score
        + experience_score
    )

    return {
        "candidate_id": resume["candidate_id"],
        "name": resume["name"],
        "match_score": round(total_score, 2),
        "matched_skills": sorted(matched_skills),
        "missing_skills": sorted(missing_skills),
        "qualification_match": qualification_score > 0,
        "specialty_match": specialty_score > 0,
        "experience_years": resume["experience_years"],
        "career_break": resume["career_break"]
    }


def rank_candidates(job, resumes):
    results = [
        calculate_match(resume, job)
        for resume in resumes
    ]

    return sorted(
        results,
        key=lambda candidate: candidate["match_score"],
        reverse=True
    )


def main():
    resumes, jobs = load_data()

    os.makedirs(
        os.path.join(BASE_DIR, "resume_matcher", "results"),
        exist_ok=True
    )

    for job in jobs:
        ranked_candidates = rank_candidates(job, resumes)

        output_file = os.path.join(
            BASE_DIR,
            "resume_matcher",
            "results",
            f"{job['job_id']}_ranking.json"
        )

        with open(output_file, "w", encoding="utf-8") as file:
            json.dump(ranked_candidates, file, indent=4)

        print(f"\nJob: {job['title']}")
        print("-" * 50)

        for candidate in ranked_candidates[:5]:
            print(
                f"{candidate['candidate_id']} | "
                f"{candidate['name']} | "
                f"Score: {candidate['match_score']}%"
            )

    print("\nResume ranking completed successfully.")


if __name__ == "__main__":
    main()
