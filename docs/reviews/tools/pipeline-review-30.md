# Tool review 30: pipeline (unit reuse by trace, note 114 round 3)

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** 4d2e7d52: `procedure/resume.py`, `procedure/verify.py` (`reproduce`),
`procedure/tests/test_pipeline.py`; probed in scratch worktrees of 4d2e7d52, never on main
**Governing:** note 114 §3 (Theorem 1's base case), §4 R2, §5; pipeline reviews 28–29;
workflow-correction.md W1, W8, W9
**Verdict:** fail (G1, G2: start-up code and a module's bytes read through its loader are not traced)

The tool's own tests pass: `test_pipeline.py`, 44 of 44.

## Review 29's F4 is closed

`reproduce` no longer compares files under `<pipeline>/traces/`, and still compares the records. A
trace no longer names folders above the checkout. The `stats` of a probe unit hold no absolute path
now; before the fix they held `/tmp`, `/tmp/claude-0`, …. A hand edit of a trace is still reported
by plain `verify`, because traces stay declared outputs with ledger hashes. A wrong reuse still shows
in `--full`, because the records are compared.

## Earlier probes, rerun on 4d2e7d52

All of these are one unit, in a scratch worktree:

```
fork     base      kept: True
spawn    base      kept: False   (untraced: fork_exec)
fork     F1        kept: False   (file read at import changed)
fork     F2        kept: False   (method under `try` changed)
fork     worker    kept: False   (pool worker's file changed)
fork     pkgutil   kept: False   (package data file read by get_data changed)
fork     env       kept: False   (LANG and PYTHONOPTIMIZE set)
fork     reset     kept: True
```

**One grade 4 family, end to end.** `forms_compare` was run through `resume.compute` in pipeline
mode in a clean worktree. Its record equals `certify()` run directly in one process, and `kept`
then answers True in 0.22 s. It differs from the stored certificate in `least_evidence` and
`ineligible`. That difference comes from a088002e, the note 104 change the pending grade 4 run is
for, and not from reuse.

## Findings

Theory review 6 (reader B, round 3) reported both of these. I checked each independently against
the tool.

**G1 (blocking). Code that `site` runs before the watch starts is not in the trace.** The base case
of Theorem 1 needs the two interpreters to start equal, but the trace covers only the executable and
the `PYTHON*`, `LANG`, `LANGUAGE` and `LC_*` variables. This interpreter runs start-up code that the
trace does not cover:

- `/usr/local/lib/python3.13/sitecustomize.py`, added by the sandbox image and not part of Python. It
  installs a `zlib` finder and reads `SANDBOX_PYTHON_HUGE_PAGES`. It sits in the stdlib folder, so
  `stdlib()` counts it as covered by `sys.version`, which it is not.
- Three `.pth` files in the site folders.
- The user site (`/root/.local/…`, enabled).

Each container is built fresh from the image, and traces persist in the repository across sessions.
So a new image that changes any of these, while `sys.version` stays the same, keeps every unit
without looking. That is ordinary use (W1). Reader B's probe R3-1 shows the effect: a
`usercustomize` keeps a unit stale.

**G2 (blocking). A module's own file read as bytes through its loader is not traced.** `trace` drops
an importlib read whose path is a loaded module's origin, but *code* covers that file only up to its
AST.

Probe: `pkgutil.get_data("pk", "__init__.py")` returned in the record; the comment `# v1` changed to
`# v2`; `kept` → True, with the record still `# v1`.

Grade 4 does not use `get_data`.

## Effect on the grade 4 run

No grade 4 unit reads a module through its loader. The start-up code is the same as when the
stored traces would be written. So neither finding makes a grade 4 certificate wrong today:

- **G2's fix leaves the traces as they are.** That fix drops a read only when it is the import
  system's own read made while importing.
- **G1's fix changes every trace.** It either records the start-up files or starts the unit's
  interpreter without them. Either way the next run recomputes every unit once. A grade 4 run
  started before that fix would be redone, so it is better started after it.

## Not yet done: `verify.py --full`

The grade 4 certify and rank chain has not run under note 114 (both stale on main), and a clean
rebuild of certify takes about five hours on the same processors. `--full` is owed after that chain
lands. The one-family rebuild above is evidence for this round, not a substitute.
