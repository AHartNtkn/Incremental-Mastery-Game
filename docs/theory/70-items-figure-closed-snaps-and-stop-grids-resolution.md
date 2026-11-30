# 70. The item's figure, closed snaps, the figure a move is measured on, and grids on the stops

> **Superseded** by [decisions.md, "2026-11-30. Notes that state game or pipeline rules are records; the rule lives in its code"](../decisions.md#2026-11-30-notes-that-state-game-or-pipeline-rules-are-records-the-rule-lives-in-its-code) (2026-11-30). The text below no longer applies; follow the pointer.

**Status:** research (Claude, 2026-11-26); applied. Governs: Book I box (productions.box_check, statement_figure; the snaps in tools/solve.py).

> Note 71 reads L5's third remedy for a figure whose inside cannot be read (N2).

2026-11-26. Claude's research. Procedure only: no subject content. An
independent trace review of note 65 found four gaps and left three
questions open:

- **The item's figure.** Note 65 K1 took the item's figure to be the
  given points and lines plus the construction the statement asks for. It
  left out the points a proof's statement fixes and names. Note 59 D1 and
  note 64 J6 include them.
- **Snaps that are not closed.** A snap moves the figure, but the declared
  relations are not measured again afterwards. A figure can then lie
  within the margin of a second relation it does not state.
- **The figure a move is measured on** (open). Note 65 K2 measures a
  snap's move "on the points of the item's figure", which with K1 includes
  an answer. K2's reason speaks only of the figure the reader is shown.
- **A relation with two forms** (open). A right angle can be read as an
  angle, or as a foot of a perpendicular falling at a corner. J1 gives one
  measure per form, but not which form governs.
- **Which bounds the grids cover** (open). Note 64 J7 asks edge grids to
  cover each declared relation and collapse. It does not say whether the
  domain's stops (angle, ratio and the family's stated constraints) count.
  The stored methods fail in narrow bands at those stops, which 500 draws
  cannot see.

## What the texts already fix

- **Note 59 D1.** The item's figure is "the givens, the points and lines
  its hypothesis says are drawn, and those its conclusion speaks of".
- **Note 61 F4.** A figure snaps to a relation it fails by less than the
  margin, because the move is the failure.
- **Note 62 G4.** Two relations at once snap together only where their
  joint relation is within the margin.
- **Note 64.**
  - J1: each relation has one measure, fixed by its form.
  - J3: a narrow reading is charged to the relations it bounds that are
    themselves within the margin.
  - J4: a move larger than the margin is not a snap.
  - J6: the box is the item's, among "the given points and the points the
    statement fixes".
  - J7: a sweep is a test at a stated risk.
- **Note 65.**
  - K1: the item's readings, over the item's figure.
  - K2: a snap's move, on the points.
  - K4: the ratio rule binds the sides of the figure the item names.

## Result

**L1. The item's figure is note 59 D1's.** This amends note 65 K1's first
bullet. The item's figure is:

- the given points and lines;
- the points and lines the hypothesis says are drawn;
- the points the conclusion names, and the lines it names through them;
- the construction the statement asks for, where every correct answer
  draws it.

Further rules:

- **Construction from the declaration.** A family builds each point from
  its declared construction (a midpoint, a meeting, a foot, the meeting of
  two bisectors, a cut), as a function of the given figure. It also
  declares each line the statement names. Nothing is a list of readings.
- **One name.** A point that falls at the place of a point already in the
  figure takes that point's name (note 60 E2). The lines through it are
  then lines through that point.
- **Free extents.** A free extent on a fixed line is not a point. The line
  is drawn from its fixed point as far as the figure's scale, which is how
  far F4 views every gap.
- **Unique answers only.** An answer that is not unique has no points in
  the item's figure, as in K1.

**L2. A snap is closed.**

- After a snap moves the figure, every declared relation is measured
  again on the snapped figure.
- A relation then within the margin snaps jointly with the first. The
  joint snap must keep its move within the margin, measured from the
  figure before any snap (G4, K2). Otherwise the box leaves the figure out.
- So snapping a snapped figure changes nothing: snap(snap(x)) = snap(x).

**L3. K2 measures the figure the reader is shown: the given figure.**

- The move of a snap is measured on the given points, and on the points
  the hypothesis draws from them.
- The points the conclusion names, and an answer's points, are not part of
  the measure.

**L4. A relation is snapped by the measure of the form its statement
gives it. The readings it bounds are charged to it.**

- A relation stated as an angle (an angle right, two angles equal) is
  measured as an angle (F4). A relation stated as an incidence is measured
  by J1's gap or bend.
- A reading of the item's figure that the relation bounds (a foot at a
  corner, which holds exactly where the angle is right) is charged to the
  relation (J3). The cases are:
  - **The relation is within the margin.** The figure snaps where K2's
    move allows. Otherwise it is left out.
  - **The reading is within the margin but the relation is not.** The
    figure cannot be shown, and it is left out (J4).
- A relation is declared where the item's figure can show it within the
  margin. That is either through one of its readings (K1) or through one
  of its own angles, measured as an angle.

**L5. The grids of J7 cover every stated bound of the box.**

- A stated bound is any of:
  - a parameter's range end;
  - the domain's angle stops of the named figure: every angle at least 1°
    from a collapse, and every interior angle at most 179°;
  - the domain's ratio stop: every side at least a fifth of the longest;
  - each constraint a family states as a bound on a measure of its
    parameters or of its named figure.
- For each bound, the grid draws configurations of the box within three
  margins inside that bound:
  - for an angle, within 3° of the stop;
  - for a ratio, the shortest side within three F4 gaps of its stop, that
    is, at most (1/5)(1 + 3 sin 1°) of the longest;
  - for a parameter, within three margins of its range end, in the
    parameter's own measure.
- Each grid has 500 draws, J7's number for a band of 1% of the strip.
- Grids are built from the declarations: the parameters' ranges and the
  family's named figure. Every stored method runs on them with every
  check.
- A failure there is removed in one of three ways:
  - by the method's free choices;
  - by a case of the method;
  - by the box, where L1's readings show the item cannot be shown.

## Why

- **L1** is note 59 D1, which K1 narrowed without a reason.
  - K1's own reason ("every correct answer draws it") holds for every
    point the statement fixes and names: every correct proof draws it.
  - A point fixed by the statement is not a method's free choice. So K1's
    remedy for a method's reading (the method's free choices) cannot reach
    a reading of it. Only the box can.
  - A free extent has no fixed end. F4 views every gap from as far as the
    scale, so an extent drawn that far is how the line is read.
- **L2** follows from F4 and G4.
  - A snap's purpose is that the shown figure lies on every relation it is
    within the margin of.
  - A snap that leaves the figure within the margin of a second relation
    has not done that. G4 already says how two relations snap together.
- **L3** is K2's reason. The reader sees the given figure while it is
  dragged and snapped. The points a conclusion or an answer names are
  functions of the given figure, and they move with it however the figure
  is dragged.
  - Near some configurations they move far for any small drag. For
    example, a line through two near points turns sharply. That is the
    item's own conditioning, not a jump the snap adds.
  - Measuring them would charge every snap with the item's conditioning,
    and leave out figures the reader sees move by less than the margin.
- **L4** is J1 ("fixed by its form") applied to the statement. The form a
  relation has is the one the statement gives it. J3 already charges a
  narrow reading to the relations it bounds.
  - A foot falling at a corner is a reading that the right angle bounds.
  - Snapping on the reading's measure would make the snap depend on which
    of the item's points happens to show the relation. That is the
    dependence K1 removes.
- **L5** is J7's arithmetic, applied where the box has its edges.
  - A stated bound is an edge of the box as much as a collapse is. A band
    of 0.1% of the box at a stop is missed by 500 draws over the whole box
    with probability about 0.6.
  - A strip within three margins of each bound makes such a band a large
    part of what is drawn.
  - Building the strips from the parameters' ranges and the named figure
    keeps them from being a hand list.

## What this changes

- **Earlier notes.**
  - L1 amends note 65 K1's first bullet.
  - L2 completes F4 and G4 for snaps.
  - L3 names K2's figure.
  - L4 reads J1 for relations with more than one form.
  - L5 completes J7.
- **Book I code.**
  - `item_figure` builds the statement's points from each family's
    `construct` entries and the lines it names. A unique answer
    (`solve.ANSWER`) is added to them.
  - Every snap runs to a fixed point.
  - The move is measured on the given figure.
  - The named figure's ratio stop is applied by the box in every family.
  - Grids on every stated bound run with the sweeps.
