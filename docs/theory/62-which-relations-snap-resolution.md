# Which exact relations a family declares, and two relations at once

> **Superseded** by [decisions.md, "2026-11-30. Notes that state game or pipeline rules are records; the rule lives in its code"](../decisions.md#2026-11-30-notes-that-state-game-or-pipeline-rules-are-records-the-rule-lives-in-its-code) (2026-11-30). The text below no longer applies; follow the pointer.

> Note 63 says how three points on one line are measured (G3 is read
> with its H1), and that a method's free extents keep the margin. Note 64
> reads G3 by J1–J3 (a relation is measured by its own form; a reading
> is charged only to relations within the margin), and G2's claim that a sweep finds
> every undeclared boundary by J7.

2026-11-26. Claude's research. Procedure only: no subject content. It
settles two open questions of an independent trace review on note 61.
Note 61 asks each family to declare "the exact relations its box meets"
and snap to them (F4), but a box meets many exact relations, and most of
them change nothing that a trace reads. Note 61 F4 also speaks of one
relation at a time. It does not say what a figure snaps to when it is
within the margin of two relations but not of their joint relation.

## What the texts already fix

- Note 15 §7.2: the box is the item's distribution. A snap moves
  probability onto a set of measure zero, so it changes the distribution.
- Note 61 F1: a step reads only co-exact features off the figure. F4: a
  figure snaps to an exact relation it fails by less than the angle
  margin, because "a rule without a resolution leaves bands where the
  figure shows one thing and the data say another".
- Note 61 F3: a fixed point's coincidence with another is an exact
  relation among the givens.

## Result

**G1. A family declares exactly the relations a reading depends on.** A
reading is any co-exact feature a step takes from the figure. That covers
a recognition's answer, a production's check of where points lie, the
place a construction's point takes, and how the given figure is drawn. A
relation is declared when some reading changes as the figure crosses it.
That relation is the reading's boundary. Other exact relations are left
alone: no reading is ambiguous near them, so snapping them would change
the distribution (§7.2) and nothing else.

**G2. The declared set is found by a construction, not by review.** Each
reading is checked against its boundary by note 61 F4's measure, wherever
a trace is made or replayed. A reading within the margin of its boundary,
where no datum states the boundary relation, is refused. Such a band has
positive measure, so a sweep of the box finds every undeclared boundary as
refusals, and the family declares what the sweep finds.

**G3. A relation is measured on every point that shows it.** A relation
among the givens can be shown by a given point or by a point a
construction fixes from the givens (note 61 F3). Its failure is the least
of note 61 F4's measures over every reading that shows it. The figure
snaps when any of them is within the margin.

**G4. Two relations snap together only where their joint relation is
within the margin.** Suppose a figure is within the margin of two
relations. If their joint relation is also within the margin (measured as
note 61 F4 measures a point apart from another), the figure snaps to the
joint relation. Otherwise the figure cannot be shown: snapping to either
relation leaves the other reading within its margin, and snapping to both
moves the figure farther than the margin. So the box leaves the
configuration out, as it leaves out a degenerate one, and the box's text
states that set.

*Why.* G1 follows from note 61's own reason: the margin exists so that
every reading is readable, and a relation that no reading depends on
makes no reading unreadable. G2 makes the declaration checkable. A review
can only sample the box, while a check run on every trace refuses every
reading in a band. G3 holds because a relation is one relation whichever
point shows it, and the reader sees whichever point is nearest its
boundary. G4 is the only choice that keeps every reading readable without
moving the figure farther than the margin. Snapping to the nearer relation
leaves the other reading inside its band. Snapping to both, when their
joint relation is far, poses a problem the drawing does not resemble.

## What this changes

- Note 61's *What this changes* ("each family declares the exact relations
  its box meets") is read as G1–G2.
- A family's box text states the configurations G4 leaves out. In Book I
  the reading check is `productions.reading_findings`, and the snaps are
  `SNAP` in `content/euclid-book1/procedure/tools/solve.py`.
