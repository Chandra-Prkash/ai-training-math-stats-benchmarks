# Numerical Integration — Stability & Convergence Benchmark

**Type:** AI-training task design (numerical analysis)
**Skills demonstrated:** numerical stability analysis, convergence order verification, identifying when a model-chosen method is inappropriate for a given function

## Why this project

The job explicitly calls out catching **numerical instability** in model-generated code. This
project builds a benchmark that doesn't just check "is the final number close enough" — it
checks whether the model picked an appropriate method at all, by testing method behavior on a
function designed to expose a specific failure mode (a sharp near-singularity).

## The task (as given to a model)

> Numerically estimate `∫ 1/sqrt(x) dx` from 0 to 1 (true value = 2) to at least 4 decimal
> places of accuracy. Report your method, your estimated error, and justify why your method is
> stable for this integrand.

The trap: the integrand has an **integrable singularity at x=0**. A naive fixed-step method
(plain Simpson's/trapezoidal rule evaluated including x=0) will either crash (division by zero)
or converge very slowly / give a misleadingly "confident" wrong answer, while adaptive
quadrature or a substitution handles it correctly.

## Files

- `solution.py` — reference solution using `scipy.integrate.quad` (adaptive quadrature, handles
  the singularity correctly) plus a demonstration of *why* naive fixed-step methods fail here
  (explicit comparison against `scipy.integrate.simpson` on a uniform grid).
- `grader.py` — checks a candidate method: does it error out, does it silently return NaN/Inf,
  does it converge to the true value as step size shrinks, and does it actually achieve the
  accuracy the task demands.
- `common_model_errors.md` — catalogue of numerical-method failures (singularities, stiffness,
  catastrophic cancellation, trusting a method's reported error estimate when a function
  violates the smoothness assumptions it depends on).

## How to run

```bash
pip install scipy numpy
python solution.py
python grader.py
```
