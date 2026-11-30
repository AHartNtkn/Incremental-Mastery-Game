# 73. Readings through the lines a trace holds, and no reading of a figure's inside

> **Superseded** by [decisions.md, "2026-11-30. Notes that state game or pipeline rules are records; the rule lives in its code"](../decisions.md#2026-11-30-notes-that-state-game-or-pipeline-rules-are-records-the-rule-lives-in-its-code) (2026-11-30). The text below no longer applies; follow the pointer.

> P2 is superseded by [note 74](74-one-relation-one-reading-resolution.md) Q2: the third point's gap, the held line's two points read apart, never a bend over the line's named extent.

**Status:** research (Claude, 2026-11-26); applied. Governs: Book I item readings, box and recognitions. Supersedes note 71 (N1, N2).

2026-11-26. Claude's research. Procedure only: no subject content.

**The question.** Independent trace review 12 found that note 71's reading
(d), a figure's depth, cuts the box where the stored methods pass. In one
family it is exactly half the declared collapse measure, so it is a second
measure of a declared relation, which note 64 J1 rules out. Its premise,
that every method fails in its band, is false: the methods pass in part of
the band, and where they fail, the failure depends on where a point of the
method lies. The review left two questions open:

- **O1.** Is a figure's thinness a relation of the item's figure apart from
  its collapse?
- **O2.** When does an area term in a goal make a figure one "spoken of by
  its area"?

With reading (d) gone, the methods' failures in that band have to be
removed by the methods (note 65 K1). Each failure is a reading of a point
the method constructs on a line through one of the figure's corners,
against a side through that corner. This note settles what such a reading
measures.

## What the texts already fix

- **Note 59.** D1: degeneracy is a property of the item's figure. D3: the
  box is never cut for a method.
- **Note 61.** F1: an exact relation is never read off the figure. F2: one
  the trace holds is read from that datum.
- **Note 64.**
  - J1: one measure for each form (a point at a point, a point on a line,
    three points on one line).
  - J3: a narrow reading is charged to the relations it bounds.
  - J6: a method's reading never cuts the box.
- **Note 65.**
  - K1: the item's readings are (a)–(c) over the item's figure. A method's
    reading within the margin is the method's failure.
  - K3: "relation near" and "points near" are different readings, each
    with its own measure.

## Result

**P1. The box is cut only by readings in J2's forms over the item's
figure. Note 71's reading (d) is withdrawn.**

- A reader reads points and lines. The inside of a figure contains no
  point of the item's figure (K1). Any point read there is a method's
  point, and its reading is the method's (J6).
- **O1.** Thinness is not a relation apart from collapse. The only relation
  of the item's points that a figure's thinness bounds is its corners
  lying on one straight line. That is the declared collapse, and it keeps
  its one measure (J1).
- **O2** does not arise. No reading depends on how the goal speaks of a
  figure.

**P2. A reading through a line the trace holds is a reading of that
line.**

- **The rule.** Take a reading of whether three points lie on one straight
  line, whether one of them on the line of the other two or the three as
  a triangle. Where two of the points lie on a straight line the trace
  holds and the third does not lie on it, the reading is the reading of
  whether the third lies on that line. Two points fix a line, so the two
  are one relation.
- **Lines the trace holds** are the given segments and stated lines, the
  lines drawn, and the lines a construction puts its point on (note 61
  F2).
- **The measure.** That relation is three points on one line. It is
  measured by J1's bend over the third point and the two farthest-apart
  points the trace names on that line.
- **Several lines.** Where several lines the trace holds apply, and also
  the reading in its own form, all of them are one relation. It is read
  where it shows most, so the measure is the largest of them.
- The same holds for a side-of-a-line reading and a cut-inside reading:
  each has a point on a line for its boundary.

**P3. The order of a meeting point is not measured again.**

- Take the place where two lines meet, on one of them, between or beyond
  two named points of it. Its boundaries are the meeting at one of those
  points, which are the incidences of those points with the other line.
- Where those incidences are read and measured, the order is not measured
  a second time by the meeting point's distance from them (J1).

## Why

- **P1.**
  - D1 and K1 put the box's readings on the item's figure. Note 71
    grounded reading (d) on what every argument must do, which is a claim
    about methods (D3).
  - Review 12 measured the claim false: in one family no stored method
    reads a point inside the figure, and in another the method passes in
    part of the band.
  - In the family where it bit, reading (d) is half the declared collapse
    measure, so it was the same relation with a doubled stop (J1).
- **P2.**
  - The narrow reading bounds a relation (J3). Where the trace holds two
    of the three points on a line, the relation it bounds is the third
    point's incidence with that line. The equivalence is exact, given the
    incidences the trace holds (F2).
  - K3 tells "relation near" from "points near". A point the method
    constructs close to a side, on a line through that side's corner, is
    "points near". The relation, whether the two lines are one, is read on
    the lines' full drawn extent, as K3 reads a bend on what the reader
    sees.
  - Measuring it on the constructed point instead gives one relation
    different measures, depending on which of its equivalent points a
    method names. J1 rules that out.
  - Taking the largest reading follows from the same equivalence. The
    relation fails to hold, visibly, wherever any one line the trace holds
    shows it.
- **P3.**
  - The meeting point lies on the second line exactly, so its order on
    the first changes only where it passes one of the named points. That
    is an incidence of that point with the second line, already measured.
  - Measuring the distance as well gives the incidence a second measure
    (J1).

## What this changes

- **Note 71.** Superseded. N1 and N2 no longer apply.
- **Book I code.**
  - `productions.item_readings` has readings (a)–(c) only. `area_regions`
    and `depth` are removed.
  - `collinear`, `side` and the cut-inside reading of `fig.area_split`
    measure a reading through a line the trace holds by P2
    (`_through_known_line`).
  - `rec.meets` does not measure the order again (P3).
- **Evidence.** It is recorded with the decision that applies this note.
