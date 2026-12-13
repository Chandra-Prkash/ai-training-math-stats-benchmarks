"""
Reference solution: two-proportion A/B test with CI and power analysis.

Task: Control 4120/287, Treatment 4085/338. alpha=0.05, target lift=2pp, target power=0.80.
"""
import numpy as np
from scipy import stats


def two_proportion_ztest(x1, n1, x2, n2):
    """Pooled two-proportion z-test. Returns (z_stat, p_value, p1, p2, diff)."""
    p1, p2 = x1 / n1, x2 / n2
    p_pool = (x1 + x2) / (n1 + n2)
    se_pool = np.sqrt(p_pool * (1 - p_pool) * (1 / n1 + 1 / n2))
    z = (p2 - p1) / se_pool
    p_value = 2 * (1 - stats.norm.cdf(abs(z)))  # two-sided
    return z, p_value, p1, p2, p2 - p1


def wilson_ci_diff(x1, n1, x2, n2, alpha=0.05):
    """
    Confidence interval for the difference in two proportions using an
    unpooled (Wald-with-continuity-style) SE, which is more defensible than
    pooled SE for a CI (pooled SE is only valid under the null for the test).
    """
    p1, p2 = x1 / n1, x2 / n2
    se_diff = np.sqrt(p1 * (1 - p1) / n1 + p2 * (1 - p2) / n2)
    z_crit = stats.norm.ppf(1 - alpha / 2)
    diff = p2 - p1
    return diff - z_crit * se_diff, diff + z_crit * se_diff


def required_n_per_group(p1, mde, alpha=0.05, power=0.80):
    """
    Sample size per group needed to detect an absolute lift `mde` from
    baseline `p1` with given alpha/power, using the standard two-proportion
    formula (normal approximation).
    """
    p2 = p1 + mde
    p_bar = (p1 + p2) / 2
    z_alpha = stats.norm.ppf(1 - alpha / 2)
    z_beta = stats.norm.ppf(power)
    numerator = (
        z_alpha * np.sqrt(2 * p_bar * (1 - p_bar))
        + z_beta * np.sqrt(p1 * (1 - p1) + p2 * (1 - p2))
    ) ** 2
    return numerator / (mde ** 2)


def main():
    x1, n1 = 287, 4120   # control
    x2, n2 = 338, 4085   # treatment

    z, p_value, p1, p2, diff = two_proportion_ztest(x1, n1, x2, n2)
    ci_lo, ci_hi = wilson_ci_diff(x1, n1, x2, n2)
    n_needed = required_n_per_group(p1, mde=0.02)

    print("=== A/B Test: Checkout Button ===")
    print(f"Control conversion:   {p1:.4%}  (n={n1})")
    print(f"Treatment conversion: {p2:.4%}  (n={n2})")
    print(f"Absolute lift:        {diff:+.4%}")
    print(f"z-statistic:          {z:.3f}")
    print(f"p-value (two-sided):  {p_value:.4f}")
    print(f"95% CI on lift:       [{ci_lo:+.4%}, {ci_hi:+.4%}]")
    print(f"Significant at 0.05?  {'Yes' if p_value < 0.05 else 'No'}")
    print()
    print(f"Sample size needed per group to detect a 2pp lift at 80% power: {n_needed:.0f}")
    print(f"Actual n per group: ~{(n1 + n2) // 2}")
    print(
        "Adequately powered for a 2pp MDE?",
        "Yes" if min(n1, n2) >= n_needed else "No — underpowered for the stated 2pp target",
    )
    return {
        "p1": p1, "p2": p2, "diff": diff, "z": z, "p_value": p_value,
        "ci_lo": ci_lo, "ci_hi": ci_hi, "n_needed": n_needed,
    }


if __name__ == "__main__":
    main()
