# Tool review 22: pipeline (repo hygiene)

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** the pipeline files changed in 39bff8c9 and 528fd49b:
- `.github/workflows/verify.yml`;
- `procedure/env-setup.sh`;
- `procedure/verify.py`: `names_files` and the duplicate theory row;
- `procedure/hooks/git_gate.py msg`, `procedure/githooks/commit-msg` and their test;
- `.gitignore`.

1610b8c8 changes no pipeline file.
**Governing:** decision 2026-11-30 "Packages are installed, not tracked, and CI is split by cost"; note 66 §§3–4; docs/workflow-correction.md
**Verdict:** fail

## What holds

- **Packages.** `interfaces/node_modules` is no longer tracked
  (`git ls-files` finds 0 files under it), and `.gitignore` covers it.
  `bash procedure/env-setup.sh` installs both packages from their lock
  files and sets `pull.rebase`.
- **Tests and verify.**
  - `pytest procedure/tests game/tools`: 219 passed.
  - Interfaces Vitest: 70 passed. Game Vitest: 83 passed.
  - `verify.py`: 0 errors.
- **The duplicate theory row.** I planted a second row for note 96 in a
  copy of the index. `theory_findings` reports "has 2 rows".
- **CI split by cost.** The check job runs the verifier from before the
  push, the unit tests, and both typechecks and test suites. The full job
  runs weekly and on demand. The prose-only paths-ignore residual is
  stated in the workflow.
- **Typecheck.** At 528fd49b both the interfaces and the game typechecks
  are clean (run in a worktree): 0 errors.

## F1. A wrapped subject passes the commit-msg gate

`git_gate.msg` measures only the first non-comment line. Git's subject,
what `%s` and every one-line log show, is the whole first paragraph,
with its lines joined. I fed the gate a message of a 60-character line,
then another 60-character line, then a blank line and a body. It exits 0,
and committed, `git log --format=%s` gives a 121-character subject. Agents
commonly hard-wrap messages, so the decision's item 6 (subjects of at most
72 characters) is not enforced for those commits.

**To pass:** measure the first paragraph, its lines joined by single
spaces as git does, or refuse a subject paragraph of more than one line.
Add the wrapped case to `test_git_gate.py`.

## Not this change's defects, but they block the gate it builds

- **CI is not running at all.** Every run since at least 23e95fea fails
  with zero steps. GitHub's annotation reads: "The job was not started
  because recent account payments have failed or your spending limit
  needs to be increased." Until the account's billing is fixed, neither
  the check job nor the weekly full job gates anything.
- **The check job would currently be red.** dc6b3482 (the item compiler,
  after 528fd49b) leaves two TypeScript errors in
  `interfaces/src/engine/chart.test.ts` (lines 130 and 134), so both
  `npm --prefix interfaces run typecheck` and the game's typecheck fail
  at HEAD. No local hook runs typecheck, so only CI would catch this.

## Also (not counted)

- `names_files` now accepts any glob-free path as naming a file. That
  includes a bare directory path, such as `procedure/hooks`.
