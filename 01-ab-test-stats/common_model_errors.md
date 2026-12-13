# Common Model Errors — A/B Test / Hypothesis Testing Tasks

Catalogue of failure modes observed when LLMs answer two-proportion inference problems,
written in the format an AI-training task spec would use to brief other evaluators.

| # | Error | Why it's wrong | How the grader catches it |
|---|-------|-----------------|----------------------------|
| 1 | Runs a t-test on the raw conversion counts instead of a proportion test | Counts aren't continuous/normal in the way a t-test assumes; proportions need a z/chi-sq test | `used_correct_test` check |
| 2 | Reports only a point estimate, no confidence interval | A single number hides the uncertainty the task asks for | `reported_ci` check |
| 3 | Uses a pooled SE for the confidence interval (not just the test) | Pooled SE is only valid under H0; CI should use the unpooled SE | `ci_matches` numeric check |
| 4 | Claims "statistically significant" settles the question the task actually asked | The task also asks whether the sample was adequately powered for a *specific* target lift — significance and power-for-a-target-effect are different questions | `addressed_power` / `correct_power_conclusion` |
| 5 | Treats a significant result at the *observed* effect size as proof the design was adequately powered for the *target* effect size | Power is computed relative to a pre-specified MDE, not the effect you happened to observe | `correct_power_conclusion` |
| 6 | One-sided test reported as two-sided (or vice versa) without justification | Changes the p-value and the significance threshold | manual review / p-value mismatch |
