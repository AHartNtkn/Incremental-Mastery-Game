# Tool review: `book1-tools` (review 2)

**Verdict: fail, on one minor finding (B3 of
[review 1](book1-tools-review-1.md), still open).** B1 and B2 are fixed.
The suite passes and runs in the push gate. A missing solver is refused
before anything is written. Both stages reproduce byte for byte. The
owners.json note still opens with a sentence that is no longer true.

This review sits beside the content because it names a Book I family
(CLAUDE.md rule 10).

- **Reviewer:** "Review the item, gates and graph tools". **Builder:**
  "Build teaching interfaces for each skill".
- **Reviewed:** `f6b6c3dc` (B1) and `b6d39fd7` (B2), on main at
  `b6d39fd7`.
- **Method:**
  - a `git archive` scratch tree, with `tools/solve.py` and
    `tools/anchors.py` rerun there;
  - a probe of the refusal path in that tree;
  - the tool's suite, alone and with the push gate's own arguments;
  - a sweep of the two test pins over the angle.

  Nothing in the repository was written except this review.

## Review 1's findings

- **B1, fixed.**
  - The two pins of `test_a_reading_through_a_known_line` move from 1.56°
    and 1.77° to 2.2°. The productions stand, under decision 2026-11-27
    ("read at half the bend"). Decision 2026-11-30 "Book I's step tests
    run in the push gate" records that the test, not the productions, is
    the side that changes, and it licenses `git_gate.py`.
  - The new pins still guard the stop. Swept in steps of 0.1°, both
    parameter sets are refused below 2.0° and kept from 2.0° to 3.9°. So
    2.2° sits just inside the box, and a change that moved the stop up by
    more than 0.2° would fail the test.
  - `tools/test_menus.py`: 35 of 35 pass. The push gate's python suite
    now names `content/euclid-book1/procedure/tools`. Run with the gate's
    own arguments, it collects them: 267 of 267 pass.
- **B2, fixed.**
  - `solve.py` now refuses before its loop, naming every family in
    `bank_params.json` that has no solver.
  - Probed in the scratch tree: I added a bank entry for a family with no
    solver. The tool exited 1 with "solve: no solver for no_such_family",
    and every bank file was unchanged.
- **B3, open.** See below.

## Reproduction

- `pipeline.py status euclid-book1` shows `trace` and `split-anchor`
  current.
- A rerun in the scratch tree writes 158 bank files. It reports 165 atoms,
  41 anchored by sampled problems and 124 anchors written.
- Every tracked output is byte-identical to the stored one: the bank,
  `split.json`, `anchors.json` and `anchor_families.json`.

## Finding

**B3 (minor, W-records), still open. The owners.json note for
`book1-tools` still opens with "split-anchor refuses until anchors.py
stops writing domain/families.json (note 66 §6 item 4)."**

- That is no longer true. `anchors.py` writes only
  `anchor_families.json` (and its other outputs), and split-anchor is
  current.
- The rest of the note was brought up to date in `ff2b5e35`. It lists
  three of the four changes as done, but not this one, and the opening
  sentence still states it as a condition the stage waits on.
- **For a pass:** drop or rewrite that sentence so that the note states
  what holds now.

## For a pass

1. **B3:** the owners.json note says what holds now.
