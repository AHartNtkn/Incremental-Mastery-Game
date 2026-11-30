# Theory review: note 91, commits where every response is right (review 3)

**Verdict: pass.** R2-1 is answered. The amendment adds nothing that
needs a new finding against the note. Two things the amendment exposed
belong to the `book1-translate` record and the decision, not to the note.
They are listed under "For the tool's re-review".

- **Reviewer:** "Review the item, gates and graph tools". This thread did
  not write note 91 or the types tool change.
- **Reviewed:** [note 91](../../theory/91-free-commits-carry-no-evidence-resolution.md)
  at `d7bff3e1` (main at `9014d280`, re-read at `12414750`);
  `tools/translate.py` and TRANSLATE.md §1 at the same commit; the
  bracketed correction to decision 2026-11-30 "Book I types stage: a point
  taken anywhere is placed on free places over the frame".
- **Method:** the whole note re-read; the types stage rerun; its own
  functions (`contexts`, `counts`) on the first subject's bank. Counts
  only (rule 10).

## Review 2's finding

**R2-1: answered.**

- §2's last paragraph now says what the review asked:
  - the point taken anywhere is not free and not assessable;
  - an item that accepted only the trace's place would break §7.18 rule
    7(b) and credit an arbitrary place;
  - it is an obstruction under note 69 §5 until the production evaluator
    exists.

  It no longer calls it a template defect that is fixed.
- The grid is gone from `translate.py`. At that commit `counts()` returns
  an ineligible place-on candidate with the reason above, and no e.
- Note 91's rule is unchanged. That is right: when the evaluator lets the
  route go on from every place, the commit becomes free under §2 as
  written.
- **Reproduction.** A rerun of the types stage is byte-identical to the
  stored `translation_types.json`: 81 types, 1,215 commits, and two types
  with no candidate where e > 0, `g.point` and `plan`. `types` and `sweep`
  show current.

## The rest of the note

Re-read whole. §1's arithmetic, §2's definition, §3's figures (7.5 of
25.0 units, 30%), §4's grounding, the rule's five items and §6's residual
are as review 2 passed them. The amendment touches only §2's last
paragraph and the status line.

## For the tool's re-review (not findings against the note)

The obstruction is larger than one commit, because the selection takes
one template per step type.

- Measured with `counts()`: `g.point` has 10 commits in 5 problems of 5
  families. One is the point taken anywhere. The other 9 are points on
  objects, with their candidate's e > 0 there.
- `main()` marks a type's row ineligible when any of its commits is. So
  the stored `g.point` row is one ineligible candidate for the whole type.
  It records no count and no sites, unlike `plan`'s row, which now lists
  all 18 zero sites.
- So the selection refuses all 5 families that use `g.point`, not one.
  They carry 2.41 of the 25.0 units of in-scope weight. One of them also
  has a `plan` commit; the other 4 carry 1.41 units.
- **The record (rule 14).** The row should give the obstruction's count
  and sites, as R3-1 of the tool's review 3 asked for `plan`.
- **The decision.** Its bracket says the one commit is ineligible. Its
  body still says "the free point has e = 0.44 at its 10 commits" and "the
  method decision is the one type left with e ≤ 0". Both are now wrong:
  `g.point` has no candidate at any of its 10 commits, and two types have
  none. The bracket should say so.
- Note 91 does not need these. Whether to split a type whose commits
  differ in kind, or to wait for the production evaluator, is the
  selection's and note 69 §5's question.
