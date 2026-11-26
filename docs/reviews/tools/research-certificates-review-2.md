# Tool review: `research-certificates` (review 2)

**Verdict: fail.** Reviewer: "Review the pipeline and records tools".
This review supersedes the pass in [review 1](research-certificates-review-1.md).
That pass rested on a rebuild on one machine.

**F1. Three Julia stages do not reproduce on CI.** CI run 6
(`0d7503f`, Julia 1.10 from `setup-julia`, clean export) reported:

- `research/fsrs-average-gain`: `runs/fsrs-average-gain.out` differs;
- `research/fsrs-high-price`: `runs/fsrs-high-price.out` differs;
- `research/fsrs-stopped-comparison`: `runs/fsrs-stopped-comparison.out`
  differs.

Run 7 failed the same way. In this thread's container all three matched
byte for byte under Julia 1.10.5. The transcripts therefore depend on the
platform: the patch release, the CPU or the floating-point library. The
stages declare themselves reproducible (the default), but they are
reproducible only on one machine. That is the stale-or-edited signal
`--full` exists to give, and here it fires on honest runs.

What would fix it is the builder's choice, by W5 at the step that let it
through:

- Have the scripts print only what they certify (the asserted bounds,
  rounded outward) rather than raw floating-point values. The transcript
  is then the same wherever the assertions hold.
- Or pin the Julia patch version in both the stage's `requires` and the
  workflow, and state the CPU dependence as a residual.
- Or declare the stages `"reproducible": false` and rely on the assertions
  passing. That is the weakest option, because `--full` would then compare
  nothing for them.

The rest of review 1 stands.
