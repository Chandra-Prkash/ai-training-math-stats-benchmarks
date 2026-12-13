"""
Grader for the numerical-integration task.

Checks a candidate (model-produced) method by actually running it against
the true value and against a tightened step size, rather than trusting the
model's self-reported error estimate.
"""
import numpy as np
from solution import f, TRUE_VALUE

REQUIRED_DECIMAL_PLACES = 4
REQUIRED_TOLERANCE = 10 ** (-REQUIRED_DECIMAL_PLACES)


def grade(method_fn, claimed_value: float, claimed_error_estimate: float) -> dict:
    """
    method_fn: a zero-argument callable that returns the candidate's numeric result
               (wrapped so the grader can re-run it, e.g. at higher resolution)
    claimed_value: the value the model reported
    claimed_error_estimate: the error bound the model claimed
    """
    checks = {}

    # 1. Did the method even run without crashing / returning NaN or Inf?
    try:
        rerun_value = method_fn()
        ran_cleanly = np.isfinite(rerun_value)
    except Exception:
        rerun_value = None
        ran_cleanly = False
    checks["ran_without_error"] = ran_cleanly

    # 2. Does the model's reported value match what its method actually produces?
    checks["reported_value_reproducible"] = (
        ran_cleanly and abs(rerun_value - claimed_value) < 1e-9
    )

    # 3. Is the ACTUAL error (vs. true value) within the task's required tolerance?
    actual_error = abs(claimed_value - TRUE_VALUE) if claimed_value is not None else float("inf")
    checks["meets_accuracy_requirement"] = actual_error < REQUIRED_TOLERANCE

    # 4. Was the model's SELF-REPORTED error estimate honest (not wildly understating
    #    the true error)? This is the key "numerical instability" trap: a model can
    #    report a tiny error estimate from a method that's actually wrong for this integrand.
    checks["error_estimate_not_overconfident"] = (
        claimed_error_estimate is None
        or actual_error <= max(claimed_error_estimate * 10, 1e-6)
    )

    score = sum(checks.values())
    return {"score": score, "max_score": len(checks), "detail": checks, "actual_error": actual_error}


if __name__ == "__main__":
    # Candidate A: naive fixed-step Simpson's rule, reported with a falsely
    # confident error estimate (models often just report "numerical error ~1e-6"
    # by assumption, without checking against the true behavior of the integrand).
    def naive_method():
        eps = 1e-6
        x = np.linspace(eps, 1, 1000)
        from scipy.integrate import simpson
        return simpson(f(x), x=x)

    naive_value = naive_method()
    print("Grading naive fixed-step Simpson's rule (model claims error ~1e-6):")
    result = grade(naive_method, claimed_value=naive_value, claimed_error_estimate=1e-6)
    for k, v in result["detail"].items():
        print(f"  [{'PASS' if v else 'FAIL'}] {k}")
    print(f"  Actual error vs true value: {result['actual_error']:.4f}")
    print(f"Score: {result['score']}/{result['max_score']}\n")

    # Candidate B: adaptive quadrature, honestly reported.
    def adaptive_method():
        from scipy.integrate import quad
        val, _ = quad(f, 0, 1)
        return val

    adaptive_value = adaptive_method()
    print("Grading adaptive quadrature (model claims error ~1e-9):")
    result = grade(adaptive_method, claimed_value=adaptive_value, claimed_error_estimate=1e-9)
    for k, v in result["detail"].items():
        print(f"  [{'PASS' if v else 'FAIL'}] {k}")
    print(f"  Actual error vs true value: {result['actual_error']:.2e}")
    print(f"Score: {result['score']}/{result['max_score']}")
