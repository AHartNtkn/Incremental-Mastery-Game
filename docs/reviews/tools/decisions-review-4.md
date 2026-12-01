# decisions review 4: decide.py under note 115 R7 (565dee73)

**Reviewer:** Review the pipeline and records tools (cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVBeyJctbp5hEXeeV5x3LL1c), W8.
**Reviewed:** `procedure/decide.py` as changed in 565dee73. The changes are its docstring, and the line `add` prints, which now says "cite it in a later commit message as: Licensed-by: <heading>" instead of `--because`.
**Governing:**
- note 115 R7;
- decision 2026-12-01 "Kernel changes are licensed by their commit, and no record is voided by its format (note 115 R7, R8)";
- CLAUDE.md rule 13;
- workflow-correction W1–W9.

**Verdict: pass.** I found no defect.

## What I checked

- **The guidance is accurate.** R7 lets a later commit cite an entry with `Licensed-by:` only where the entry named the file before that change, and the printed line is for such a later commit. In the same commit, the added entry licenses the file by itself.
  - I confirmed this in a hooked scratch clone. An entry added with `decide.py add --licenses procedure/decide.py` licensed a code change to `procedure/decide.py` in the same commit, with no `Licensed-by:` line.
  - A later commit citing the 2026-12-01 R7 entry, which names `procedure/decide.py`, was accepted.
- **Behaviour is unchanged.** Apart from the docstring and the printed line, `add`, its banners and its refusals are as before. 565dee73's diff of the file touches only those lines.
- **Tests.** `procedure/tests` passes, including `test_decide.py` (see pipeline review 45).
