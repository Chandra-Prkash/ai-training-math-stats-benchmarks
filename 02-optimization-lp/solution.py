"""
Reference solution: production-mix LP.

maximize   20*A + 30*B
subject to  2*A + 4*B <= 100   (labor)
            3*A + 2*B <= 90    (material)
            A, B >= 0
"""
import numpy as np
from scipy.optimize import linprog


def solve_production_mix():
    # linprog minimizes by default -> negate objective to maximize
    c = [-20, -30]
    A_ub = [[2, 4], [3, 2]]
    b_ub = [100, 90]
    bounds = [(0, None), (0, None)]

    result = linprog(c, A_ub=A_ub, b_ub=b_ub, bounds=bounds, method="highs")
    if not result.success:
        raise RuntimeError(f"LP failed to solve: {result.message}")

    A_opt, B_opt = result.x
    profit = -result.fun

    slack = np.array(b_ub) - A_ub @ result.x
    binding = [i for i, s in enumerate(slack) if abs(s) < 1e-7]

    constraint_names = {0: "labor (100 hrs)", 1: "material (90 units)"}

    return {
        "A": A_opt,
        "B": B_opt,
        "profit": profit,
        "slack": slack,
        "binding_constraints": [constraint_names[i] for i in binding],
        "success": result.success,
    }


def main():
    r = solve_production_mix()
    print("=== Production-Mix LP ===")
    print(f"Optimal A: {r['A']:.3f} units")
    print(f"Optimal B: {r['B']:.3f} units")
    print(f"Max profit: ${r['profit']:.2f}")
    print(f"Slack (labor, material): {r['slack']}")
    print(f"Binding constraints: {r['binding_constraints']}")
    return r


if __name__ == "__main__":
    main()
