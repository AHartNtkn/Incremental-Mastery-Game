# One measure for each kind of relation, the scale, and what a snap may move

> **Superseded** by [decisions.md, "2026-11-30. Notes that state game or pipeline rules are records; the rule lives in its code"](../decisions.md#2026-11-30-notes-that-state-game-or-pipeline-rules-are-records-the-rule-lives-in-its-code) (2026-11-30). The text below no longer applies; follow the pointer.

> Note 65 says which readings J4 and J6 are read over (K1), completes J4's move measure (K2), defines "named" in J1 and reads J3 for the bend (K3), and restates J5's premise (K4). Note 70 L5 completes J7: the grids cover every stated bound of the box.
>
> Note 74 Q1 says a reading whose boundary is a declared relation of the same points takes that relation's J1 measure (J4 governs only readings with no declared relation behind them), and Q2 measures a reading through a line the trace holds by the third point's gap, the line's two points read apart.

2026-11-26. Claude's research. Procedure only: no subject content. An
independent trace review of notes 62 and 63 found five problems:

- The measure of three points on one line still depends on what a method
  draws.
- A rule about which relation a narrow reading shows exists only in a
  decision.
- The scale can shrink with the gap it measures.
- A snap can move a figure much farther than the margin.
- The box can still depend on a method.

This note settles all five from one requirement: a relation's measure
comes from the relation's own form and points. Neither a method nor a
drawing can change it.

## What the texts already fix

- **The domain.**
  - A figure stops 1° short of an angle collapse, a straight angle
    included, because a smaller angle cannot be read.
  - Ratios of given lengths are bounded (1/5 to 5).
  - Position and scale are free.
- **Note 59.** D1: degeneracy is a property of the item's figure, never of
  a method. D3: the box is never cut for a method.
- **Note 61 F4.** An exact relation's failure is measured as an angle. A
  point off a line, or apart from another point, is measured by the angle
  its gap subtends from as far away as the scale. A figure within the
  margin snaps, because the move is the failure.
- **Note 62.**
  - G3: a relation is measured on every point that shows it.
  - G4: two relations at once snap together only where their joint
    relation is within the margin.
- **Note 63.**
  - H3: a gap g subtends asin(g / s).
  - H4: a method's free extents are kept out of the margin.

## The conflicts

- **H1 depends on the drawing.** Note 63 H1 measures three points on one
  line against a drawn line, and counts all three choices where none is
  drawn.
  - So the measure halves where nothing is drawn, or where a method draws
    the chord between the outer two points.
  - One relation then has different measures in different traces, and the
    box depends on the method, against D1.
- **The least over every reading is not a measure.** G3 takes the least
  over the readings that show a relation. But points a construction fixes
  can show a relation at any gap: halving a segment again and again
  shrinks the gap without limit.
  - Some readings are narrow because two of their points are near one
    place, not because the relation they bound is near.
  - A decision patched this for one family with a rule no note states.
- **The scale can shrink with the gap.** Taken as the shortest given
  segment, the scale becomes any segment the box lets shrink. Every gap
  near it is then measured as large, which is note 63 H5's own reason.
  H5's fix, a list declared by each family, was made for one family only.
- **A snap can move too far.** A snap computed in a parameter chart, not
  in the figure, can move a point many times the margin.

## Result

**J1. Each exact relation has one measure, fixed by its form.** The
measure uses the relation's own points and nothing drawn:

- **A point at a point:** F4 on their distance.
- **A point on a line:** F4 on the point's gap from the line.
- **Three points on one line, none of them named as a point on the line
  of the other two:** this is an angle collapse, as at a vertex whose
  angle nears two right angles.
  - It is measured by the bend at the middle point, which is the vertex of
    the triangle's largest angle. The bend θ is two right angles less
    that angle.
  - The bend is read on the shorter arm a: the measure is F4's measure of
    the gap that arm's end makes with the line of the other arm,
    asin(a·sin θ / s).
  - At arms as long as the scale, a straight angle bent by δ measures δ,
    the domain's own margin. The given angles keep the domain's 1° bound in
    each box as well; this measure is what a reading of the three points,
    and a collapse, use.
- **Lengths and angles:** F4's other bullets stand.

The relation's measure is the one a family declares, the one the box's
collapses use, and the one the snaps use. It replaces note 63 H1 and H2.

**J2. A reading is measured by the form of what it reads.** The measures
are those of J1, with nothing drawn taken into account:

- which side of a line a point lies, or whether it is on the line: the
  point's gap from the line;
- whether two points are one or which comes first: their distance;
- whether three points make a triangle: J1's bend, read on the shorter
  arm.

One function computes each form. Every production, the reading check,
the box and the snaps call it. A co-exact reading made outside these
functions is a defect, because the check cannot see it.

**J3. A narrow reading is charged to the relations it bounds that are
themselves within the margin.** A reading's boundary is an exact relation
among the points it reads. Where the givens fix those points, the
boundary is one of the item's relations or a union of them: a right
triangle collapses when either leg vanishes, and each leg is a relation
of its own. G3 is read this way. A reading shows a relation, but the
relation is measured by J1, not by the reading. So:

- where a reading is within the margin, each relation it bounds whose J1
  measure is within the margin snaps (F4, G4);
- where none of them is within the margin, the figure cannot be shown
  (J4).

No reading can then move a figure onto a relation the figure is far from.

**J4. A snap moves the figure by its failure, measured in the figure.**

- A snap moves the figure to the nearest configuration that satisfies the
  relation. The distance is measured in the figure by F4, never in a
  parameter chart.
- A move larger than the margin is not a snap.
- A figure cannot be shown where:
  - a reading of points that the statement fixes is within the margin,
    but no relation it bounds is (J3); or
  - the move onto the relation is larger than the margin.
- The box leaves such a figure out, as G4 leaves out two relations whose
  joint relation is far, and the box's text states that set.

**J5. The scale is the shortest given length, but never less than a fifth
of the longest.** The domain bounds ratios of given lengths at 1/5 to 5.

- A given length shorter than a fifth of the longest is therefore not a
  length the domain keeps apart from nothing. It is a gap, measured
  against the scale, not the scale itself.
- This makes note 63 H5 a construction, with no family's list.
- Two given points nearer than the margin at this scale are a collapse of
  the given figure (note 60 E1).

**J6. The box is the item's, and a method's reading never cuts it.**

- The relations a family declares (G1) and the collapses its box leaves
  out are relations among the given points and the points the statement
  fixes, including the points of the construction it asks for.
- A reading by a method's own construction within the margin, in a
  configuration the box keeps, is the method's failure. The method's free
  choices remove it (F3, H4), or a case of the method does. The box is
  never cut for it.
- H4 tests every placement the item admits, not the range one method
  writes.

**J7. A sweep is a test at a stated risk, not a proof.** Note 62 G2's
claim that a sweep finds every undeclared boundary is withdrawn.

- A sweep of N independent draws misses a band of relative measure p with
  probability (1 − p)^N.
- Book I sweeps each family with N such that a band of 1% of the box is
  missed with probability under 1% (N ≥ 459, so 500).
- Edge grids cover each declared relation and collapse, and G2's check
  runs wherever a trace is made or replayed.

## Why

- **J1** gives each relation the measure of what it is.
  - A point on a line is seen as its gap, which is F4's first bullet.
  - An angle collapse is the domain's angle margin. The middle point's gap
    from the chord is half the bend, so using that gap would halve the
    domain's margin (note 63, *The conflict*). Reading the bend on the
    shorter arm keeps F4's reason: a bend seen only on a short arm shows
    no more than that arm's end-gap. A reading of three points asks
    whether they lie on one line, not how large the bend is, so a long arm
    shows a small bend by its end-gap, as F4 measures any point off a
    line.
- **J2** takes the same forms for readings, so a reading and the relation
  it bounds agree wherever their forms agree.
- **J3** follows from J1. A reading can be narrow because the relation it
  bounds is near, or because the givens fix its points near one another.
  Only the relation's own measure tells which. Charging a reading to a
  relation the figure is far from would move the figure farther than the
  margin.
- **J4** is F4's own reason ("the move is the failure"). It is also G4's
  reason: a figure moved farther than the margin poses a problem the
  drawing does not resemble.
- **J5** follows from the domain's ratio bound, and from H5's reason that
  a scale shrinking with the gap measures every gap as large.
- **J6** is note 59 D1 and D3 applied to readings. The points the
  statement fixes are the same for every method, so the box stays the
  item's.
- **J7** is arithmetic.

## What this changes

- **Earlier notes.** J1–J3 replace note 63 H1–H2 and read note 62 G3. J5
  replaces H5. H4 is read with J6. J7 replaces note 62 G2's completeness
  claim.
- **Book I code.**
  - `productions` measures each form in one function.
  - The snaps measure each relation by J1, move in the figure, and leave
    out a figure they cannot show (J3, J4).
  - `figure_scale` follows J5, and the families' "scale" lists are
    removed.
  - A reading within the margin is refused in every trace. Nothing maps a
    method's reading to a cut of the box (J6).
