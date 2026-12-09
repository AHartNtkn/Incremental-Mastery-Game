# Book I domain: which problems belong to the subject

D is the set of problems the mastery target asks for. The target, chosen by
the project lead on 2026-11-24, is to *use Book I's results and solve new
riders; Euclid's own proofs are practice material, not things to memorize*.
So a problem that asks only to reproduce a statement of the text is not in D.
The trace test and the readings below say which other problems are in D.
Collecting (P step 1) applies them to every problem the sources set, and
keeps those in D in `procedure/domain/collect/`.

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
  about "a rectangle" is two problems, one for each reading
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
