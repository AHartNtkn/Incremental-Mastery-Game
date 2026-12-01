# ask-builder review 6: note 115 R5 in ask.py and check_ask.py

**Reviewer:** Review the pipeline and records tools (cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVBeyJctbp5hEXeeV5x3LL1c), W8.

**Reviewed:** 7791e795:
- `procedure/ask.py`: `draft_state` replaces `draft_hash`, plus `marker`, `cmd_review`, `readings_pass` and `cmd_set`'s version;
- `procedure/check_ask.py`: `frozen_errors` by `git diff`;
- `procedure/tests/test_ask.py`.

I probed in a scratch clone of main.

**Governing:**
- note 115 R5 ("a reading of an ask's draft records the draft's version, which every `set` moves, and each quoted paragraph as its source reads now … A sent ask is frozen by git's own account of which lines changed since the commit that added it: only the banner, and appended addenda");
- note 105 R8;
- docs/research-asks.md A8;
- decision 2026-12-01 "No byte-for-byte checks";
- workflow-correction W1–W9.

**Method.** No probe here compares bytes.

**Verdict: pass.** I found no defect.

## What I checked

- **The frozen ask.** I tested `check_ask.py` on a sent ask, `docs/theory/102-open-problem-pick-law-objective.md`, in three ways:
  - **Unchanged:** `ok`.
  - **One table row below its first section edited:** `FAIL … changed below its banner after it was committed (A8)`.
  - **A dated `## Addendum` appended:** `ok`.
  - **Bare text appended:** `FAIL … text appended after commit outside an '## Addendum' section (A8)`.

  The verdict comes from git's diff of the text at the commit that added the file against the file now. Nothing stored is compared.
- **A reading's binding.**
  - `draft_state` is the draft's `version` and each quoted input's paragraph as its source reads now (`input_text`), held as values.
  - `cmd_set` increments `version`, and the render carries it in `marker`. `cmd_review` refuses a rendered file that does not name the current version or does not hold every quoted paragraph.
  - `readings_pass` and `send` need A and B passing on the current state, with no failing reading on it.
  - Two things change a draft without `set`, and neither can reach `send` unnoticed:
    - `exit_at` saves an exit, and `send` refuses a draft with one;
    - hand edits of `docs/ask-drafts/*.json` are refused by the edit guard (`protect.py`).
- **R7.** Neither file computes or stores a digest.
- **The tests.** `procedure/tests` passes: 259 tests, run with the pipeline review.

## Observation (not a defect)

Drafts created before 7791e795 have no `version`, so their marker reads version 0 until their first `set`. Their old readings (bound to `draft_hash`) no longer match `draft_state`, so they read as unread, as note 115 §6 intends.
