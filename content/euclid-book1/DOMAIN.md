# Book I domain: what the skill side reads

D is the set of problems the mastery target asks for: the target the
project lead chose on 2026-11-24 is to *use Book I's results and solve new
riders; Euclid's own proofs are practice material, not things to memorize*
(the project lead's words (file removed 2026-12-07; see git history) §10). The sample stage
(`procedure/tasks.md` row 1) samples D and writes all of it that the skill
side reads into `procedure/domain/statements.json`; its sources, search and
screen are its own record (`procedure/domain/README.md`), which the skill
side never opens (`procedure/tasks.md` row 2).

## What `statements.json` holds

One entry per problem of the sample:

- a traced problem: `id` (its family's id, one sampled problem per family),
  `family`, `params` (its figure in the family's parameters) and `weight`;
- a requested result no family names yet: `id` (`u` and a digest of its
  words), `family` null, `statement` (the requested result in our words, the
  whole statement and nothing else) and `weight`.

A weight is the number of sampled parts that ask for the problem, a part
read in several ways sharing its one part among its readings
(note 50 H4), so the weights are D's frequencies. A part that asks only to
reproduce a statement of the text has weight 0 and is not listed (the
project lead's target; decision of 2026-11-26 in the decisions log (removed 2026-12-08; see git history)).
Nothing in an entry, its id or the order of the file says where a problem
was found.

## The trace test (note 39 S3, note 134 C4)

A problem is in D exactly when Book I alone solves it (the project lead,
12-02 18:24, "Any solvable with Book I alone"; design A6): it has a worked solution every step of which applies Book I's
definitions, postulates, axioms or propositions, or the definition of a
notion the item's statement uses. A notion a later book defines enters by
its definition (one production per definition), and any property of it the
solution needs is proved inside the solution from Book I. So these are in
when Book I solves the item:

- Book II: the rectangle contained by two straight lines (a rectangular
  parallelogram on them), the gnomon.
- Book III: a straight line or circle touching a circle, distance from the
  centre, segments and sectors, the angle of or in a segment, arcs (equal
  arcs, the middle of an arc), equal circles.
- Book IV: a figure inscribed in or described about another.
- Loci: the places of a point satisfying conditions, found and proved by
  Book I.

Words that name a Book I magnitude are read as that magnitude, since the
item is then solved by Book I:

- Equal arcs are arcs that coincide when their circles are applied; an arc
  greater than another contains an arc equal to it. A comparison of arcs is
  proved by applying the sectors on equal angles at the centres (equal
  circles, `def.III.1`, with the circle's definition and I.4's
  superposition). "An angle is measured by (half) its arc" says the angle
  equals (half) the angle at the centre on that arc.
- A length or angle stated in a unit, when it only names a given magnitude
  (a line of 2 inches, a given angle of 40°), is that given magnitude. An
  angle of a whole number of degrees that is a multiple of right angles or
  of their parts Book I constructs (90°, 180°, 60°, 45°, 30°) is that
  multiple. The item is out for numbers only when it asks to compute a
  number (a length, an area, a count of degrees).
- "The product of two lines" in an equality of areas is the rectangle they
  contain; a statement that an area is a number, or that needs
  incommensurable cases or limits, is out.
- A statement about rectangles or angles is in even when its usual proof
  uses similar triangles, because Book I proves that equiangular triangles
  ABC, DEF give equal cross rectangles (AB, EF equal to DE, BC): put E at B
  with D on BC and F on BA; the angle BDF equals the angle A, so A, C, D, F
  lie on one circle (the converse of the angles in a segment, by reductio),
  and the two secants from B give the rectangles BA, BF and BC, BD equal
  (each the square on the tangent, by I.47 and the gnomon). Only a
  statement that itself asserts a ratio, a proportion or similarity is out.

An item is out only when no such solution exists:

- Book V on: ratio and proportion of magnitudes in general, similar
  figures, duplicate ratio (Book I has no theory of proportion; a ratio of
  small whole numbers between like magnitudes reads as multiples and is
  in when Book I solves it).
- Other subjects: arithmetic, algebra, trigonometry, computing measures in
  numbers, solid geometry, mechanics, conics, limits.
- A request to define or state something, with nothing to solve.

An item whose statement passes but whose known solutions cite results
outside Book I is decided by the model test of
[note 141](../../docs/theory/141-book-one-solvability-by-models.md): a
Book-I-only solution exists exactly when the statement holds in every
Cartesian plane over a Euclidean field, which a universal statement true
in the real plane does (M1), and a construction does when its points are
got by lines and circles (M2). Such an item needs no production sketch:
every Book-I-only solution applies Book I's productions, whose keys are
units already. Which construction each of its steps is for, and which
rival results it picks between, that argument does not fix, so it is
sketched at the grain of its choices like every other item (note 134 §4).

## Readings

A word the sources use in more than one sense, or a result they grant, is
read the same way in every family:

- *Rectangle.* The term is defined two ways: as a right-angled
  parallelogram, and as an oblong (all its angles right angles, not all its
  sides equal). The two readings give different hypotheses, so a problem
  about "a rectangle" is two problems sharing its weight, ½ each
  (`rectangle_point_squares`: a parallelogram with one right angle, the
  others by I.29; `rectangle_point_squares_oblong`: four right angles, the
  parallels by I.28, width and height unequal).
- *Self-pairing.* I.4, I.8 and I.26 are stated of two triangles and are not
  applied to a single triangle paired with itself, so the productions
  refuse a triangle paired with itself (trace review 3 O2).
- *Granted results.* A result a problem grants by name ("having proved this
  proposition") is in the family's palette and recorded as `granted`; a
  statement it does not name, such as a corollary of the granted result, is
  masked when it contains the requested result
  ([note 55](../../docs/theory/55-granted-results-and-obligations.md)).

## Families and their boxes

- `procedure/families.json`: one family per in-support part, in
  our own words. Each family has its givens, requested result, parameters
  with declared ranges, constraints, and its checker (`proof`,
  `construction` or `value_with_proof`, defined in `productions.py` at P
  step 2). Parameters range over declared
  boxes, each narrower than the wording, and step 4 records every one of
  them as `restricted`: angles stop 1° short of a degenerate figure; ratios
  of lengths are bounded by the length boxes (sides in [0.1, 0.5] give
  ratios from 1/5 to 5); points the item calls "any" or "given" are placed
  in the figure's own frame, with a range reaching one figure-width beyond
  every side and including its sides and vertices, unless the item's own
  words exclude a place (`rectangle_point_squares`: P is joined to the four
  corners, and a straight line joins two different points, so P is not a
  corner). Position and scale are free, and the canvas fixes them at
  translation. Given figures the statement does not relate (families.json
  "figure" "apart", e.g. `sss_equal_in_every_respect`'s two triangles) are
  laid apart by the canvas, every reading of one against the other at
  least the margin at the figure's scale, and no reading between them is
  the item's (note 83 R4). The item's figure is itself read, at the margin of note 64 (J2–J5),
  by the readings of note 65 K1: a configuration where two of its points
  are within the margin of one place, a point is within the margin of a
  drawn segment the statement does not put it on, or two drawn segments
  through a point are within the margin of one straight line, is left out
  (`productions.box_check`, `item_readings`), unless a family's snap puts
  the figure on that relation and states it. The item's figure is the
  given points and lines with the construction the statement fixes, never
  what a method draws. No other reading cuts the box: a figure's inside
  is read only through its points ([note 73](../../docs/theory/73-readings-through-known-lines.md) P1).
  Every bound a family states on its figure or its parameters (a ratio of
  lengths, two angles the statement makes unequal, a convex or simple
  figure, the angles round a point) is declared in `families.json`
  "bounds" and applied by the box (`productions.stated_bounds`,
  `param_bounds`); the prose constraint states its reason. The sweeps and
  stop grids are built from the same declarations (`tools/sweep.py`, the
  pipeline's sweep stage).
- A construction the item's hypothesis states as made ("if AD be joined",
  "perpendiculars be let fall", "the middle points are joined") is part of
  the given figure: its lines are given segments, and what the hypothesis
  says of them is a given fact. A construction the item tells the learner
  to make ("cut off AD ... and join BD", "draw a straight line"), and every
  line the proof needs besides, is a step on the trace.
- A result the item grants by name ("having proved this proposition",
  "assuming Proposition XXXII") is in the family's palette and recorded as
  `granted`; a statement it does not name, such as a corollary of the
  granted proposition, is masked when it contains the requested result
  ([note 55](../../docs/theory/55-granted-results-and-obligations.md)).
