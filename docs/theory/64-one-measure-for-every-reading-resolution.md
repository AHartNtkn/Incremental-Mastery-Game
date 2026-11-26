# One measure for every reading, the scale, and what a snap may move

2026-11-26. Claude's research. Procedure only: no subject content. An
independent trace review of notes 62 and 63 found five things. The measure
of three points on one line still depends on what a method draws. A rule
about which relation a narrow reading shows lives only in a decision. The
scale can shrink with the gap it measures. A snap can move a figure much
farther than the margin. And the box can still depend on a method. This
note settles all five from one requirement: a relation's measure is a
property of the points that show it, so no method can change it.

## What the texts already fix

- The domain's angle margin: a figure stops 1° short of an angle
  collapse, a straight angle included, because a smaller angle cannot be
  read. Ratios of given lengths are bounded (1/5 to 5), and position and
  scale are free.
- Note 59 D1: degeneracy is a property of the item's figure, never of a
  method. D3: the box is never cut for a method.
- Note 61 F4: an exact relation's failure is measured as an angle, a gap
  being measured by the angle it subtends from as far away as the scale.
  A figure within the margin snaps, because the move is the failure.
- Note 62 G3: a relation is measured on every point that shows it, the
  least over its readings. G4: two relations at once snap together only
  where their joint relation is within the margin.
- Note 63 H3: a gap g subtends asin(g / s). H4: a method's free extents
  are kept out of the margin.

## The conflicts

- Note 63 H1 measures three points on one line against a drawn line, and
  counts all three choices where none is drawn. So the measure halves
  where nothing is drawn, or where a method draws the chord between the
  outer two. The middle point's gap from that chord is half the bend at
  the middle point (note 63, *The conflict*). One relation then has
  different measures in different traces, so the box depends on the
  method, against D1.
- A narrow triangle can be narrow because its points are nearly on one
  line, or because two of them are nearly at one place. A measure that
  cannot tell these apart charges a short side to a line relation. A
  decision patched this for one family with a rule no note states.
- With the scale taken as the shortest given segment, a segment the box
  lets shrink becomes the scale. Every gap near it is then measured as
  large (note 63 H5's own reason). H5's fix, a family's declared list,
  was made for one family only.
- A snap computed in a parameter chart, not in the figure, can move a
  point many times the margin.

## Result

**J1. Three points on one line are measured by the bend at the middle
point.** The middle point is the vertex of the triangle's largest angle.
The bend θ is two right angles less that angle. It is read on the shorter
arm: the measure is the lesser of θ and note 61 F4's measure of the gap
that arm's end makes with the line of the other arm, that is
asin(a·sin θ / s), with a the shorter arm. Equivalently, it is the least
of θ and the F4 measures of each outer point from the line through the
other two. The middle point's gap from the outer chord is not a measure.
This holds whatever is drawn, and it replaces note 63 H1 and H2.

**J2. Two points at one place are measured by F4 on their distance.** A
triangle with a short side is near this relation, not near J1's. J1 and
J2 are different relations with different measures. So a narrow reading
is charged to the relation it is near without any further rule. Where
both are within the margin, G4 applies.

**J3. One function measures every reading.** G3 stands: a relation's
failure is the least over the readings that show it. Each reading of
three points is measured by J1, and each reading of two points by J2.
The reading check, the snaps' witnesses, the box's collapses and the
sides of a line all call that one function. A co-exact reading that does
not go through a logged predicate is a defect, because the check cannot
see it.

**J4. A snap moves the figure by its failure, measured in the figure.** A
snap moves the figure to the nearest configuration that satisfies the
relation, measured in the figure by F4, never in a parameter chart. A
move larger than the margin is not a snap. Where a reading puts a relation
within the margin but the move onto it is larger than the margin, the
figure cannot be shown. The box leaves it out, as G4 leaves out two
relations whose joint relation is far, and the box's text states that
set.

**J5. The scale is the shortest given length, but never less than a fifth
of the longest.** The domain bounds ratios of given lengths at 1/5 to 5.
So a given length shorter than a fifth of the longest is a length the
domain does not keep apart from nothing: it is a gap, measured against
the scale, not the scale itself. This makes note 63 H5 a construction,
with no family's list. A family whose given lengths the box does not
bound otherwise is bounded by this rule. Two given points nearer than the
margin at this scale are a collapse of the given figure (note 60 E1),
and the box leaves it out.

**J6. The box is the item's, and a method's reading never cuts it.** The
relations a family declares (G1) and the collapses its box leaves out are
relations among the given points and the points the statement determines.
Every method reads them with the same measure (J3). A method's reading
within the margin of a configuration the box keeps is the method's
failure. The method's free choices remove it (F3, H4), or a case of the
method does. The box is never cut for it. H4 tests every placement the
item admits, not the range one method writes. A box text that states a
cut by a method's reading is withdrawn.

**J7. A sweep is a test at a stated risk, not a proof.** Note 62 G2's
claim that a sweep finds every undeclared boundary is withdrawn. A sweep
of N independent draws misses a band of relative measure p with
probability (1 − p)^N. Book I sweeps every family with N such that a band
of 1% of the box is missed with probability under 1% (N ≥ 459, so 500).
Edge grids cover each declared relation and collapse, and G2's check runs
wherever a trace is made or replayed.

*Why.* J1 is the measure note 63 set out to give: a straight angle bent
by δ, with arms as long as the scale, is measured as δ, the domain's own
margin, with no constant added. It is the only drawing-independent choice
that does so: the middle point's gap from the chord is δ/2, and each
outer point's gap is δ. Reading it on the shorter arm keeps F4's reason:
a bend seen only on a short arm is no more visible than that arm's
end-gap. J2 follows from the same reasoning. A triangle whose shortest
side is short has its largest angle well short of two right angles, so J1
does not measure it as flat; its two near points are J2's relation. That
is why no attribution rule is needed. J4 is F4's own reason ("the move is
the failure"), and G4's reason that a figure moved farther than the margin
poses a problem the drawing does not resemble. J5 follows from the
domain's ratio bound and H5's reason that a scale shrinking with the gap
measures every gap as large. J6 is note 59 D1 and D3 applied to readings.
J7 is arithmetic.

## What this changes

- Note 63 H1–H2 are replaced by J1–J3. H5 is replaced by J5. H4 is read
  with J6. Note 62 G2's completeness claim is replaced by J7.
- Book I: `productions` measures every reading of three points by J1 and
  of two points by J2, in one function. The snaps move in the figure and
  refuse a move over the margin (J4). `figure_scale` follows J5, and the
  families' "scale" lists are removed. A reading within the margin is
  refused in every trace, with no cut for a method's reading (J6).
