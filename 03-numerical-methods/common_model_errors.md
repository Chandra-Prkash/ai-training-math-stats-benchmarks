# Common Model Errors — Numerical Integration / Stability Tasks

| # | Error | Why it's wrong | How the grader catches it |
|---|-------|-----------------|----------------------------|
| 1 | Picks a fixed-step method (trapezoid/Simpson) for an integrand with a singularity or sharp feature | Uniform grids under-resolve regions where the function changes rapidly; error can be large even at high point counts | re-run against `TRUE_VALUE`, not against the model's self-reported error |
| 2 | "Fixes" a division-by-zero by nudging the integration bound by an arbitrary small epsilon | Papers over the crash but doesn't fix the underlying resolution problem; still inaccurate | `meets_accuracy_requirement` |
| 3 | Reports a confident error estimate (e.g. "error ~1e-6") without actually testing convergence | Many fixed-step methods' theoretical error bounds assume smoothness the function doesn't have here | `error_estimate_not_overconfident` — compares *claimed* vs *actual* error |
| 4 | Silently returns NaN/Inf and still reports a "result" | Downstream code consuming this value would propagate the failure invisibly | `ran_without_error` |
| 5 | Verifies convergence only by increasing `n` on the *same* flawed method, never comparing against an independent high-accuracy method or the known true value | Self-consistency isn't correctness; a biased method converges to the wrong answer | grader re-runs and compares to `TRUE_VALUE` directly, not just to the model's own trend |
