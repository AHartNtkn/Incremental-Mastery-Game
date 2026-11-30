# Tool review 24: pipeline (push gate runs the suites; CI removed)

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** 7600211c: `procedure/hooks/git_gate.py` (`SUITES`, `suites`,
`push_gate`), `procedure/tests/test_git_gate.py`, `procedure/kernel.json`,
the deletion of `.github/workflows/verify.yml`, CLAUDE.md, rerun at 2c47bf95
**Governing:** decision 2026-11-30 "The push gate runs the test suites; there
is no CI"; workflow-correction.md W8–W10; CLAUDE.md rules 13–14
**Verdict:** pass

## What holds

- **The gate does what item 2 says.** After the verifier passes, and when
  `git diff --name-only base local` names a file other than `*.md` or
  `*.png`, it runs the three suites on the pushed export, side by side, and
  any non-zero exit refuses the push with the last 40 lines of each failure.
  `GIT_*` is stripped, so the suites' own scratch repositories are not
  bound to the pushing repository. The clone's `node_modules` are linked
  into the export; a missing one refuses with "run bash
  procedure/env-setup.sh".
- **It runs and passes at HEAD.** Fed the line
  `refs/heads/main 2c47bf95 refs/heads/main <HEAD~5>`, the gate exits 0 in
  54 s wall time (verifier included; 2 min 7 s CPU).
- **The migration (W10) is clean.** At HEAD the interfaces and game
  typechecks exit 0 (the two `chart.test.ts` errors from dc6b3482 are
  gone), so the first code push after this change is not refused for
  someone else's defect.
- **Tests.** `test_git_gate.py` passes (7). The new test shows a failing
  suite refuses and a prose-only push skips the suites.
- **Kernel and licence.** The `.github/workflows/*.yml` class and
  `verify.yml`'s entry are removed under the new decision, which names
  `git_gate.py` and `test_git_gate.py` on its Licenses line. `verify.py`
  reports 0 errors.
- **W9.** The decision and the docstring state the residuals: `--no-verify`
  and unhooked clones, prose-only pushes, `--full` by hand only, tip-only
  verification.

## Also (not counted)

- **A prose-only push can break the Python suite.** The residual says
  prose pushes run no suites, but not that the suites read prose.
  `game/tools/constants.py` resolves its inputs' sources against
  `docs/decisions.md` headings and `game/README.md`'s "Choices made here".
  In a scratch clone I renamed one cited heading
  ("…on the memory model's day lattice" → "…day grid") and committed only
  that: the push gate exits 0, and `pytest game/tools` then fails
  `test_the_stored_inputs_load`. The broken suite reaches main, and the
  next code push from any thread is refused for it. Counting
  `docs/decisions.md` and `game/README.md` as code for the trigger (or
  always running the Python suite) would close it. This is the decision's
  stated exemption, so it does not fail the tool.
- **Duration.** 54 s here against the decision's "about 30 s". The
  measurement included the verifier and ran on this container, so it is a
  note, not a defect.
- **A new branch** takes `base = local^`, so whether the suites run
  depends on the tip commit alone. Pushes go to main here, so it does not
  arise.
- **No timeout.** A hung suite holds the push. Not observed.
