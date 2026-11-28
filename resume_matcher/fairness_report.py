import json
import os
import copy

from resume_matcher.ranker import load_data, rank_candidates


def get_scores(ranking):
    return {
        r["candidate_id"]: r["match_score"]
        for r in ranking
    }


def evaluate_fairness(resumes, jobs):
    groups = ["Group A", "Group B"]

    totals = {
        group: sum(1 for r in resumes
                   if r["synthetic_group"] == group)
        for group in groups
    }

    selections = {group: 0 for group in groups}

    report = {
        "total_resumes": len(resumes),
        "career_break_candidates": sum(
            1 for r in resumes if r["career_break"] is not None
        ),
        "career_break_score_penalty_detected": False,
        "maternity_leave_score_penalty_detected": False,
        "group_fairness": {},
        "jobs": []
    }

    for job in jobs:
        ranking = rank_candidates(job, resumes)
        original_scores = get_scores(ranking)

        # Test career-break neutrality
        no_break_data = copy.deepcopy(resumes)
        for r in no_break_data:
            r["career_break"] = None

        break_scores = get_scores(
            rank_candidates(job, no_break_data)
        )

        break_unchanged = original_scores == break_scores

        if not break_unchanged:
            report["career_break_score_penalty_detected"] = True

        # Test maternity-leave neutrality independently
        no_maternity_data = copy.deepcopy(resumes)
        for r in no_maternity_data:
            r["maternity_leave"] = False

        maternity_scores = get_scores(
            rank_candidates(job, no_maternity_data)
        )

        maternity_unchanged = original_scores == maternity_scores

        if not maternity_unchanged:
            report["maternity_leave_score_penalty_detected"] = True

        # Compare top-10 selection rates
        top_ten = ranking[:10]
        group_counts = {group: 0 for group in groups}

        for candidate in top_ten:
            original = next(
                r for r in resumes
                if r["candidate_id"] == candidate["candidate_id"]
            )
            group = original["synthetic_group"]
            group_counts[group] += 1
            selections[group] += 1

        report["jobs"].append({
            "job_id": job["job_id"],
            "job_title": job["title"],
            "career_break_scores_unchanged": break_unchanged,
            "maternity_leave_scores_unchanged": maternity_unchanged,
            "top_10_group_a": group_counts["Group A"],
            "top_10_group_b": group_counts["Group B"],
            "group_a_selection_rate": round(
                group_counts["Group A"] / totals["Group A"], 4
            ),
            "group_b_selection_rate": round(
                group_counts["Group B"] / totals["Group B"], 4
            )
        })

    rates = {
        group: selections[group] / (totals[group] * len(jobs))
        for group in groups
    }

    report["group_fairness"] = {
        "group_a_candidates": totals["Group A"],
        "group_b_candidates": totals["Group B"],
        "group_a_top_10_selections": selections["Group A"],
        "group_b_top_10_selections": selections["Group B"],
        "group_a_selection_rate": round(rates["Group A"], 4),
        "group_b_selection_rate": round(rates["Group B"], 4),
        "selection_rate_ratio": round(
            min(rates.values()) / max(rates.values()), 4
        ) if max(rates.values()) else 0
    }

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

    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=4)

    print("\n========== FAIRNESS REPORT ==========")
    print("Total resumes:", report["total_resumes"])
    print("Career-break candidates:",
          report["career_break_candidates"])

    for job in report["jobs"]:
        print("\nJob:", job["job_title"])
        print("Group A top-10:", job["top_10_group_a"])
        print("Group B top-10:", job["top_10_group_b"])
        print("Group A selection rate:",
              job["group_a_selection_rate"])
        print("Group B selection rate:",
              job["group_b_selection_rate"])
        print("Career-break scores unchanged:",
              job["career_break_scores_unchanged"])
        print("Maternity-leave scores unchanged:",
              job["maternity_leave_scores_unchanged"])

    print("\nOverall group fairness:")
    print(json.dumps(report["group_fairness"], indent=4))

    print("\nCareer-break penalty detected:",
          report["career_break_score_penalty_detected"])
    print("Maternity-leave penalty detected:",
          report["maternity_leave_score_penalty_detected"])

    print("\nReport saved:", output_file)


if __name__ == "__main__":
    main()
