# 141. When a statement has a solution within the target: the model test

**Status:** resolution (Claude, 2026-12-03), applied. Amends note 134
C4 with a decision procedure. Governs: the C4 verdict of a screened part
whose known solutions cite results outside the target (note 134;
content/euclid-book1/procedure/domain/screen/, DOMAIN.md "The trace test").

**The question.** Note 134 C4 puts an item in the domain exactly when a
solution exists that uses only the target's definitions, postulates,
axioms and propositions, and out only when none exists. A screen that
decides by writing such a solution leaves undecided every item whose
known solutions cite results the target does not contain (a theory of
proportion, a later book's theorem) and for which nobody has written a
target-only one: a failed search shows nothing either way. On Book I 71
readable parts were left so. Is existence decidable without the search?

## 1. Existence is truth in every model

When the target's content is a first-order theory (its postulates,
axioms and the readings of the figure as axioms, its propositions as
theorems), Gödel's completeness theorem says a statement in the target's
language has a proof from the target exactly when it is true in every
model of the target's axioms. A proof from the target is a sequence of
the target's productions, so "a target-only solution exists" is "true in
every model". The search is replaced by a question about the models.

For a geometry target the models are known. Book I as the subject
encodes it (the order of points read from the figure, superposition as
the side-angle-side rule, the parallel postulate, and the meeting of two
circles that its first and twenty-second propositions use) is a
Euclidean plane in Hartshorne's sense: Hilbert's incidence, betweenness
and congruence axioms with the parallel axiom and the circle-circle
intersection property. Hartshorne (*Geometry: Euclid and Beyond*,
Springer 2000, §§19-21) proves that the Euclidean planes are exactly the
Cartesian planes F² over the Euclidean fields F (ordered fields in which
every positive element has a square root), with segment arithmetic and
the theory of similar triangles proved inside the plane, without any
continuity axiom. Rectilinear area as the target uses it (equal content,
common notions on figures) has an area function in every such plane
(§§22-23), and equal area there is equal content: by the target's own
application of areas every rectilinear figure has equal content with a
parallelogram on a fixed base in a fixed angle, and two of those with
equal area have equal heights.

## 2. The test

Write the item's statement in the target's language over coordinates:
incidence, order, equality and inequality of segments, angles and
rectilinear areas are polynomial conditions on the coordinates.

**M1. Universal statements.** A statement that for every figure meeting
the hypotheses the conclusion holds is true in every F² exactly when it
is true in the real plane. If it is true in ℝ², it is true over every
real closed field (Tarski: the theory of real closed fields is
complete), and a Euclidean field F lies in its real closure R; a
universal statement true for all points of R² holds for the points of
F², since each condition is the same polynomial test. So it has a
target-only proof. Theorems of incidence, equal or unequal magnitudes,
loci (both directions of "the locus is"), and extremal claims phrased as
comparisons ("this figure is greater than every other of the kind") are
of this form.

**M2. Constructions and other existence claims.** "Find", "construct",
"there is": true in every F² when the required points are got from the
data by intersecting lines and circles (field operations and square
roots), each branch decided by an order condition, and the claim that
the result has the property is an M1 statement. Then the points exist
in every Euclidean plane and the target constructs them. When the
required points are not so constructible (an irreducible equation whose
degree is not a power of two, a cube root, a regular polygon the
constructible numbers do not contain), the statement fails in the plane
over the field of constructible numbers, so no target-only solution
exists and the item is out.

**M3. Outside the language.** The length of a curve, the area of a
figure bounded by arcs, a limit, a number as the measure of a
magnitude, or a curve other than a line or circle as the answer are not
statements over these models; the item is out, as the subject's list of
notions already says.

**M4. A statement for any number of sides** is a schema, one statement
for each number. The item posed in play is one figure with its number
fixed, so each instance is decided by M1 or M2.

A part the test puts in enters D at its weight like any other. Its
stored worked solution is written only if its family is built for a
pool (note 134 C3); the shortest target-only solution then stands as the
intended solution (C4).

## 3. Its keys

The test proves existence, not a particular solution, so it gives no
sketch. Every target-only solution is a sequence of the target's
productions, so a part decided in by the test can add a production key
only if some production of the target is not yet a key of a full trace.
On Book I every production is a unit except the two base moves of the
whole being greater than its part for a single segment and a single
angle (each the composite of two traced productions, a sum then the
whole-greater-than-its-sum axiom, which is how every trace writes it):
so these parts add no production key and need no witness trace.

Pick keys (note 54 C2) depend on the figure: a pick is recorded where the
step's menu has a rival on what the learner holds at that point. No
production-level sketch, the test's or any other, says which picks a
solution makes. The coverage of the pick keys of V(Π) is a separate
question for the whole screen (note 134 C2), not for these parts.

## 4. On Book I

Of the 71 readable undecided parts, the test puts 67 in (M1 or M2: theorems
of incidence and of equal rectangles, loci that are lines and circles,
constructions by lines and circles, extremal comparisons among
polygons), one out (it compares circles by area, M3), and three stay
undecided because their statements cannot be read (a figure not printed,
a corrupted statement, an arrangement the text does not fix).
The per-part verdicts are in the subject's screen, beside the content.
