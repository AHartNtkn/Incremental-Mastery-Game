# Tool review 16: pipeline

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** 4947c521, files at 4947c521: `procedure/verify.py` (kernel commit check), `procedure/pipeline.py` (`bless`, `preview`), `procedure/tests/test_pipeline.py`
**Governing:** note 87 R3 and R4; decision 2026-11-26 "verify and pipeline carry out note 87 R3 and R4"; CLAUDE.md rules 12–14; docs/workflow-correction.md (W7, W8, W9)
**Verdict:** pass

## The change

**R3.** A procedure-class kernel change may now be blessed by an existing `decisions.md` entry, provided that entry's **Licenses:** line already names the file.

- The check reads the Licenses line from the base commit, both in `verify.py`'s commit check and in `bless`.
- So adding the file to an old entry's Licenses line in the same commit does not count.
- Without that guard, any old entry could license anything by editing one line. The guard keeps W7's tie between a change and the rule it implements, and it adds no cost to honest use.

**R4.** `preview` now prints the real-tree changes it sees around each command to stderr and exits 0.

- It resets its baseline after each report (`before = after`), so a later command reports only its own changes.
- `run` keeps its refusal. Its refusal protects provenance: a stray write is never recorded in a stage's ledger. That matches note 87 R4, which names only preview, and my note 87 review 1 §2.

## Checked

- **verify.py's commit check:**
  - An existing entry that does not license the file is refused.
  - An existing entry whose Licenses line names the file only in this commit is refused.
  - An existing entry that licensed the file in the base commit is accepted.
  - The kernel test covers all three.
- **`bless`** applies the same rule against `HEAD:docs/decisions.md`.
- **`licenses()`** matches the file against the backticked paths or one-level globs on the entry's Licenses line. A bare `*` or `**` names nothing (`names_files`), so an entry cannot license the whole tree.
- **The `elif`** in verify now skips the general licence-mismatch check once the procedure-class refusal has fired. That only stops the same commit being reported twice.
- **Tests and verify:** `pytest procedure/tests`, 165 of 165 pass. `verify.py`, 0 errors and 16 warnings, all of them missing reviews elsewhere.

## Residual (stated in note 87 §5)

An existing entry can be cited for a change that does more than its text says. No function can compare a diff with prose. The tool's reviewer does, against the cited entry (W8).

## Findings

None.
