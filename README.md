# AI-Training Task Benchmarks — Mathematics & Statistics

Three self-contained benchmark tasks, each built in the format an AI-training/model-evaluation
project actually uses: a **task prompt**, a **verified reference solution**, and an **automated
grading rubric** that scores a model's answer and explains *why* it's right or wrong.

Built to demonstrate the specific skill set this role asks for: writing challenging technical
tasks, producing reproducible reference solutions, and catching logical errors, invalid
assumptions, or numerical instability in model-generated work — rather than just "can write
correct code."

| Project | Domain | Core failure mode it's designed to catch |
|---|---|---|
| [`01-ab-test-stats`](01-ab-test-stats/) | Statistics / hypothesis testing | Treating statistical significance as proof of adequate power for a *stated* target effect |
| [`02-optimization-lp`](02-optimization-lp/) | Linear programming / optimization | Silent transcription errors that produce an internally-consistent but wrong formulation |
| [`03-numerical-methods`](03-numerical-methods/) | Numerical analysis | Overconfident self-reported error estimates on methods that aren't actually stable for the given function |

All code is pure Python (NumPy / SciPy), runs with no external services, and every result quoted
in each README was verified by executing `solution.py` and `grader.py` directly — nothing here
is a hypothetical.

## Background

Built by Chandra Prakash — B.Sc. Mathematical Computing (in progress), with hands-on AI model
evaluation experience (126 completed tasks ranking/grading model outputs for accuracy and
reasoning quality) and applied Python/Pandas data-analysis experience in a production
delivery-operations setting. Full background: see the portfolio site linked from the GitHub
profile README.
