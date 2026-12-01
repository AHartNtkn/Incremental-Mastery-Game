# Tool review 45: pipeline (note 115 round 2: R7, R8)

**Reviewer:** Review the pipeline and records tools (cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVBeyJctbp5hEXeeV5x3LL1c), W8.

**Reviewed:** 565dee73 and 5940d77d on main:
- `procedure/verify.py`: `license_findings`, `before`, `uncovered`, `tool_review_state`, the commit gate;
- `procedure/hooks/git_gate.py`: `licence`, commit-msg;
- `procedure/pipeline.py`: `bless` and `classify` removed;
- `procedure/resume.py`, `procedure/hooks/protect.py`, `procedure/kernel.json`;
- their tests.

I probed in two scratch clones of main, one with the hooks installed. I did nothing on main.

**Governing:**
- note 115 R1–R9;
- decisions 2026-12-01 "Kernel changes are licensed by their commit, and no record is voided by its format (note 115 R7, R8)" and "The fresh-start declaration names a commit, not a digest (note 115 C12)";
- CLAUDE.md rules 13 and 16;
- docs/workflow-correction.md W1–W10.

**Method.** No probe compares bytes.

**Verdict: fail.** G1 is measured on main. Review 43's F1–F3 are resolved.

## Review 43: resolved

- **F1.** c1d942c2: dag.py's C12 now names a commit. `fresh-start.json` gives `abandons` as a commit, and the previous graph is judged by git and by parsed form, through `V.has_commit`, `V.blob`, `V.changed` and `V.form`. Nothing calls `verify.sha` now.
- **F2.** R1's text now says what the code does: a `B` present in the clone is sound to diff against, an absent one counts as changed, and `run` warns when HEAD is not on origin/main.
- **F3.** R8: a record without `base` is read at `before(recorded)`, so it no longer lists every file. Tool states now read "reviewed (…); changed since, for the next review to read: […]", or "covers the current files".

## G1: the stage runs this change says it kept are stale on main, because their base was rebased away (W10, R1)

565dee73's message: "Stage reruns from the record-format change are kept (outputs identical)." On main after 5940d77d, four ledger stages record `base` 399bfcc446, and that commit is not in the repository (`git cat-file -e` fails):
- euclid-book1 check, split-anchor and types;
- research fsrs-stopped-comparison.

R1 treats an absent `B` as changed, so `stage_state` reports every input changed. euclid-book1/check shows stale with all 167 inputs.

check is a gate, so R4's commit gate now refuses every commit that touches any of those 167 files until someone reruns it. In a hooked clone of main, a one-line comment appended to `procedure/construct.py` (one of them) was refused with "euclid-book1/check: a gate whose inputs this change touches and that has not passed on them (167 …)".

The mechanism:
1. The runs were made on a local commit, the one HEAD held at 14:42.
2. `push.py` then rebased the work onto the moving main.
3. Every pushed copy of the ledger names a commit no clone has.

`pipeline.py run` warns about this (R1), but nothing stops the ledger from being committed and pushed after a rebase. So the cost R1 calls a residual ("long runs are made from a pushed commit") landed on main in the change that introduced it.

**What would resolve it.**
- Rerun those four stages from a pushed commit; this migrates the work in flight, as W10 asks.
- The mechanism may also need W6's next level, for example `push.py` or the push gate refusing a ledger whose `base` the pushed history does not contain. That is the builder's call.

## What I checked and found right

- **R7 at commit-msg.** I tested in a hooked clone on `procedure/decide.py`, a kernel procedure file that no stale gate reads:

  | Change | Result |
  |---|---|
  | Code added, no licence | refused: "procedure/decide.py (procedure) changed with no licence" |
  | Comment only | accepted |
  | `Licensed-by:` an entry whose **Licenses:** line already named it | accepted |
  | `Licensed-by:` an entry that does not name it | refused |
  | A new entry added with `decide.py add --licenses procedure/decide.py` | accepted |

  A change to `kernel.json`'s own list with no licence was refused: "procedure/kernel.json (procedure) changed with no licence".
- **R7 at the push gate.** `VERIFY_MESSAGE` carries the pushed commits' messages to `license_findings` under the remote's verifier. I did not run a push probe, because it would run the full suites. `test_git_gate.py` covers a `Licensed-by` push.
- **R7: no stamps.** 5940d77d leaves `kernel.json` with its classes and nothing about any file. `bless` and `classify` are gone. The edit guard (`protect.py`) allows `kernel.json` by hand, under the same rule.
- **R8.** `before(when)` is `git rev-list -1 --before=<recorded> HEAD`. On main, every pre-115 tool record resolves to a commit in this clone. No tool reads "at no commit in this clone".
- **R9.** I found no new digest or byte comparison in the changed files.
- **Tests.** `python3 -m pytest -q procedure/tests`: 262 passed (8 min 34 s).
- **W7.** Both commits are licensed: the decision's **Licenses:** line names every changed kernel file, and 5940d77d carries `Licensed-by:`.

## Observations (not defects)

- **"Touches" in the commit gate.** The gate judges what a commit touches by `git diff --name-only`, not by R2's form. So a comment-only edit to an input of a stale gate is refused, while the licence check accepts the same edit. R4 says "touches", so this follows its text. But it is stricter than R2's idea of a change, and G1 makes that visible.
- **`before()` after a rebase.** It takes committer dates from main's history. A rebase gives replayed commits new dates, so for a record made just before a rebase, `before()` can name a commit that differs from what the recorder's HEAD held. I did not find a case where this changes a verdict.
- **Review state.** A passing tool review whose files changed now reads "reviewed (…); changed since, for the next review to read". `verify` treats that as covered, which matches R5 and the decision ("information, not a stamp to renew").
