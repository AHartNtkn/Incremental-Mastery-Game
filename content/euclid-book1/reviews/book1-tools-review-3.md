# Tool review: `book1-tools` (review 3)

**Verdict: pass.** B3 of [review 2](book1-tools-review-2.md) is fixed.
The same commit changes what `anchors.py` writes for each anchor family.
That change reproduces byte for byte and gives every anchor a goal.

This review sits beside the content because it reads Book I's anchor
families (CLAUDE.md rule 10).

- **Reviewer:** "Review the item, gates and graph tools". **Builder:**
  "Build teaching interfaces for each skill".
- **Reviewed:** `24f878de`, on main at `24f878de`.
- **Method:**
  - a `git archive` scratch tree, with `tools/solve.py` and
    `tools/anchors.py` rerun there;
  - a scratch script over `anchor_families.json`;
  - the tool's suite.

  Nothing in the repository was written except this review.

## Review 2's finding

- **B3, fixed.** The owners.json note no longer says split-anchor
  refuses. It says that `anchors.py` writes the anchor families to
  `anchor_families.json`, never to `domain/families.json`, which is what
  the code does.

## The anchor-family change

- **What changed.**
  - Each anchor family now has `requested: null` and a `goal`.
  - For a step, the goal is the step's stored result. For a decision, it
    is what the decision decides: its `feature`, and whether it is the
    method decision.
  - The procedure text that was in `requested` moves to `about`.
- **Measured.**
  - All 124 anchor families have `requested` null, an `about` and a
    non-null goal.
    - 102 goals are a stored result (a list of facts).
    - 15 are a placed point (`at`, `facts`, `pt`).
    - 7 are decisions, all with a non-empty `feature`.
- **Licence.** `anchors.py` is not in `procedure/kernel.json`, so the
  change needs no blessing. The commit cites note 15 §7.18 rule 1 for
  stating the player's goal. Writing the goal from the trace's own result,
  rather than as typed text, is a construction (note 56).
- **The kit's `goal()`** is in `book1-translate`'s files. The commit says
  the item compiler does not call it yet. So its wording is for that
  tool's next look, not this review.

## Reproduction

- `pipeline.py status euclid-book1` shows `split-anchor`, `types` and
  `translate` current.
- A rerun at `24f878de` in the scratch tree writes 158 bank files. It
  reports 165 atoms, 41 anchored by sampled problems and 124 anchors
  written.
- The bank, `split.json`, `anchors.json` and `anchor_families.json` are
  byte-identical to the stored ones.
- `tools/test_menus.py`: 35 of 35 pass.
