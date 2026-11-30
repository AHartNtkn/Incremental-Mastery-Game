# Tool review 27: pipeline (environment failures; fresh-clone trace; appended decisions)

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** 98062ab0, b9d8b572, 6f0719e6: `procedure/hooks/git_gate.py` (`ENV_CODES`, `ENV_SIGNS`, `blamed`,
`trace_head`), `procedure/env-setup.sh` step 4, `procedure/push.py` (`appended`, `pull`), `test_git_gate.py`,
`test_push.py`, and the three decisions' text; probed in a scratch clone of main
**Governing:** decisions 2026-11-30 "An environment failure is not held against the code, and a fresh clone
traces its read set at setup" and "push.py keeps both sides' appended decisions"; pipeline review 26 F1;
workflow-correction.md W8–W10
**Verdict:** pass

## Review 26 F1 is resolved

I repeated review 26's probe at main: a new `scratch_probe.py` with no packages linked, then the packages
linked as env-setup.sh does.

```
run 1: refused: interfaces/node_modules is missing: run bash procedure/env-setup.sh, then push again
run 2: exit 0 (the suites ran and passed; nothing was recorded against the code)
```

`suites()` now returns `blamed`. It is False for the missing-package return, for exit codes 126 and 127,
and for output containing the `ENV_SIGNS` strings. Only a blamed failure is recorded in
`.git/push-gate-failed`.

## The fresh-clone trace

`git_gate.py trace` exports HEAD with `git archive`, runs the Python suite under the audit hook, and
writes `.git/push-gate-reads` only on a pass. In a fresh scratch clone it took 44 s, exited 0, and wrote
the 39-line read set. `env-setup.sh` starts it in the background with `nohup`, so setup does not wait. A
prose push made before it finishes still runs the suites, because `read_by_tests` returns None. That is
safe.

## Appended decisions (b9d8b572, 6f0719e6)

- **`appended(base, upstream, mine)`** returns a merge only when both stage 2 and stage 3 start with the
  base text. The result is upstream followed by this commit's tail. Any edit above the base's end
  returns None and stops the push. That includes the banner `decide.py --supersedes` writes on an older
  entry. `pull` resolves only `docs/status.md` and `docs/decisions.md`. Any other conflicted file stops
  it.
- **6f0719e6** corrects the residual: nothing refuses a duplicate heading. That is now true as written.
- **Tests.** `test_git_gate.py` and `test_push.py` pass (16), including a scratch push with both
  conflicts. `verify.py` reports 0 errors.

## Also (not counted)

- **`ENV_SIGNS` is matched against the whole failing output.** A code failure whose output contains one
  of the strings is not recorded, and it is rerun on the next push. "Cannot find module" is one example,
  as is a test that prints "command not found". That only gives up the flake protection for that push.
  The suite still refuses, so nothing red reaches main.
