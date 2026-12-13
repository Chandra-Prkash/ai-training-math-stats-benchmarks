# Production-Mix Optimization — LP Benchmark with Infeasibility/Unboundedness Grader

**Type:** AI-training task design (optimization)
**Skills demonstrated:** linear programming, sensitivity analysis, detecting infeasible/unbounded/degenerate formulations in model-generated optimization code

## Why this project

The job asks evaluators to catch "invalid assumptions" and establish "objective standards for
correct solutions" in optimization tasks. This project builds a small, realistic LP task,
solves it correctly with `scipy.optimize.linprog`, and — critically — includes a **grader that
checks a model's formulation itself**, not just its final numbers: does the model's version of
the problem stay feasible, bounded, and consistent with the stated constraints?

This generalizes the hub-operations optimization intuition from delivery-performance work
(balancing agents/capacity against throughput targets at Instakart) into a formal LP.

## The task (as given to a model)

> A factory makes two products, A and B. Each unit of A takes 2 hours of labor and 3 units of
> raw material; each unit of B takes 4 hours of labor and 2 units of raw material. Available:
> 100 labor-hours and 90 units of material per day. Profit is $20/unit of A and $30/unit of B.
> Formulate and solve the LP that maximizes profit, report the optimal production mix, and
> state which constraints are binding.

## Files

- `solution.py` — builds and solves the LP with `scipy.optimize.linprog`, reports the optimum,
  shadow prices (dual values) via the constraint slacks, and which constraints bind.
- `grader.py` — validates a candidate (model-produced) LP formulation: checks it's feasible,
  bounded, matches the stated coefficients, and that its reported optimum is actually optimal
  (not just feasible) by re-solving and comparing.
- `common_model_errors.md` — catalogue of formulation mistakes models make on LP tasks
  (sign errors on constraints, forgetting non-negativity, confusing max/min direction, reporting
  a feasible-but-suboptimal vertex as the answer).

## How to run

```bash
pip install scipy numpy
python solution.py
python grader.py
```
