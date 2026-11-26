# Tool review: `pipeline` (review 4)

**Verdict: pass.** Reviewer: "Review the pipeline and records tools".
Reviewed at `0d7503f`, which answers [review 3](pipeline-review-3.md) F1.
The workflow installs Julia 1.10 (`julia-actions/setup-julia@v2`).
`verify.py --full` runs with `VERIFY_REQUIRE_ALL=1`, so a recorded stage
that cannot be rebuilt is an error on CI, not a warning. The change to
`verify.py` is that one line. CI run 6, the first with Julia, failed on
three research transcripts that do not reproduce there. The gate did what
it should: it caught them (research-certificates review 2).
