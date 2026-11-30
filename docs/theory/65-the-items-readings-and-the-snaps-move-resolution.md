# The item's readings, the measure of a snap's move, and short arms

> **Superseded** by [decisions.md, "2026-11-30. Notes that state game or pipeline rules are records; the rule lives in its code"](../decisions.md#2026-11-30-notes-that-state-game-or-pipeline-rules-are-records-the-rule-lives-in-its-code) (2026-11-30). The text below no longer applies; follow the pointer.

> Note 70 amends K1's first bullet (the item's figure is note 59 D1's, L1), closes every snap (L2), names the figure K2 measures (L3), and says which form governs a relation with two (L4). Note 71 added reading (d), a figure's inside, to K1; note 73 P1 withdraws it.
>
> Note 74 Q1 measures reading (b) at a corner of the named figure or of a declared collapse by the bend; Q2 says an incidence the trace holds names its points in K3's sense.
>
> Note 83 R3 withdraws K4's "Given corners" sentence that the named figure's collapses coincide with a bound on each angle: the angle stop is the collapse, by J1's bend.

2026-11-26. Claude's research. Procedure only: no subject content. An
independent trace review of note 64 left three questions open:

- **Which readings bound the box.** Note 64 J6 says the box is the
  item's, but not which readings of the item's points count: those some
  method makes, those the stored method makes, or every one.
- **How a snap's move is measured** when the relation snapped is not an
  incidence, such as an angle that is nearly right.
- **Whether a bend beside a short arm is a collapse,** and what makes a
  point "named" on the line of two others (J1).

The same review found two consequences of the first question: a snap gated
by the stored method's free choice, and one family's box cut by a
hand-written list of readings. It also found that one family's sides
escape the domain's ratio bound, which J5's premise reads as binding every
given length.

This note settles all of them from one requirement, already in note 59
D1: the box is a function of the item and its parameters, so that adding
a method cannot change the sampled distribution (note 15 §7.2).

## What the texts already fix

- **Note 59.** D1: degeneracy is a property of the item's figure. D3: the
  box is never cut for a method.
- **Note 61.** F1: an exact relation is never read off the figure. F2: one
  the box keeps is stated. F4: a figure within the margin of a relation
  snaps to it, because the move is the failure.
- **Note 62.** G1: a family declares the relations its figure can show.
  G2: the declared set is found by a construction, not by review. G4: two
  relations at once snap together only where their joint relation is
  within the margin.
- **Note 64.**
  - J1–J2: one measure for each form (a point at a point, a point on a
    line, three points on one line).
  - J3: a narrow reading is charged to the relations it bounds that are
    themselves within the margin.
  - J4: a snap moves in the figure, and a move larger than the margin is
    not a snap.
  - J5: the scale is the shortest given length, never less than a fifth of
    the longest.
  - J6: the box is the item's. A method's reading never cuts it.
- **DOMAIN.md.** Position and scale are free, and the canvas fixes them.
  Ratios of lengths are bounded by the length boxes.

## Result

**K1. The item's readings are a construction over the item's figure,
fixed before any trace.**

- **The item's figure** is:
  - the given points and the given straight lines (the given segments and
    the stated lines); and
  - the points and lines of the construction the statement asks for, where
    the statement fixes it, drawn as far as the answer draws it.

  A construction is fixed by the statement where every correct answer
  draws it. Where the answer is not unique, its points are a method's free
  choice and not part of the item's figure. Nothing a method adds is part
  of it.
- **The item's readings** are J2's forms applied to that figure:
  - **(a)** every two points: whether they are one place, by their
    distance;
  - **(b)** every point and every drawn segment the figure does not put it
    on, where the foot of its perpendicular falls within the segment: which
    side of the line it lies on, by its gap;
  - **(c)** every point where two drawn segments on different straight
    lines meet (at an end of either, or at a point the figure puts on it),
    with the far ends of the two segments, where the figure does not put
    the three on one line: whether they make a triangle, by J1's bend.
- **One function** computes them, and the box runs it for every family.
  - A configuration with one of them within the margin either lies within
    the margin of a declared relation, which the snap has already put the
    figure on and the problem states (so the reading is no longer one the
    figure leaves open), or it cannot be shown and the box leaves it out
    (J3, J4).
- **A relation is declared (G1)** where an item reading within the margin
  bounds it, and snapping to it leaves the statement meaningful. Whether a
  snap applies is a function of the item's figure alone. A method's free
  choice never gates it.
- **A method's own reading** within the margin is the method's failure
  (J6). It is refused where the trace is made, and a sweep reports it as a
  failure of that method, to be removed by the method's free choices or by
  one of its cases.

**K2. A snap's move is measured on the points, whatever the relation.**

- A snap's move is compared on the points of the item's figure before and
  after the snap, after the similarity that best matches the two (the one
  that minimises the sum of the squared distances; position, turn and scale
  are free).
- Each point's remaining displacement is measured by F4's measure of a
  point at a point, at the figure's scale. The move is the largest of
  them.
- Every snap, whether to an incidence, an angle or an equality of lengths,
  is a snap only where both:
  - the relation's own measure is within the margin (F4); and
  - the move is within the margin (J4).
- Where the relation is within the margin but the move is not, the figure
  cannot be shown, and the box leaves it out. The family's text states that
  set.
- One function measures every snap's move. The snap and the box both call
  it.

**K3. A point is named on the line of two others where the item's figure
puts it there. A bend beside an arm that is itself within the margin is
charged to that pair.**

- **Named.** Three points are named on one straight line where the item's
  figure holds that incidence:
  - a given segment or stated line through them;
  - the construction the statement asks for, which puts its point on a
    line; or
  - a declared relation the snap has put the figure on, which the problem
    then states (F2).

  The relation among them is then "a point on a line", measured by the
  point's gap (J1). Otherwise the three points on one line are a collapse,
  measured by the bend.
- **Short arms.** The bend read on the shorter arm a measures what a
  reader sees: the gap between that arm's end and the line of the other
  arm.
  - Where a is itself within the margin (the two points are one place to
    the reader), the narrow reading bounds the relation "a point at a
    point". By J3 it is charged to that relation and measured by the
    pair's distance, reading (a).
  - Where a is not within the margin but the bend is, the reader sees the
    corner as a straight line with a point on it. That is the collapse the
    bend measures, and it is left out with its margin.
- So J3 does tell "relation near" from "points near": the two are
  different readings, (a) and (c), and each has its own measure.

**K4. The domain's ratio rule binds the sides of the figure the item
names, and J5's floor rests on the canvas, not on that rule.**

- **The ratio rule.** DOMAIN.md bounds the ratio of lengths at 1/5 to 5.
  It binds the sides of the figure the item names (a triangle's, a
  quadrilateral's, a polygon's, a rectangle's), whether they come from a
  length box or from free points. A family that makes those sides from
  free points bounds them by a constraint, as the triangles and
  quadrilaterals made from free points already do.
- **Other given lengths.** The lines the hypothesis constructs from that
  figure, and the joins of a point placed in its frame, follow from the
  figure and the frame. They are not bounded separately. Where one of them
  is short, K1's readings (a) and (b) are what measure it.
- **J5's floor.** The canvas fixes position and scale so that the whole
  given figure fits (DOMAIN.md). A reader therefore sees every gap against
  a drawing whose size is that of the longest given length. That is why
  the scale is never less than a fifth of the longest: a fifth is the
  domain's own bound on the ratio of two of the figure's sides. J5 needs
  no exception for lengths the ratio rule does not bind.
- **Given corners.** Every side of the named figure is then at least the
  scale. So a corner's bend, read on the shorter side, is never less than
  its own angle θ (asin(a·sin θ / s) ≥ θ when a ≥ s, for θ up to a right
  angle). The collapses of the named figure then coincide with the
  domain's own angle bound. A short arm arises only beside the other given
  lengths or the points the statement fixes, where K3 applies.

## Why

- **K1** follows from D1 and J6. The readings that bound the box must be
  fixed by the item alone, or a different method would see a different
  domain.
  - The construction the statement asks for is in the item's figure
    because every correct answer draws it (J6).
  - A line no answer draws is in no figure, so it bounds no reading.
    Reading (b) stops at the segment's span for the same reason. A point
    beyond a segment's end is seen against that end, which is reading (a).
  - Reading (c) is the one feature of two drawn lines at a point that (a)
    and (b) do not see: whether they make one straight line. An angle near
    zero between two drawn segments is seen by (b), as one segment's end
    near the other.
  - With the readings fixed before any trace, the sampled distribution
    (§7.2) is the same whichever methods are stored. Adding a method adds
    no reading to the box.
- **K2** is F4's reason ("the move is the failure") applied to what a
  reader of a dragged figure sees: points.
  - A relation's own measure says whether the figure is near the relation.
    The move says whether the snapped figure is the one the reader was
    shown.
  - An angle failed by δ, with an arm of length a, moves that arm's end by
    about a·δ, which at the figure's scale s is seen as about (a/s)·δ.
    Where a exceeds s, the reader sees a jump larger than the failure.
    G4's reason then applies: a figure moved farther than the margin poses
    a problem the drawing does not resemble.
  - The similarity is taken out because the canvas fixes position, turn
    and scale (DOMAIN.md). A snap that only moves the figure as a whole
    changes nothing the reader can read.
  - Leaving such a figure out is the only choice consistent with F4.
    Showing it unsnapped shows an exact relation within the margin, and
    snapping it shows a jump.
- **K3** follows from J1 and J3.
  - An incidence the figure states is a point on a line, and is measured
    as one.
  - An arm within the margin makes its two points one place to every
    reader. The relation that reading bounds is their coincidence, not the
    corner.
- **K4** reads DOMAIN.md's ratio rule as written: it bounds the figure's
  lengths, and the free-point families already apply it to their sides. A
  polygon whose sides escaped it would have corners that are collapses
  only because a side is short, which is the case K3 charges to the pair.
  J5's floor follows from the canvas, which fits the whole figure, so it
  holds whatever lengths the figure contains.

## What this changes

- **Earlier notes.**
  - K1 reads J6 and settles which readings G1 and J4 are read over.
  - K2 completes J4's move measure.
  - K3 defines "named" in J1 and reads J3 for the bend.
  - K4 restates J5's premise and says which lengths the ratio rule binds.
- **Book I code.**
  - `productions.item_readings` computes K1, and `box_check` runs it for
    every family.
  - Each family whose statement fixes the construction it asks for
    declares that construction as a function of the given figure.
    Hand-written lists of readings are removed.
  - Every snap passes its figure before and after through one move
    function (K2).
  - No snap is gated by a method's choice.
  - Families whose named figure's sides come from free points bound them
    (K4).
