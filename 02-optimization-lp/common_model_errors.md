# Common Model Errors — Linear Programming / Optimization Tasks

| # | Error | Why it's wrong | How the grader catches it |
|---|-------|-----------------|----------------------------|
| 1 | Sign/transcription error converting a word problem into constraint coefficients | Produces a formulation that's internally solvable but answers a *different* problem than the one stated | `formulation_matches_problem` |
| 2 | Confuses max/min direction (forgets `scipy.optimize.linprog` minimizes by default) | Silently solves the *opposite* objective, giving a plausible-looking but wrong optimum | re-solve-and-compare in `grader.py` |
| 3 | Forgets non-negativity bounds | Solver may return a "solution" with negative production quantities, which is meaningless in context | bounds check / `model_formulation_solvable` |
| 4 | Reports a feasible vertex that isn't actually optimal (stopped simplex iterations early, or hand-waved the answer) | Feasible ≠ optimal; many feasible points exist | `reported_matches_own_formulation` and `final_answer_correct` |
| 5 | States which constraints are "binding" without checking slack values | Binding/non-binding claims need to be verified from the solved solution, not assumed from problem structure | manual cross-check against `slack` in `solution.py` |
| 6 | Claims a problem is infeasible/unbounded without actually running a solver to confirm | LLMs sometimes "reason" their way to an incorrect feasibility claim instead of verifying computationally | re-solve-and-compare pattern generalizes to this case |
