# Tool review: `durations` (review 6)

**Verdict: pass.** `6a58cef2` reads `cap.kept_at_commit` as a per-mode map,
the shape theory 110 round 16 gives it, and changes no price. There is one
non-blocking finding: F1 below.

- Reviewer: "Audit today's changes against the understanding"
  (cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVGLZJfxDY8oWLHmWjJkax6F), the independent
  reader the coordinator assigned (2026-12-01 03:45 UTC).
- Builder: "Build the skill graph and durations stages".
- Reviewed: `6a58cef2` "durations: read cap.kept_at_commit per mode (theory
  110 r16)", against note 110 as of `48180c4e` (round 16). Files:
  `procedure/durations.py` (sha256 `388a998c…`) and
  `procedure/tests/test_durations.py` (`dbf87b7f…`).

## What was checked

1. **Against note 110 round 16.** The note says "`cap.kept_at_commit` is
   published per mode, keyed as `cap.undo` is (`cap.kept_at_commit.guide =
   true` with this note); `cap.undo` and `cap.kept_at_commit` for lessons
   and tests are not published until `undo-lessons-tests` lands (4e)"
   (rules section, after rule 9). Its Governs line reads
   "items.json cap.kept_at_commit (per mode, guide true)". Rule 3 defines
   `cap.kept_at_commit = true` as the bound "accepted commits are at most
   budget".

   `durations.py` now requires `cap.kept_at_commit` to be a dict whose
   `test` entry is `true`, and refuses a single flag. Only a test's bound
   enters the pricing: a lesson keeps only accepted commits, and a guide
   follows its script. So the check is the narrowest one that matches the
   note. Until `undo-lessons-tests` lands the `test` entry is not
   published, so `durations.py` still refuses every compiled item. That is
   the outcome note 110 §0 and decision 2026-12-01 "Interim item bounds
   withdrawn" state.
2. **No price changes.** The diff touches only the guard, its message and
   a docstring word. The pricing is still `budget + 1` while 110 §4a is
   open. `test_dag.py` and `test_durations.py` change only the shape of
   `cap` in their fixtures, and add a case where a single flag is
   refused. Expected values are unchanged.
3. **Procedure.** The commit adds the entry "2026-12-01. Durations read
   cap.kept_at_commit per mode" with `decide.py`. Its **Licenses:** line
   names the three kernel files, and `kernel.json` blesses them with that
   heading. It supersedes nothing, since it adds a reading and replaces
   no rule. Note 67 §4's line follows the change.
4. **Checks.** `verify.py`: 0 errors. `pytest
   procedure/tests/test_durations.py procedure/tests/test_dag.py`: 22
   passed. No stage runs durations, so `verify.py --full` cannot exercise
   it (review 4).

## Findings

- **F1 (non-blocking).** The entry's Why says that theory 110 round 16
  "publishes" the per-mode shape. Note 110 is in review, not adopted, and
  nothing compiles that shape yet (`compile_items.ts` publishes no
  `kept_at_commit`). The tool therefore follows a schema that a later
  round could still change. It does no harm now: either way, every item
  is refused. But the entry should say that it follows the round-16
  draft, so that a change in a later round is known to reopen this.
