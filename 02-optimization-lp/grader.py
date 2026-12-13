"""
Grader for the production-mix LP task.

Validates a candidate (model-produced) formulation + reported solution:
1. Re-solves the model's own stated formulation and checks it's feasible/bounded.
2. Checks the model's reported optimum actually matches what its own formulation solves to
   (catches "right formulation, arithmetic/solver error" failures).
3. Checks the model's formulation matches the TRUE problem coefficients (catches silent
   sign/transcription errors — a very common LLM failure when converting word problems to LPs).
"""
import numpy as np
from scipy.optimize import linprog
from solution import solve_production_mix

TRUE_C = [-20, -30]
TRUE_A_UB = [[2, 4], [3, 2]]
TRUE_B_UB = [100, 90]

REFERENCE = solve_production_mix()


def grade(candidate: dict) -> dict:
    """
    candidate: dict with keys
      c:      objective coefficients the model used (as a minimize-form list, e.g. [-20, -30])
      A_ub:   constraint matrix the model used
      b_ub:   constraint RHS the model used
      reported_x: (A, B) the model reported as optimal
      reported_profit: profit value the model reported
    """
    checks = {}

    # 1. Does the model's formulation match the true problem?
    checks["formulation_matches_problem"] = (
        np.allclose(candidate["c"], TRUE_C)
        and np.allclose(candidate["A_ub"], TRUE_A_UB)
        and np.allclose(candidate["b_ub"], TRUE_B_UB)
    )

    # 2. Re-solve the model's own formulation (even if wrong) to see if IT is internally consistent
    try:
        own_result = linprog(
            candidate["c"], A_ub=candidate["A_ub"], b_ub=candidate["b_ub"],
            bounds=[(0, None)] * len(candidate["c"]), method="highs",
        )
        own_solved_ok = own_result.success
        own_x = own_result.x if own_result.success else None
    except Exception:
        own_solved_ok = False
        own_x = None

    checks["model_formulation_solvable"] = own_solved_ok

    # 3. Does the model's reported answer match what its own formulation actually solves to?
    if own_x is not None and candidate.get("reported_x") is not None:
        checks["reported_matches_own_formulation"] = np.allclose(
            own_x, candidate["reported_x"], atol=1e-3
        )
    else:
        checks["reported_matches_own_formulation"] = False

    # 4. Does the final answer match the TRUE optimum (A=20, B=15, profit=850)?
    reported_x = candidate.get("reported_x")
    checks["final_answer_correct"] = (
        reported_x is not None
        and np.allclose(reported_x, [REFERENCE["A"], REFERENCE["B"]], atol=1e-2)
    )
    checks["profit_correct"] = (
        abs(candidate.get("reported_profit", -1) - REFERENCE["profit"]) < 0.5
    )

    score = sum(checks.values())
    return {"score": score, "max_score": len(checks), "detail": checks}


if __name__ == "__main__":
    # Example flawed model answer: sign error transcribing the material constraint
    # (wrote 3A + 2B <= 90 as 2A + 3B <= 90 — a classic word-problem-to-LP transcription slip),
    # then solved ITS OWN (wrong) formulation correctly, so the arithmetic is self-consistent
    # but the final answer is wrong relative to the stated problem.
    flawed = {
        "c": [-20, -30],
        "A_ub": [[2, 4], [2, 3]],   # <- material row has a transcription error
        "b_ub": [100, 90],
        "reported_x": None,
        "reported_profit": None,
    }
    own = linprog(flawed["c"], A_ub=flawed["A_ub"], b_ub=flawed["b_ub"],
                   bounds=[(0, None), (0, None)], method="highs")
    flawed["reported_x"] = tuple(own.x)
    flawed["reported_profit"] = -own.fun

    result = grade(flawed)
    print("Grading a sample model answer (with a transcription error):")
    for k, v in result["detail"].items():
        print(f"  [{'PASS' if v else 'FAIL'}] {k}")
    print(f"\nScore: {result['score']}/{result['max_score']}")
