# Tool review: `book1-translate` (review 2)

**Verdict: fail**, on one new finding (R2-1) and on F6 (W3). F1–F5 of
[review 1](book1-translate-review-1.md) are fixed.

- Reviewer: "Review the item, gates and graph tools". Builder: "Build
  teaching interfaces for each skill".
- Fixes reviewed: `2e6d62ad` (review 1's findings and the tool tray) and
  `01ac3761` (the shelf's order), on main at `a9834873`.
- Decision "2026-11-29. Book I types stage: tool review 1 answered (blind
  law, right acts, places, suppositions, a tool tray)" is present.
- The method is review 1's: scratch scripts that import
  `tools/translate.py` and call its own functions. Under rule 10, sites are
  given as counts only. The site lists went to the builder.

## Review 1's findings

- **F1, fixed.** `conventions.blind_law` now states the law that is
  computed: every legal binding. `conventions.residual` and `e_at_binding`
  carry the trace-binding residual.
- **F2, fixed.** `contexts()` computes, at each commit, every act enabled
  on any alive method. `counts()` adds those acts to a for the template
  that makes them.
  - Spot-checked against review 1's sites: each join site's a now counts
    both orders of its own pair and of every other enabled join.
  - No decision site counts a response twice. No site has a > m.
- **F3, fixed for coverage.**
  - Crossings now include circles.
  - a counts every place on all the objects the point is on.
  - A step that no place makes is ineligible, never a = 1.
  - All 28 place-on commits are now covered. That includes review 1's 7.
    It is done by reaching the rays to a new frame, which R2-1 is about.
- **F4, fixed.** Suppositions take the fact-field, and the old suppose
  drag is gone from the instrument. At all 5 commits the supposed fact is
  listed and is `right`. m is a lower bound on the field's language, so e
  is understated, not overstated.
- **F5, fixed.** `state` lists only non-empty sets.

The two zero-evidence types are reported, not hidden:

- the free point, as before;
- `plan` at 5 commits where every option is a stored method. Rule 2 makes
  every choice right there. The resolution of 38 §3 says no rule can
  promise positive evidence for such a step, so this is the selection's
  question and not a defect in the counts.

## New findings

**R2-1. The figure's frame is fitted to the points the worked solutions
construct, so the initial layout is chosen by the hidden answer (§7.18
rule 10).**

- `frame_of(q)` takes the box of every point that any of the problem's
  traces draws.
  - `scale_of` and `places` fit the figure to that box, and rays reach its
    edge.
  - TRANSLATE.md §1 publishes this as the convention: "the frame the
    figure is drawn in (every point the worked solutions draw)". The
    docstring says "the renderer fits the figure to it".
- Rule 10: "Check every reachable display … including how the generator
  chooses layout, option order and geometry across parameters (a layout
  chosen by the hidden answer leaks it)."
- Measured: 19 of the 114 problems with given points have a frame that
  reaches past the box of their givens by more than one hit target (44
  px). The empty margin is 49–444 px, and in 18 of the 19 it lies on one
  or two sides only. That margin is where the solution will construct. At
  initialization the player sees space reserved on the side where the
  construction goes.
- This is what closes review 1's three uncovered ray points. Before, the
  figure was fitted to the visible points. Coverage now holds because the
  frame was built from the answer.
- For a pass: fix the frame by a rule that reads no trace.
  - Examples: the givens' box with a margin the same on every side, or a
    region declared from the family's parameters.
  - Where a required point then falls outside the frame, record the
    template as ineligible there (rule 9's coverage), as the tool now does
    for other places.

**R2-2 (minor, rule 14).** A supposition's record has no drag row.

- Cite records the fact-field as an ineligible candidate, with its reason.
- Suppose has only the fact-field. The drag that review 1 measured as
  unable to make paired suppositions was removed from the instrument,
  rather than recorded as ineligible with that reason.
- So the record does not show why the step is typed. Rule 8 makes that an
  output of evidence. The conclusion is right, but the trail is missing.

## Still open

- **F6 (W3).** The `translate` stage (the record, layouts, certificates and
  the joint selection) has no tool. The builder says the joint selection
  will refuse the two families with `plan` at e = 0 until that is settled.

## Reproduction

`pipeline.py status euclid-book1` shows `types` and `sweep` as current. A
rerun to a scratch file is byte-identical to the stored `translation_types.json`: 81 step types, 1,215 commits, and two types (the free point and `plan`) with no candidate where e > 0.

## For a pass

1. R2-1: a frame that reads no trace.
2. R2-2: the suppose drag recorded as ineligible, with its reason.
3. F6: the `translate` stage built and run through `pipeline.py`.
