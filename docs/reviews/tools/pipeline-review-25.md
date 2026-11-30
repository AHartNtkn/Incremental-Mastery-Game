# Tool review 25: pipeline (push trigger from what the tests read; push.py; pass cache)

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** 0bcc6a0e: `procedure/hooks/git_gate.py` (`READS`, `read_by_tests`, `needs_suites`,
`code_key`, the pass cache), `procedure/push.py`, `procedure/tests/test_git_gate.py`, kernel and owners
entries; rerun at the current main
**Governing:** decision 2026-11-30 "The push gate retries itself over a busy main and reads what the tests
read"; pipeline review 24; workflow-correction.md W8–W10
**Verdict:** pass

## What holds

- **Review 24's gap 1 is closed.** I repeated its probe in a scratch clone at the current main: a
  push whose only change renames the decisions.md heading that a constants source cites. The gate now
  runs the suites and refuses with `test_the_stored_inputs_load` failing (exit 1).
- **The read set is derived.** `read_by_tests` gives 762 files at main: every stage input from
  `verify.expand`, `docs/decisions.md`, and the constants sources (`game/README.md`, the cited theory
  notes, `docs/prototype-blockers.md`). If it cannot be computed it returns None, and the suites run. A
  `D` or `R` row always runs them.
- **The pass cache works and is safe for what it keys.** The key is the `ls-tree` of the pushed commit,
  minus the prose outside the read set. It is written only after the verifier and every suite pass. I
  pushed main, then a commit that only adds a line to `docs/theory/README.md`: the first push took 54 s,
  the second 3.4 s, with "the suites already passed on this code; not rerun".
- **push.py** pulls with rebase and pushes `HEAD:main`. It retries only on the race messages and returns
  any other refusal unchanged. I pushed 8116f7ba with it (one try, 54 s).
- **Tests.** `test_git_gate.py` passes (8). `verify.py` reports 0 errors.

## Also (not counted)

- **Two prose files that a test reads are outside the read set.** `procedure/tests/test_ask.py` reads the
  real `docs/research-asks.md` (`step_range` for A1 and A5) and `docs/theory/README.md`. I changed
  `### A5.` to `### A5:` in research-asks.md and committed only that. The gate exits 0, and
  `test_ask.py::test_grade` then fails with a TypeError. The pass cache leaves these files out of the key
  too. The decision's W9 residual names this class ("a path no stage declares and no constants source
  cites"), so it does not fail the tool. Adding these two files to `READS` would close the two known
  cases.
