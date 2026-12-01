# Tool review: `durations` (review 4)

**Verdict: pass.** At `be4ad38b`, `durations.py` prices a scored item at
`budget` kept commits plus its Done. That is the most the session allows
under the interim item bounds, so the bound is sound and no lower than it
needs to be. There is one non-blocking finding, about the decision record:
F1 below.

- Reviewer: "Audit today's changes against the understanding"
  (cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVGLZJfxDY8oWLHmWjJkax6F). The coordinator
  assigned this thread as the independent review of `be4ad38b`
  (2026-12-01 03:03 UTC).
- Builder: "Build the skill graph and durations stages".
- Reviewed: `be4ad38b` "durations: price a scored item at its budget
  (interim F1)", on main at `be4ad38b`. The files as of that commit:
  - `procedure/durations.py` (sha256 `1a69f0c5…`);
  - `procedure/tests/test_durations.py` (`f6150eb3…`).

  The commit also changes `procedure/tests/test_dag.py`, which is in the
  dag-builder tool; that file's change is a recomputed expected value
  from the same rule.

## Against what

- `UNDERSTANDING.md` line 11: values are calculated, not hard-coded. A
  duration bound has to price what the session actually runs.
- Decision 2026-11-30 "Interim item bounds while note 110 is open", which
  is in force again after `c204fdac`. Its second item reads: "**The budget
  at commit** (110 rule 3, F1). Once the accepted commits reach `budget`,
  no commit is offered. ... With no undo, accepted equals kept".
- Note 67 §4 as amended by the commit; note 44 item 4 (a hard wall-clock
  guarantee needs a finite bound).

## What was checked

1. **The session runs F1 in a test.** In `interfaces/src/engine/session.ts`,
   `closed` returns a reason once `accepted >= item.budget`. `offers()` is
   then empty, and `commit()` refuses a typed entry with that reason and
   logs nothing. In a test every commit is accepted, right or wrong,
   because only a lesson refuses a wrong commit. `UNDO_CAP` is 0 in every
   mode, so `accepted` equals `kept`. The most commits a test can keep is
   therefore exactly `budget`. `compile.test.ts` ("bounds an item by its
   budget at commit ...") pins this: `offers()` is `[]` at the budget, and
   a typed commit is refused with "moves are used".
2. **The pricing matches.** The test bound is `_test_max(ms, ct, budget,
   wrongable)` plus the Done and prompt line. Past LIMIT it is `budget ×
   the dearest step`. The previous `budget + 1` covered note 110 §4a's F2,
   which the session does not run. Pricing a commit the session never
   offers overstated τ and H. Note 44 item 4 needs an upper bound, not a
   loose one, and the new bound is still an upper bound for what runs.
3. **The tests.** `test_durations.py` expects `1.0 + 0.2` (budget kept,
   then the Done) and `0.4 + 4 × 0.5 + 0.2` for a budget of 5 (s1 right,
   then four kept at s2). Both follow by hand from F1. The τ values in
   `test_dag.py` and `test_durations.py` follow from the same per-item
   change (1.7 → 1.2). The suites pass: `pytest procedure/tests/test_durations.py
   procedure/tests/test_dag.py`, 22 passed. `verify.py` reports 0 errors.
   `verify.py --full` was started and stopped: it rebuilds every stage
   that runs, and no stage runs durations yet (item 4), so it cannot
   exercise this change.
4. **Stored work.** No stage has run durations yet (grade4/durations and
   euclid-book1/durations have no provenance), so no stored output changes.
5. **Dependence on the interim.** The bound holds only while the interim's
   F1 runs. If note 110 later places F2, the bound has to change back. The
   docstring, the code comment and the decision all name the interim as
   the cause, so that dependence is visible where it is used.

## Findings

- **F1 (non-blocking, the record).** The new entry "2026-12-01. Durations
  price a scored item at its budget (interim F1)" supersedes the whole of
  "2026-11-30. Durations price budget + 1 kept test commits and no failed
  Done after a refusal (theory 110 round 4)". That older entry also
  carries two rules that still run:
  - a practice item's failed Done is priced at the start and after each
    accepted commit or undo, never after a refused commit (110 rule 6);
  - an amendment of the entry "Durations price a scored item's repeated
    wrong commits exactly" (110 3b dropped).

  Both are now under a banner that says "The text below no longer
  applies", while `durations.py` still implements the first. Fix: restate
  both in the new entry's **What.** (a body edit; the heading stays). The
  code needs no change.
