# 74. One relation, one reading: second measures and readings through held lines

> **Superseded** by [decisions.md, "2026-11-30. Notes that state game or pipeline rules are records; the rule lives in its code"](../decisions.md#2026-11-30-notes-that-state-game-or-pipeline-rules-are-records-the-rule-lives-in-its-code) (2026-11-30). The text below no longer applies; follow the pointer.

> Note 83 completes Q1's list (every declared relation, snapped incidences included, read per relation; R1) and its reach (points the statement constructs on a relation's lines, and a method's readings through what the trace holds; R2), restates Q2's near-pair clause on the held line (R5), and adds strips on snapped relations to Q3 (R6).

**Status:** research (Claude, 2026-11-26); applied. Governs: Book I item readings, box, recognitions and grids. Amends note 64 J1–J4 (Q1), note 65 K1(b) and K3 (Q1, Q2), and note 73 P2 (Q2).

2026-11-26. Claude's research. Procedure only: no subject content.

**The question.** Independent trace review 13 left two open questions and
two serious findings that turn on them:

- **O1.** Note 64 J4 says a figure with a reading within the margin, and
  no relation it bounds within the margin, cannot be shown. J1 says each
  relation has one measure. Where a reading is a second, smaller measure
  of a relation the family declares, which governs? Review 13 S2 found
  reading (b) doing this at a near-flat corner. Note 73 P1 withdrew
  reading (d) for doing it.
- **O2 and S1.** Note 73 P2 measured a reading made through a line the
  trace holds by a bend over that line's named extent. That bend can be
  twice the point's gap, it depends on how far a method names the line,
  and it lifts a reading through two points that are one place to the
  reader.

## What the texts already fix

- **Note 61 F4.** A figure within the margin of a relation shows it.
- **Note 64.**
  - J1: one measure for each form: a point at a point (distance), a
    point named on a line (its gap), and three points none named on the
    line of the others (the bend, read on the shorter arm).
  - J3: a narrow reading is charged to the relations it bounds.
  - J4: a reading within the margin with no such relation within the
    margin cannot be shown.
- **Note 65.**
  - K1(b): a point against a drawn segment, by its gap.
  - K3: a point is named on a line where the figure holds that
    incidence. "Points near" is charged to the pair, by its distance.
- **Note 73.** P1: a second measure of a declared relation is no
  boundary. P2: readings through held lines.

## Result

**Q1. A reading whose boundary is a declared relation of the same points
takes that relation's measure.**

- **The rule.** Where a reading's boundary is a relation the family
  declares among the same points, the reading is that relation and is
  measured by the relation's J1 measure. It cuts the box only where that
  measure is within the margin. J4 governs the rest: a reading whose
  boundary is no declared relation.
- **The declared relations of three points** are:
  - a corner of the named figure with its two neighbours (the named
    figure's angle stop);
  - any three points of a declared collapse, where the family snaps no
    point onto a line. Where it snaps, the snapped relation names the
    point on the line, and J1 reads it by the gap.
- **In the item's readings.** Reading (b) of such a point against the
  segment of the other two is measured by the bend (J1), not by the gap.
- **O1** is answered: J1 governs a second measure, and J4 a reading with
  no declared relation behind it. This is the ground on which note 73 P1
  withdrew reading (d), now stated once.

**Q2. A reading through a line the trace holds is the third point's gap
from that line, if the line's two points are apart.**

- **The rule.** Take a reading of whether three points lie on one line,
  where two of them lie on a line the trace holds and the third does not.
  - If those two points are not within the margin of one place, the
    reading is the third point's incidence with that line. It is measured
    by the third point's gap from the line (J1's point named on a line).
  - If they are within the margin, they fix no line to the reader. The
    reading is charged to their coincidence and measured by their distance
    (K3).
  - Every such line, and the reading in its own form, are one relation.
    The measure is the largest of them.
- **O2** is answered: an incidence the trace holds names its points on
  that line in K3's sense. For a method's reading, the trace's figure is
  the figure the reader sees (note 64 J6).
- Note 73 P2's bend over the line's farthest named points is withdrawn.
  The measure no longer depends on how far a method names the line.

**Q3. A stop grid counts only draws the box keeps.**

- A strip of note 70 L5 holds N draws kept by the rest of the box, each
  run in full.
- A strip short of N within its try budget is reported with its reason:
  no draw falls in it within the ranges, or the box leaves out the draws
  that do. It is never shown as covered.
- Strips are built for every declared collapse and for the least of the
  item's readings, as for the other bounds (note 64 J7).
- The stage records the box's reasons for leaving draws out, grouped by
  declaration.

## Why

- **Q1.**
  - J1 gives a relation one measure, fixed by its form, so that the box's
    stop on it is one number.
  - A reading at a corner near a straight angle, against the segment of its
    neighbours, is the middle point's gap from the chord. Note 64's *Why*
    rejects that measure for three points because it halves the margin.
  - J4 exists for a reading whose narrowness is not a relation the family
    states. Where the narrowness is the declared relation itself, J4 would
    measure it twice.
  - A snapped point is different: the family names the relation "this
    point on that line", and J1 measures it by the gap.
- **Q2.**
  - The trace's incidence names the two points on the line (F2), so the
    third point against that line is a point named on a line, which J1
    measures by its gap. Review 13 shows the bend over the named extent can
    be twice the gap, and that it changes with what a method names.
  - "Two points fix a line" holds for the reader only when the reader sees
    two points. K3 charges a reading that is narrow because two points are
    near to their coincidence.
  - Taking the largest of the equivalent readings stays. Each is the same
    relation, shown by a different drawn line, and the relation visibly
    fails wherever any one of them shows it.
- **Q3.**
  - Note 70 L5 asks for draws of the box near each bound. A draw the box
    leaves out runs no method, so it shows nothing about one.
  - A short strip reported as covered hides exactly what the grid exists
    to find.

## What this changes

- **Note 64** J1–J4 and **note 65** K1(b) and K3: banners point here.
- **Note 73** P2: superseded by Q2.
- **Book I code.**
  - `item_readings(figures=...)`, fed by `box_readings`, applies Q1.
  - `_through_known_line` applies Q2.
  - `tools/sweep.py` applies Q3, with collapse and item-reading strips and
    the box's reasons in `sweep.json`.
