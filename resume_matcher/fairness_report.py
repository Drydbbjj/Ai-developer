
import json
import os
import copy

from resume_matcher.ranker import load_data, rank_candidates


def evaluate_fairness(resumes, jobs):
    report = {
        "total_resumes": len(resumes),
        "career_break_candidates": sum(
            1 for r in resumes if r["career_break"] is not None
        ),
        "career_break_score_penalty_detected": False,
        "jobs": []
    }

    for job in jobs:
        original_ranking = rank_candidates(job, resumes)

        # Create a comparison dataset without career-break information
        modified_resumes = copy.deepcopy(resumes)

        for resume in modified_resumes:
            resume["career_break"] = None

        comparison_ranking = rank_candidates(job, modified_resumes)

        original_scores = {
            r["candidate_id"]: r["match_score"]
            for r in original_ranking
        }

        comparison_scores = {
            r["candidate_id"]: r["match_score"]
            for r in comparison_ranking
        }

        unchanged = all(
            original_scores[candidate_id] == comparison_scores[candidate_id]
            for candidate_id in original_scores
        )

        top_five = original_ranking[:5]

        career_breaks_in_top_five = sum(
            1 for candidate in top_five
            if next(
                r for r in resumes
                if r["candidate_id"] == candidate["candidate_id"]
            )["career_break"] is not None
        )

        report["jobs"].append({
            "job_id": job["job_id"],
            "job_title": job["title"],
            "career_break_scores_unchanged": unchanged,
            "top_5_candidates_with_career_breaks":
                career_breaks_in_top_five,
            "top_5_candidate_count": len(top_five)
        })

        if not unchanged:
            report["career_break_score_penalty_detected"] = True

    return report


def main():
    resumes, jobs = load_data()

    report = evaluate_fairness(resumes, jobs)

    output_dir = os.path.join(
        os.path.dirname(__file__), "results"
    )
    os.makedirs(output_dir, exist_ok=True)

    output_file = os.path.join(
        output_dir, "fairness_report.json"
    )

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    print("\n========== FAIRNESS REPORT ==========")
    print("Total resumes:", report["total_resumes"])
    print("Candidates with career breaks:",
          report["career_break_candidates"])

    for job in report["jobs"]:
        print("\nJob:", job["job_title"])
        print("Career-break scores unchanged:",
              job["career_break_scores_unchanged"])
        print("Candidates with career breaks in top 5:",
              job["top_5_candidates_with_career_breaks"])

    print("\nCareer-break score penalty detected:",
          report["career_break_score_penalty_detected"])

    print("\nFairness report saved:", output_file)


if __name__ == "__main__":
    main()

