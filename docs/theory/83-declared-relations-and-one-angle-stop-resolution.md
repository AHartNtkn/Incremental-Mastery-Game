# 83. Every declared relation, read once: snapped incidences, constructed points and the named figure's angle stop

> **Superseded** by [decisions.md, "2026-11-30. Notes that state game or pipeline rules are records; the rule lives in its code"](../decisions.md#2026-11-30-notes-that-state-game-or-pipeline-rules-are-records-the-rule-lives-in-its-code) (2026-11-30). The text below no longer applies; follow the pointer.

**Status:** research (Claude, 2026-11-26); applied, as input to the translate stage's certification of the parameter ranges (decision "A review answers its declared question; other findings are handed on to their stage"). Governs: Book I item readings, box, grids and the named figure's angle stop. Amends note 74 Q1–Q3 (R1, R2, R5, R6) and note 65 K4's "Given corners" (R3).

2026-11-26. Claude's research. Procedure only: no subject content.

**The question.** Independent trace review 14 found that note 74 Q1 is
applied only to some declared relations, and left one question open:

- **S1.** Q1 drops every collapse in a family that snaps a point, and it
  never reads a snapped incidence (a point on the line of two named
  points). A reading of exactly that incidence's three points is then a
  second, smaller measure of it.
- **O1.** Is a reading of points the statement constructs from a declared
  relation's points that relation, or a separate fact? In two families
  such a reading is exactly the relation, at a half or less of its
  measure.
- **S3.** A named triangle's angle stop is measured two ways: by J1's bend
  in one family, and by a bound on each angle in three others. The second
  reads the small corners of a near-flat triangle at half the bend or
  less.
- **S2.** The box reads one given figure against another, where the
  statement fixes nothing about where one stands relative to the other.
- **M1.** Q2's near-pair clause is stated on the pair, not on whether the
  held line is fixed, and the reading's own form can undo it.
- **M2, M3.** A short strip's reason is not computed from its counts, and
  no strip covers a snapped relation, though note 64 J7 asks for one.

## What the texts already fix

- **Note 59.** D1: degeneracy is a property of the item's figure. D2: the
  box leaves out only degenerate configurations.
- **Note 61.** F2: a relation the trace holds is read from that datum. F4:
  a figure within the margin of a relation shows it.
- **Note 64.**
  - J1: one measure for each form (a point at a point, a point named on a
    line, three points none named on the line of the others).
  - J3: a narrow reading is charged to the relations it bounds, where the
    givens fix those points.
  - J4: a reading within the margin with no relation within the margin
    cannot be shown.
  - J7: grids cover each declared relation and collapse.
- **Note 65.**
  - K1: the item's readings, fixed by the item alone.
  - K3: "points near" is charged to the pair.
  - K4: the ratio rule binds the named figure's sides.
- **Note 74.**
  - Q1: a reading whose boundary is a declared relation of the same
    points takes that relation's measure.
  - Q2: a reading through a held line is the third point's gap.
  - Q3: grids count kept draws.
- **DOMAIN.md.** Angles stop 1° short of a degenerate figure. Position and
  scale are free, and the canvas fixes them at translation.

## Result

**R1. Every declared relation takes part in Q1, each read on its own.**

- **The declared relations** are:
  - a corner of the named figure with its two neighbours;
  - three points of a declared collapse;
  - a declared incidence: a point, and the two named points that fix a
    line the family puts it on (by a snap or by the statement).
- **The rule.** A reading of exactly one relation's points takes that
  relation's J1 measure:
  - the bend, for a corner or a collapse;
  - the named point's gap from the line, for an incidence.
- It cuts the box only where that measure is within the margin.
- **Per relation, not per family.** Whether a family snaps decides
  nothing about its other relations. Where a collapse's three points are a
  declared incidence's, the incidence names the point on the line, and the
  gap is the measure.

**R2. A reading of points the statement constructs on a relation's own
lines is that relation.**

- **The rule.** Take a relation R of three points (a corner or a
  collapse). Take also the points the statement constructs on R's own
  lines, the lines through two of R's points, each held there by the
  item's figure (a midpoint, a foot, a point at a stated ratio).
  - A reading of three points from R's points and those points, no two
    within the margin of one place, is R. It takes R's measure, where the
    statement's construction puts the three on one line exactly when R
    holds.
  - The family declares those points with the named figure or the
    collapse, from the statement's words, as a chosen input.
  - The grid records, as an oracle, the least ratio of such a reading's
    own measure to R's measure over its draws. A declaration under which
    the three can fall on one line apart from R shows a ratio near 0.
- **A method's readings.** A method's reading is read the same way, from
  what the trace holds (note 61 F2). Where the incidences and parallels the
  trace holds put the reading's three points on one line exactly when they
  put three of a relation's points on one line, the reading is that
  relation, and the largest of the equivalent readings is taken (note 74
  Q2). The equivalences used are:
  - two points of a held line fix it, so a point is on it when it is on one
    line with any two of its points apart;
  - a point on a held line N that meets the line L at a point apart from
    it is on L exactly when N and L are one line, or when lines the trace
    holds parallel to them, meeting, are one;
  - a line held parallel to a line through a point contains that point
    exactly when it is that line, and two lines meet where lines held
    parallel to them meet.
- **The item's readings** use the same equivalences, over the lines and
  parallels the item's figure holds. A reading none of them ties to a
  relation stays its own reading (J4).

**R3. A named figure's angle stop is its collapse, measured by J1's
bend.**

- DOMAIN.md's "1° short of a degenerate figure" is read on the figure's
  degeneracy. For three corners that is the collapse, which J1 measures by
  the bend at the largest angle, read on the shorter arm.
- A bound on each of the figure's angles that restates this stop is a
  second measure. At the small corners of a near-flat triangle it reads
  the least angle, at most half the bend. It is removed.
- A thin figure with one small angle and no near-straight angle is not a
  collapse. The ratio rule (K4) bounds it.
- Each family with a named triangle declares its collapse. The stored
  methods meet the band the bend admits (note 64 J6).
- **K4's "Given corners".** The sentence that the named figure's
  collapses coincide with a bound on each angle is withdrawn. A corner's
  own angle bounds the bend at that corner, and the collapse of the
  figure is read at its largest angle.

**R4. The item's readings are taken only among points whose places the
statement relates.**

- Where the statement names given figures and fixes nothing about where
  one stands relative to another, the family declares them apart.
- No reading of a point of one against a point or line of the other is
  the item's. The box is never cut for their layout.
- The canvas lays such figures apart, so that every reading between them
  is at least the margin at the figure's scale. The translation applies
  that layout.

**R5. A held line fixes a line where it holds two points apart.**

- A line the trace holds fixes a line to the reader where it holds two
  points that are not within the margin of one place.
- A point's gap is measured only from a line so fixed, by its two
  farthest-apart points.
- A reading whose only line runs through a pair within the margin is that
  pair's distance (K3). No gap from a line through that pair enters the
  maximum, in the reading's own form or through the held line.

**R6. The grid covers every declared relation, and a short strip's reason
comes from its counts.**

- For every declared relation that the family snaps, the grid builds two
  strips: within the margin, which snaps, and from the margin to 4°, just
  outside. The relation is measured before the snap, by the snap's own
  measure.
- A short strip gives one of three reasons, from its counts:
  - no draw falls in it within the ranges;
  - the box leaves out some of the draws placed in it, with the counts;
  - the try budget ran out while the box kept every draw placed.

## Why

- **R1.**
  - Q1's rule is J1 applied to readings, and its reason is the relation,
    not the family. Note 74 named a snapped incidence's measure, the gap,
    and then left the incidence out of the rule. That left a second
    measure of it in the box: a corner read against the join of the point
    to another corner is the middle point's gap from the chord, which is
    less than the point's own gap.
  - Review 14 measured it: in every cut draw the point's own gap was at
    least the margin, and the methods passed.
- **R2.**
  - J1 gives a relation one measure. Where the statement's construction
    makes "these three on one line" hold exactly when R holds, the two are
    one relation. Measuring it by the constructed points gives it a
    second, smaller measure, which Q1's reason rules out.
  - Review 14 found two such readings: a corner against the line of the
    midpoints of its sides, at half the collapse's measure, and the feet
    of two perpendiculars from a point of the base, which lie on one line
    with that point exactly when the apex is straight.
  - Whether the equivalence holds is a fact about the statement's
    construction, so it is a declared input, as the named figure is. A
    declaration that is wrong shows in the oracle: three points on three
    of R's lines can lie on one line apart from R (Menelaus), and then the
    ratio falls towards 0.
  - The equivalences are those of note 74 Q2 ("two points fix a line"),
    with the two that follow from it for held parallels and for two held
    lines through one point. Each is exact given what the figure or trace
    holds (F2), so each ties a reading to a relation only where the two
    are one. Review 14's contrast, a corner against the answer's line
    through a point and the centre, is tied by them to that point's
    incidence with the diagonal, and the methods' readings of the same
    configuration are tied the same way.
- **R3.**
  - DOMAIN.md stops angles short of "a degenerate figure", and D1 says
    what is degenerate: three corners on one line. J1 fixes that
    relation's measure.
  - A bound on each angle reads a different number for the same relation.
    It removes near-flat triangles whose bend is above the margin, and in
    one family it kept a band where the method fails out of sight.
  - K4's sentence relied on each corner's bend being at least its angle.
    That is true at the corner, but the collapse is not read there.
- **R4.**
  - D1 and D2 put the box's readings on the item's figure, and J3 charges
    a reading only where the givens fix those points. A statement that
    names two figures and relates only their measures fixes no place of
    one relative to the other.
  - DOMAIN.md leaves position to the canvas. A cut that follows a
    solver's layout constant is not a function of the item (K1).
- **R5.**
  - Q2 rests on "two points fix a line", which holds for the reader only
    where the reader sees two points. A held line that also holds a point
    far from the pair is seen, and a gap from it is read.
  - Through a pair within the margin, a gap from "their line" is no
    reading of anything the reader sees. K3 charges it to the pair.
- **R6.**
  - J7 asks for grids on each declared relation, and a snapped relation's
    boundary is where the snap and the box meet. Q3 named collapses and
    the least reading and dropped those without a reason.
  - A reason that does not follow from the counts says the box cut what it
    kept.

## What this changes

- **Note 74.** Q1's list, Q2's near-pair wording and Q3's strips: banner
  points here.
- **Note 65.** K4's "Given corners": banner points here.
- **DOMAIN.md.** States R4 beside "Position and scale are free".
- **Book I code.**
  - `families.json` declares incidences (`relations`), points constructed
    on the named figure's lines (`figure.on_lines`), figures apart
    (`figure.apart`), and each named triangle's collapse in place of a
    bound on each angle.
  - `box_readings` and `item_readings` apply R1, R2 and R4.
  - `_through_known_line` applies R5.
  - `tools/sweep.py` applies R6 and records R2's oracle.
  - The stored methods meet the band R3 admits.
- **Evidence.** It is recorded with the decision that applies this note.
- **Left to the translate stage.** One question stays open: a reading of
  two points, one of them constructed as the midpoint of two others, is
  that pair's coincidence at half its measure. R2's equivalences are for
  three points on one line only. The translate stage's certification
  takes it up with the rest of the box.
