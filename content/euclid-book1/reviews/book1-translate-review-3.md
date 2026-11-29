# Tool review: `book1-translate` (review 3)

**Verdict: fail.** R2-1 and R2-2 of
[review 2](../../../docs/reviews/tools/book1-translate-review-2.md) are
fixed, and the tool change holds. Three things keep the verdict at fail:

- **R3-1** (new): the record and the builder's account understate `plan`'s
  zero-evidence sites more than threefold.
- **The look** answers No.
- **F6 (W3)** is still open.

This review lives beside the content because its look shows Book I items
(CLAUDE.md rule 10).

- Reviewer: "Review the item, gates and graph tools". Builder: "Build
  teaching interfaces for each skill".
- Fix reviewed: `5726a83` (merged at `8c8d1a4`), on main at `8c8d1a44`.
- As the builder asked, `procedure/owners.json` now sets `"look": true` on
  `book1-translate`. Its instrument (templates, frame, chips, shelf) is what
  the player handles (decision 2026-11-26 "Reviews of what a player handles
  look at it rendered").

## Review 2's findings

- **R2-1, fixed.**
  - `frame_of` now takes only the points visible at the commit, padded by
    `PAD` = 0.25 of their larger extent. It reads no trace.
  - `places()` keeps only places inside that frame, and a step with no
    place inside it is ineligible.
  - On the rerun every place-on commit keeps its candidate: g.point 10 of
    10, g.mark 18 of 18.
  - In the rendered item the figure is redrawn at a new scale as points are made.
    That is the published rule ("the figure grows as points are made"),
    and it needs no answer.
- **R2-2, fixed.** `suppose` records a `suppose-drag` row as ineligible,
  with the review 1 reason.
- **Tools on distinct points.** m = 3·n·(n−1), and the listed responses
  drop same-point pairs. The least m are now join 18, produce 36 and
  circle 36.

## Reproduction

`pipeline.py status euclid-book1` shows `types` as current. A rerun to a
scratch file is byte-identical to the stored `translation_types.json`: 81
types and 1,215 commits. Two types have no candidate where e > 0: g.point
and plan.

## New finding

**R3-1. `plan` has e ≤ 0 at 18 of its 19 commits, in 8 problems of 8
families. The record and the decision say 5 commits in 2 problems (§7.18
rule 14, W9).**

- `main()` writes `zero_at` as the first 5 sites (`[:5]`) and records no
  count.
  - The 5 recorded sites are the first problems' commits.
  - The decision "2026-11-29. Book I types stage: tool review 1 answered …"
    says "plan has e = 0 at the 5 commits where every option is a stored
    method", and the builder's note says "in two problems".
- Measured with `counts()` at every `plan` commit: 18 of 19 have a ≥ m.
  That is 3 of 3 options right at 6 commits and 2 of 2 at 12. These
  commits are in 8 problems and 8 families.
- So the joint selection will refuse 8 families, not 2. The preview
  already refuses each of them, for example `square_on_diagonal`.
- A record that truncates its failing sites does not "name the binding,
  display, move or route" (rule 14). The account built on it is wrong by
  six families.
- For a pass:
  - record every zero site, or the count together with the sites;
  - correct the decision's figure;
  - state the residual for the `plan` question at its real size.

## What I saw

I made one family's record with `translate.py --preview`, in a scratch
copy of the tree. I compiled it with `compile_items.ts --family` and the
kit exactly as drafted in TRANSLATE.md §5, and rendered it with
`interfaces/scripts/preview.ts`. The family was `quad_bisectors_angle`, the
first whose preview is not refused by R3-1, and it uses cite, tool,
place-on and option-drop. Nothing in the repository was written.

![The item as posed: figure, empty operand strip, point-maker, tool tray, the card shelf and the option chips](img/book1-translate-review-3-start.png)

The goal sentence is on top. The figure shows the four given points and the
sides between them, then an empty operand strip and the point-maker, then
three tool cards. Below them the card shelf runs for about ninety cards in
one column: propositions, constructions, common notions, definitions and
readings. At the 900 px preview width the page is about 4,450 CSS px tall,
so the figure is far out of view when choosing most cards. At the very
bottom are about 25 option chips. Several of them name two points (K and
L) that are not in the figure yet. Only the worked solution makes them
later.

![The item after its worked example: the constructed points, the products as fact-cards, the same shelf and chips](img/book1-translate-review-3-end.png)

After the worked example, the figure is redrawn at a smaller scale. Two
lines from the base meet inside, with the new points marked. About twenty
fact-cards of products sit above the same shelf. Some of them are
sentences of five lines. The chips are all still listed at the bottom.

## Would I be proud of it?

No. A player cannot work a figure that scrolls off the screen while they
hunt through ninety cards in one column. A chip naming a point before the
point exists hints at the construction. Showing every decision's chips from
the start is the renderer's and compiler's display timing (§7.18 rule
7(c), rule 10, G13), not this stage's counts. The chips' vocabulary is
right at its own commit: no decision names a point that is not visible when
the decision is taken. Over the bank, 16 of 51 decision commits name a point
that is not given at the start. So they leak whenever they are shown early.
The shelf's length comes from the family's palette and the renderer's
column. The look is of what this instrument produces with the kit and
renderer it was written for, and I would not ship it as it stands.

## Still open

- **F6 (W3).** The `translate` stage (the record, layouts, certificates and
  the joint selection) has no tool.
- **Free point and `plan`.** Both are reported for the selection to
  decide. R3-1 is about the size of `plan`'s gap, not about the counting.

## For a pass

1. R3-1: every zero site recorded, and the figure corrected where it was
   reported.
2. A look that is a Yes: chips shown only at their decision, and a shelf a
   player can use beside the figure. The item compiler and the renderer
   own both, but this tool's look depends on them.
3. F6: the `translate` stage built and run through `pipeline.py`.
