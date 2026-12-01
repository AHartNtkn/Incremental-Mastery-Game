# Tool review 44: pipeline (4b7f24fe, a blessing records its commit)

**Reviewer:** Review the pipeline and records tools (cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVBeyJctbp5hEXeeV5x3LL1c), W8.
**Reviewed:** 4b7f24fe. `procedure/pipeline.py` `bless` now writes `at`, the HEAD commit id, in each kernel.json entry it writes.
**Governing:**
- decision 2026-12-01 "A blessing records the commit it was made at";
- note 115 R5 (a blessing holds no digest; a kernel file changed since BASE needs its entry changed in the same change);
- CLAUDE.md rules 13 and 16;
- docs/workflow-correction.md W1–W9.

**Method.** No probe compares bytes.

**Verdict: fail, recorded for the tool as a whole.** I found no defect in 4b7f24fe itself, which passes. The tool's record stays a fail because review 43's F1–F3 are still open on main. Recording a pass would read as covering them.

## What I checked

- **The defect is gone (W1).** I ran `procedure/tests/test_pipeline.py -k test_kernel_edit_needs_a_new_decision` 15 times on main. All 15 passed; the builder had measured 7 of 15 failing before the change.
- **The argument.**
  - `check_kernel` tells a blessed change by the entry differing from BASE's.
  - An entry in BASE was written by `bless` while HEAD was some commit X, and committed in a later commit, so X is an ancestor of BASE.
  - A blessing made now writes the current HEAD. At the commit gate that is BASE itself, so it differs from X.
  - At the push gate, BASE is the remote. A local blessing records a local HEAD that descends from an earlier remote, and the remote's entry for that file was written at a commit before it. The two can be equal only if two threads blessed the same file at the same HEAD, in the same second, for the same reason (see the residual below).
  - So the difference no longer depends on the clock.
- **Rules 16 and R5.** `at` is git's name for a commit, compared as a value. No digest of a file is stored or compared.
- **W7.** The decision is in decisions.md, licenses `procedure/pipeline.py`, and pipeline.py's blessing cites it. `verify.py` reports 0 errors on main.
- **Older entries.** 1 of the entries in kernel.json carries `at` now. The others gain it the next time they are blessed. The check does not need `at` on an unchanged entry.

## Residuals (W9)

- **Simultaneous blessings.** Two threads bless the same file from the same HEAD, in the same second, citing the same heading. When the second rebases onto the first, its entry equals BASE's, and the push gate calls its change unblessed. That is a false refusal, not a false pass. It also needs a kernel.json conflict resolved along the way.
- **Tests and GIT_DIR (the builder's residual, measured).** I set up a scratch repository with one commit and ran the kernel test with `GIT_DIR` pointing at it. Afterwards that repository held 4 commits: the fixture's commits went into whatever `GIT_DIR` names.
  - The push gate cannot do this: `git_gate.py` strips every `GIT_*` variable from the suites' environment.
  - A hand run with `GIT_DIR` set, as in a git hook or a worktree script, can write into the real repository.
  - This predates 4b7f24fe and is not a defect of this change. The fixtures would be safe if they dropped `GIT_*` from the environment they pass to git, as the gate does.
