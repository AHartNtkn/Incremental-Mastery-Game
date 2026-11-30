# Tool review 26: pipeline (no retry of refusals; traced reads; status regeneration)

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** 8e43a0de: `procedure/hooks/git_gate.py` (`TRACE`, `read_by_tests`, the failed-code record),
`procedure/push.py` (`race`, `pull`), `procedure/tests/test_git_gate.py`, `procedure/tests/test_push.py`;
probed in a scratch clone of main
**Governing:** decisions 2026-11-30 "A refused push is never retried: the gate does not rerun suites that
failed" and "The push gate reads what the tests open, and push.py regenerates a conflicting status";
pipeline review 25; workflow-correction.md W8–W10
**Verdict:** fail

## What holds

- **The traced read set closes review 25's item.** After a passing gate run, `.git/push-gate-reads` holds
  `docs/research-asks.md` and `docs/theory/README.md`. With the stage inputs and constants sources the read
  set is 775 files.
- **The cost the coordinator asked about is small.** `docs/status.md` is in the traced set. Over the last
  200 non-merge commits on main:
  - 111 change code, and 89 are prose only;
  - 18 of the 89 touch a file in the read set, mostly `docs/decisions.md`;
  - none of the 89 touches `docs/status.md`.

  Every commit that regenerates status.md also changes a JSON record (`tool-reviews.json`, a ledger), so it
  runs the suites anyway. About 71 of 200 commits still skip them.
- **push.py.** `race` matches only git's ` ! [rejected]` / ` ! [remote rejected]` lines, and only when no
  gate refusal is in the output. `pull` regenerates `docs/status.md` when it is the only conflict, and
  returns on any other conflict.
- **Tests.** `test_git_gate.py` and `test_push.py` pass (12). `verify.py` reports 0 errors.

## F1. Following the gate's own instruction leaves the code refused for good

`suites()` returns 1 when a clone lacks `node_modules`, with "run bash procedure/env-setup.sh, then push
again". `push_gate` records every non-zero result as failed code, so that message is recorded too. In a
scratch clone of main, I committed a new `scratch_probe.py` with no packages linked:

```
run 1: refused: a test suite fails on the pushed tree.
       interfaces/node_modules is missing: run bash procedure/env-setup.sh, then push again
       (packages linked, as env-setup.sh does)
run 2: refused: a test suite failed on this exact code (892cbf9f304a) and is not rerun.
       Change the code (the test, or its time limit) and push again.
```

The code never failed a test, but the thread can only push it after an unrelated code change. The same
happens on any failure of the environment rather than the tests, such as a full disk or missing npx. The
decision's reason ("a pass on code that has failed once is luck") holds only for a test that ran and
failed.

**To pass:** record a key as failed only when a suite ran and failed. Return the missing-package refusal
(and any failure to start a suite) without recording it. Add the case to `test_git_gate.py`.

## Also (not counted)

- **A fresh clone has no traced run**, so `read_by_tests` returns None and its first prose-only push runs
  every suite. Every cloud session is a fresh clone. The docstring says so; the decision's residual does
  not.
