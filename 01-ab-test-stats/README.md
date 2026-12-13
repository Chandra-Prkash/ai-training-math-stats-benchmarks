# A/B Test Evaluation Task — Statistical Inference Benchmark

**Type:** AI-training task design (statistics)
**Skills demonstrated:** hypothesis testing, confidence intervals, power analysis, rubric design for grading model outputs

## Why this project

This simulates exactly the kind of deliverable an AI-training project asks for: a **task prompt**, a **correct reference solution**, and an **objective grading rubric** that can catch a model's statistical mistakes (wrong test, ignored variance, unjustified significance claims, etc.).

It builds directly on real A/B-testing and response-evaluation work done at Outlier (ranking model outputs for accuracy and reasoning quality), applied here to a quantitative/statistical domain instead of writing.

## The task (as given to a model)

> A product team ran an A/B test on a checkout button. Control: 4,120 visitors, 287 conversions.
> Treatment: 4,085 visitors, 338 conversions. Determine whether the treatment significantly
> improves conversion rate at α = 0.05, report the effect size with a confidence interval, and
> state whether the sample size was adequate to detect a 2-percentage-point lift with 80% power.

## Files

- `solution.py` — reference solution: two-proportion z-test, Wilson confidence interval, and a
  post-hoc + a priori power calculation.
- `grader.py` — automated rubric that scores any model-produced answer against the reference
  values and flags common statistical errors (wrong test, no CI, overstated certainty, skipping
  the power/sample-size check the prompt explicitly asks for).
- `common_model_errors.md` — catalogue of the mistakes AI models typically make on this class of
  problem, written the way a task spec for an AI-training platform would document them.

## How to run

```bash
pip install numpy scipy statsmodels
python solution.py
python grader.py
```
