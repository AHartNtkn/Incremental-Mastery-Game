# Tool review 29: pipeline (unit reuse by trace, note 114 round 2)

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** 73af03be: `procedure/resume.py`, `procedure/tests/test_pipeline.py`, grade 4's
`pipeline.json` (traces declared as outputs) and `tools/rank.py`; against `procedure/verify.py` as it
stands; probed in a scratch worktree of 73af03be, never on main
**Governing:** note 114 §3, §4 R2, §7; pipeline review 28; workflow-correction.md W1, W8, W9
**Verdict:** fail (F4: a clean rebuild can never reproduce the declared trace outputs)

The tool's own tests pass: `test_pipeline.py`, 42 of 42.

## Review 28's findings are closed

Each of review 28's probes was rerun on 73af03be as one unit: a module-level data read, a class
under a module-level `try`, and a pool worker reading a file.

```
fork  base    kept: True
spawn base    kept: False   (written untraced: "a process started by fork_exec")
fork  F1      kept: False   (the file read at import changed)
fork  reset   kept: True    (the file put back)
fork  F2      kept: False   (the method under `try` changed)
fork  worker  kept: False   (the worker's file changed)
```

- F1: `from_import` now looks only at the immediate caller.
- F2: `walk` reaches every def not inside a function, and the skeleton strips exactly those bodies.
- F3: `fork_exec` is wrapped, and a pool that takes the default start method in a unit is forked.

The other round 2 changes keep soundness:
- The trace is written beside the record and names the record's hash. It is unlinked before the
  record is written, so a run cut off between the two writes leaves no trace.
- The working directory and `PIPELINE_` variables are in the trace.
- An extension module is hashed by content.

## Finding

**F4 (blocking). `verify.py --full` cannot reproduce `traces/certificates/*.json` or
`traces/ranks/*.json`, which 73af03be declares as outputs of grade 4's certify and rank stages.**
W8 requires the review's clean rebuild, and note 114 §5 relies on it for the residuals. Two causes,
each enough on its own:

1. `verify.run_stage` runs commands without `PIPELINE_INPUTS_DIGEST`, so every unit in the rebuild is
   "outside the pipeline". `_unit_main` unlinks the trace that `export_head` copied in, and writes none.
   Probe: one unit computed with the digest set (trace written), then again without it:
   `trace exists: False`. The rebuilt export therefore lacks every trace the stored tree has, and
   `reproduce` reports all of them as differing.
2. Even with the digest set, a trace names absolute paths outside the repository. `pathlib.resolve()`
   stats each ancestor of the checkout, and these are recorded under `stats`. Probe:
   `['/tmp', '/tmp/claude-0', '/tmp/claude-0/-home-user', …]`. An export in a temporary folder
   writes different bytes.

This is reached by ordinary use: the first `verify --full` after the grade 4 certify run reports about
100 certify traces and 40 rank traces as a rebuild difference. That run is the one this review owes.

The builder chooses the fix. One shape leaves every stored trace valid, so the grade 4 run need not wait
for it: `verify` treats a stage's trace files as provenance rather than reproducible outputs (as it
already does for the ledger) and does not compare them. A fix that instead changes what a trace records,
such as dropping paths outside the repository, makes every trace written before it stop matching. The
run would then recompute once more, so in that case the run should wait.

## Not yet done: `verify.py --full`

The grade 4 chain has not run under note 114 (certify and rank are stale on main at 73af03be), and F4
would fail the rebuild in any case. It is owed in the round that reviews F4's fix, after the chain
lands.
