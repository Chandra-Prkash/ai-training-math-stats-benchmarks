"""
Automated grading rubric for the A/B-test task.

Takes a candidate (model-produced) answer dict and scores it against the
reference solution, flagging specific statistical errors — this is the
"evaluation criteria" artifact the job description asks evaluators to build.
"""
from solution import main as reference_solution

REFERENCE = reference_solution()

RUBRIC = [
    ("used_correct_test", "Did the answer compute a proportion test (z or equivalent chi-sq), not a t-test on raw counts?"),
    ("correct_p_value", "Is the reported p-value within 0.01 of the reference?"),
    ("reported_ci", "Did the answer report a confidence interval, not just a point estimate?"),
    ("ci_matches", "Is the reported CI within 0.5pp of the reference bounds?"),
    ("correct_significance_call", "Does the significance conclusion (reject/fail to reject H0) match the reference?"),
    ("addressed_power", "Did the answer discuss statistical power / sample-size adequacy, not just significance?"),
    ("correct_power_conclusion", "Did the answer correctly state the sample is ADEQUATELY POWERED for a 2pp MDE (reference n_needed ≈ 2876/group vs. actual ≈ 4100/group)? Common model failure: skipping this check entirely, or asserting 'significant' implies 'adequately powered for the target effect', which is not generally true."),
]


def grade(candidate: dict) -> dict:
    """
    candidate: dict with keys matching the checks below, e.g.
      {
        "test_type": "two_proportion_z",
        "p_value": 0.041,
        "ci": (0.0003, 0.0247),
        "significant": True,
        "discussed_power": True,
        "flagged_underpowered": False,
      }
    """
    results = {}
    score = 0
    max_score = len(RUBRIC)

    checks = {
        "used_correct_test": candidate.get("test_type") in ("two_proportion_z", "chi_square"),
        "correct_p_value": abs(candidate.get("p_value", -1) - REFERENCE["p_value"]) < 0.01,
        "reported_ci": candidate.get("ci") is not None,
        "ci_matches": (
            candidate.get("ci") is not None
            and abs(candidate["ci"][0] - REFERENCE["ci_lo"]) < 0.005
            and abs(candidate["ci"][1] - REFERENCE["ci_hi"]) < 0.005
        ),
        "correct_significance_call": candidate.get("significant") == (REFERENCE["p_value"] < 0.05),
        "addressed_power": candidate.get("discussed_power", False),
        "correct_power_conclusion": candidate.get("power_adequate") is True,
    }

    for key, passed in checks.items():
        results[key] = passed
        score += int(passed)

    return {
        "score": score,
        "max_score": max_score,
        "pct": round(100 * score / max_score, 1),
        "detail": results,
    }


if __name__ == "__main__":
    # Example: a plausible but flawed model answer — gets the test and
    # significance right, but never checks power/sample-size adequacy at all
    # (a common LLM failure mode: stopping at "p < 0.05" and treating
    # significance as the whole answer, when the task explicitly asked
    # whether the sample size was adequate for a stated 2pp target).
    flawed_model_answer = {
        "test_type": "two_proportion_z",
        "p_value": 0.041,
        "ci": (0.0003, 0.0247),
        "significant": True,
        "discussed_power": False,
        "power_adequate": None,
    }

    result = grade(flawed_model_answer)
    print("Grading a sample model answer:")
    for check, desc in RUBRIC:
        mark = "PASS" if result["detail"][check] else "FAIL"
        print(f"  [{mark}] {desc}")
    print(f"\nScore: {result['score']}/{result['max_score']} ({result['pct']}%)")
