# Tool review: `research-certificates` (review 3)

**Verdict: pass.** Reviewer: "Review the pipeline and records tools".
Reviewed at `e9255f3` (fix `3715c43`; answer to
[review 2](research-certificates-review-2.md)).

**Cause.** The builder measured it: the three transcripts print floats
from sparse solves, whose last digits depend on the number of OpenBLAS
threads and on the CPU kernel it picks. That accounts for a result that
matched in one container and not on the runner.

**Fix.** Every Julia stage now runs as `env OPENBLAS_NUM_THREADS=1
OPENBLAS_CORETYPE=Prescott julia …`. The research scripts are untouched,
and they stay research inputs.

**Checked.**

- This thread rebuilt all 11 research stages in a clean export under
  Julia **1.10.5**. All of them matched the stored transcripts, with 0
  files differing (3 min 47 s).
- CI run 17 (`3089015`) did the same under Julia **1.10.14**, with
  `VERIFY_REQUIRE_ALL=1`, and also got 0 errors.

So the transcripts now reproduce across two machines and two patch
releases.

**Residual (to state, W9).** The pin fixes OpenBLAS's threading and kernel
choice only. A different architecture, such as ARM, or a Julia minor
version that changes the sparse solver could still move a printed digit.
CI on the pinned 1.10.14 is the arbiter, and a change of runner shows up
there as a red `--full`.
