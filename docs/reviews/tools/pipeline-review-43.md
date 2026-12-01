# Tool review 43: pipeline (note 115 R1–R7)

**Reviewer:** Review the pipeline and records tools (cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVBeyJctbp5hEXeeV5x3LL1c), W8.

**Reviewed:** 48485a40, 7791e795 and 4089ae4d on main (head 4089ae4d when probed):
- `procedure/verify.py`;
- `procedure/pipeline.py`;
- `procedure/resume.py`;
- `procedure/hooks/git_gate.py`;
- their tests.

The ask tools are in ask-builder review 6. I probed in a scratch clone of main, never on main.

**Governing:**
- note 115 §§1–7 (R1–R7, H1–H3);
- decision 2026-12-01 "No byte-for-byte checks" (CLAUDE.md rule 16);
- docs/workflow-correction.md W1–W9.

**Method.** Per the request, no part of this review compares bytes. Every probe below asks the tools' own state (`pipeline.py status`, `verify.py`, `verify.uncovered`) after an edit.

**Verdict: fail.** F1–F3, each measured.

## F1: dag.py still calls `verify.sha`, which 7791e795 removed (W1, W10)

`procedure/dag.py` `run` (lines 489–496) decides C12 by a digest:
- `prev_hash = V.sha(out)` when dag.json is stored;
- otherwise `ledger(...)["stages"]["dag"]["outputs"].get(rel(out))`;
- then `publish_check` compares that digest with `fresh-start.json`'s `abandons`.

Since 7791e795:
- `verify` has no `sha`. `import verify; verify.sha(...)` raises `AttributeError: module 'verify' has no attribute 'sha'`.
- A ledger's `outputs` is now a list. `.get` on it raises `AttributeError: 'list' object has no attribute 'get'`.

So the second run of any dag stage, the first one after a dag.json exists, crashes before it writes.

I listed every function removed from verify, pipeline and resume between 48485a40^ and HEAD, and searched every tracked `.py` and `.ts` file for calls to them. `dag.py`'s `V.sha` is the only one. `test_dag.py` calls `publish_check` with literal strings ("h0"), so no test reaches the crash.

This is also a gap in W1's inventory. Note 115 §1 says its table is "every check in the repository whose verdict is that bytes equal stored bytes or a stored digest of them, found by reading `procedure/`". C12's `abandons` is a stored sha256 compared with one computed now, and the table does not list it. The migration (W10) left its caller broken.

## F2: a run on a commit that is not on origin/main is not treated as changed (R1)

R1: "A run whose `B` is not on the remote's main when it is checked (rebased away) is treated as changed". `pipeline.py run` warns. But `verify.changed` and `resume.holds` only ask whether `B` is in this clone (`has_commit`), and a rebased-away commit still is.

**Measured** in the scratch clone (origin set to main's checkout):
1. I made an empty commit C.
2. I ran `pipeline.py run research 49-course-bounds --force`. It printed "HEAD ae4b9fe01a94 is not on origin/main …" and recorded `base` C.
3. I ran `git reset --hard origin/main`. `git merge-base --is-ancestor C origin/main` reports C is not on it.
4. `pipeline.py status research` shows `✓ 49-course-bounds current`.

In this clone the comparison against C is still sound. But R1's text and the tool disagree, and a ledger recorded this way is current here and stale in every other clone. Either the check or R1's text needs to change. Which one is not for this review to decide.

## F3: records from before note 115 list every file as changed, not "recorded before note 115" (§6)

Note 115 §6: "Review records written before this read 'recorded before note 115' until they are recorded again." `verify.uncovered` returns `sorted(files) or ["(recorded before note 115)"]`, so the marker shows only when a record covers no files. Any older record names every file it covers as changed.

**Measured** on main: grade4-tools' record (2026-12-01T05:15, before R5 landed at 14:12) has no `base`, and `uncovered` returns all 16 of its files. Only one of them, `content/grade4/procedure/pipeline.json` (32c95474), changed after that review. `tool_review_state` therefore reports "files changed since the pass: […]" for 15 files that did not change. The same holds for every tool whose last pass predates R5.

The verdict, that the record no longer counts, matches the note. The text tells the reader something false about which files changed.

## What I checked and found right

- **R2 for a stage input** (`verify.changed`, `same_form`). After a run of `research/49-course-bounds`:
  - a trailing comment in its `.py` input and an extra blank line leave it `current`;
  - an appended statement (`X_PROBE = 1`) makes it `stale`;
  - restoring the file returns it to `current`.
- **R4: outputs are compared with nothing.** "hand-edited" is gone from `stage_state`. A stage is stale for a changed matched-input list, an input that moved during the run, a missing output, or an R2 change.
- **R5 for kernel blessings** (`check_kernel`, `moved_kernel`):
  - a comment appended to `procedure/construct.py` and staged gives `verify.py --commit` 0 errors;
  - an appended statement gives "kernel: procedure/construct.py changed since it was blessed …";
  - the blessing holds no digest (4089ae4d).
- **R3** (`resume.holds`, `same_code`, `kept`):
  - a trace holds `base`, code by the syntax tree of the definitions that ran plus the module skeleton, other repo files by git and then parsed `.json` form, uncommitted files by stat, files outside the repository by size and mtime, and other answers asked again;
  - a variable whose name matches `SECRET` is not traced;
  - a trace whose stat-held files now match HEAD is re-anchored at HEAD (`kept`).
- **R6** (`git_gate.code_key`). It is `git write-tree` of the pushed tree with unread prose removed: git's name for the tree. `--full`, `reproduce`, `adopt` and the status comparison are gone.
- **R7.** A search of `procedure/*.py`, `procedure/hooks/*.py` and the tests for `sha256`, `hashlib`, `digest`, `filecmp` and byte-identity asserts finds none in these tools. What remains are docstrings, test names, and `dag.py` (F1).
- **The tests.** `python3 -m pytest -q procedure/tests`: 259 passed (7 min 51 s).
- **W2, W7, W9 and W10.**
  - The rules are in the tools, not only in the note.
  - The kernel changes carry blessings and decisions; `verify.py` reports 0 errors on main.
  - §5 states the hypotheses and residuals.
  - §6 says old ledgers and traces read "not run" and recompute. On main every stage reads "not run" (seen in `pipeline.py status`).

## Observations (not defects)

- **`run` and stat.** `pipeline.py run` still records the stat of every input. It uses it only for inputs git reports as not committed, and to see an input move during the run. Neither is a byte comparison.
- **Line diffs for frozen asks.** `check_ask.frozen_errors` uses `git diff --no-index` of the sent text against the file. It is git's line diff, as R5 names it (see ask-builder review 6).
