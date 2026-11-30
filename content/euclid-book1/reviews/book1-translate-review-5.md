# Tool review: `book1-translate` (review 5)

**Verdict: pass.** R4-1, R4-2 and R4-3 of
[review 4](book1-translate-review-4.md) are fixed. The record reproduces
byte for byte, and the look is a Yes.

The parameter certificates are still outstanding. The record states them
as an obligation, and `check.py --stage translate` names them. That is
the stage's declared remaining work, not a defect in what the tool
writes.

This review sits beside the content because its look shows a Book I item
(CLAUDE.md rule 10).

- **Reviewer:** "Review the item, gates and graph tools". **Builder:**
  "Build teaching interfaces for each skill".
- **Reviewed:** `ff2b5e35` (`menus.py`, `translate.py`, `record.py`, the
  kit, TRANSLATE.md §5 and owners.json), on main at `ff2b5e35`. The item
  compiler includes `8a0e6386`.
- **Method:** the same as review 4:
  - a `git archive` scratch tree;
  - reruns of `record.py` and `translate.py` there;
  - scratch scripts that import the tool's own functions;
  - `compile_items.ts` and `preview.ts` with the committed kit.

  Nothing in the repository was written except this review and its
  images.

## Review 4's findings

- **R4-1, fixed.**
  - `menus.walk` records each step's scope path, such as `s5/s3` inside a
    supposition. `contexts()` carries it as `at`, and `record.py` keys
    commits by it.
  - Measured: 1,215 contexts fall on 1,215 distinct keys, with no
    duplicates.
  - The record holds 1,205 commits. The 10 without one are exactly the
    refused `g.point` type's commits, the point taken anywhere included.
  - Every cite commit's `right` is its own step's rule.
  - The kit reads the same key. For a top-level step that is the step id,
    which is what the compiler passes as `at.id`.
- **R4-2, fixed.**
  - `record.py` writes `option_faces`. Each method option's words are the
    reason of the trace that chooses it. Where no trace chooses it, the
    words come from its clause of the decision's `feature`.
  - All 18 method options now have words, and none is an identifier.
  - Probed: two different descriptions of one option are refused
    ("described two ways"), and the feature clause fills an option no
    trace chooses.
  - The kit's `face` reads them first.
- **R4-3, fixed.**
  - The owners.json entry names the kit among its files and says what is
    built and what is outstanding.
  - TRANSLATE.md §5 describes the committed kit, the scope-path key and
    `option_faces`.

## Reproduction

- `pipeline.py status euclid-book1` shows `types` and `translate` current.
- A rerun of `record.py` in the scratch tree is byte-identical to the
  stored `translation.json`: 81 step types, 158 families, 5 refused (9.6%
  of the in-scope weight) and 1,205 commits.
- A rerun of `translate.py` is byte-identical to the stored
  `translation_types.json`.

## What I saw

I compiled `square_on_diagonal` with the current compiler and kit, and
rendered it with `preview.ts`. This is the family review 4 looked at.

![The item as posed: the goal, the given segment, the shelf beside the figure, no chips](img/book1-translate-review-5-start.png)

The item as posed is as in review 4: the goal on top, the given segment
in the figure, the card shelf in its own column beside it, and no option
chip before its decision.

![After the worked example: the committed method chip now reads as a sentence](img/book1-translate-review-5-end.png)

After the worked example, the method chip among the products reads "make
the right angles at O from an equilateral triangle on AC". It was
`I.1_and_I.8` in review 4. The figure and the fact-cards are as before.

## Would I be proud of it?

Yes. The figure stays in view beside the shelf. Chips appear only at
their decision. Every chip a player can pick now says what the method
does, in the trace's own words.

## Observations (not findings)

- **Four method chips name a point that is not yet drawn.** These are the
  two options at each of one problem's two method decisions, and both
  options name the same point.
  - Those decisions are free commits (note 91): every option is right, and
    nothing is graded there. So the words reveal nothing that is
    assessed.
  - The point is what each method then makes. If a look in play finds this
    confusing, the wording comes from those traces' reasons.
- **Free commits are still not read by the item compiler** (note 91 rule
  2). That is the item compiler's matter, as review 4 noted.

## Still open (the stage's own obligation)

- **Supports.** The cell certificates over the real ranges (resolution of
  problem 38 §6) are owed. They are recorded as outstanding for the 29
  kept sampled families, and the translate check fails on them by name.
