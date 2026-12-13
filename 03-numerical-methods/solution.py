"""
Reference solution: integrate 1/sqrt(x) from 0 to 1 (true value = 2).

Demonstrates:
  1. Adaptive quadrature (scipy.integrate.quad) correctly handles the singularity.
  2. A naive fixed-step method (Simpson's rule on a uniform grid including x=0)
     fails -- either by evaluating 1/sqrt(0) directly, or by converging far
     too slowly / inaccurately for an integrand that isn't smooth at the boundary.
"""
import numpy as np
from scipy.integrate import quad, simpson

TRUE_VALUE = 2.0


def f(x):
    return 1.0 / np.sqrt(x)


def adaptive_quadrature():
    """Correct approach: scipy's adaptive quad handles the integrable singularity."""
    value, error_estimate = quad(f, 0, 1)
    return value, error_estimate


def naive_fixed_step(n_points=1000):
    """
    Naive approach a model might reach for: uniform grid + Simpson's rule.
    This either throws (division by zero at x=0) or, if the model 'fixes' it
    by nudging the left endpoint slightly (e.g. starting at 1e-10), produces
    a result that LOOKS converged but is still far off because the function's
    steep slope near 0 is poorly resolved by a uniform grid.
    """
    eps = 1e-6  # naive fix for the singularity -- insufficient
    x = np.linspace(eps, 1, n_points)
    y = f(x)
    return simpson(y, x=x)


def main():
    adaptive_val, adaptive_err = adaptive_quadrature()
    naive_val = naive_fixed_step()

    print("=== Numerical Integration: ∫ 1/sqrt(x) dx, 0 to 1 ===")
    print(f"True value: {TRUE_VALUE}")
    print(f"Adaptive quadrature (scipy.quad): {adaptive_val:.6f}  (reported error est: {adaptive_err:.2e})")
    print(f"  Actual error: {abs(adaptive_val - TRUE_VALUE):.2e}")
    print(f"Naive uniform-grid Simpson's rule (n=1000, eps=1e-6): {naive_val:.6f}")
    print(f"  Actual error: {abs(naive_val - TRUE_VALUE):.2e}")
    print()
    print("Conclusion: adaptive quadrature meets the 4-decimal-place accuracy requirement;")
    print("the naive fixed-step method does not, despite using 1000 points, because it")
    print("doesn't concentrate evaluation points near the singularity at x=0.")

    return {
        "true_value": TRUE_VALUE,
        "adaptive_val": adaptive_val,
        "adaptive_err_actual": abs(adaptive_val - TRUE_VALUE),
        "naive_val": naive_val,
        "naive_err_actual": abs(naive_val - TRUE_VALUE),
    }


if __name__ == "__main__":
    main()
