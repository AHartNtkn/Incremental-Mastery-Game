# What a learner may read off a figure, and where a figure snaps

> **Superseded** by [decisions.md, "2026-11-30. Notes that state game or pipeline rules are records; the rule lives in its code"](../decisions.md#2026-11-30-notes-that-state-game-or-pipeline-rules-are-records-the-rule-lives-in-its-code) (2026-11-30). The text below no longer applies; follow the pointer.

> Note 63 re-reads F3 (free extents, H4) and F4 (the measure asin(gap / scale), H3); note 64 fixes F4's measure of three points on one line (J1–J2), its scale (J5) and the snap's move (J4).

> Note 62 says which relations a family declares (G1–G2), how a relation
> shown by several points is measured (G3), and what a figure within the
> margin of two relations snaps to (G4).

2026-11-26. Claude's research. Procedure only: no subject content. It
settles the open question of an independent trace review on note 60: when
may a coincidence be read from the figure, and when must it be proved?
The same review found configurations, in bands about 10⁻⁷ wide around
each coincidence, where the tests that read "one place" disagree. Note 60
E3 had said that near a point collapse "the figure is readable", which is
false there.

## What the texts already fix

- Note 15 §7.12 item 3: a recognition is emitted where the learner locates
  or classifies among the candidates a figure shows.
- The productions' rule (Book I's `productions.py`): facts are never
  assumed true because the drawing makes them look true. Equalities come
  only from givens, constructions, definitions and propositions.
- Note 59 D3: a method meets its own coincidences. Note 60 E1–E2: a
  coincidence that leaves the statement meaningful is a case of the item.
  The family names its place once.
- The domain's angle margin: a figure stops 1° short of an angle collapse,
  because a smaller angle cannot be read.
- The interfaces are declarative and dragged (note 60, *What the texts
  already fix*).

## The distinction this rests on

Manders (2008, "The Euclidean diagram") separates two kinds of features of
a diagram:

- **Co-exact** features survive every small change of the figure. Examples
  are the order of points on a line, the side of a line a point lies on,
  whether a point is inside a region, and which lines meet. Euclid's proofs
  read these from the diagram.
- **Exact** features fail under a small change. Examples are two points at
  one place, a point on a line not drawn through it, equal magnitudes,
  parallels, and a right angle. Euclid never reads these from the diagram.
  They come from the text or from a proof.

The traces' recognitions already read co-exact features. Reading a
coincidence is reading an exact one.

## Result

**F1. A step reads only co-exact features off the figure.** An exact
relation enters a trace only as a datum (F2) or by a step that proves it.

**F2. An exact relation among the given points that holds in a
configuration is a datum of the problem there.** The family states it with
the problem, as note 60 E2 states one name for one place. Examples are a
given point on a given line, two given lengths equal, and a given angle
right. A recognition may read a stated datum, and a step may use it as a
given.

**F3. A method's free choices avoid exact relations.** Some constructions
put a point on the line they make only so that the line has a name. Such a
point is taken where the learner chooses on that line. A method takes it
at least the margin (F4) away from every point drawn and every point the
method will mark. A point a construction fixes (a midpoint, a foot, a
meeting) is a function of the givens. So its coincidence with another such
point is an exact relation among the givens, and F2 states it. The method
then proves what it uses of the coincidence from that datum. Naming a
point once is justified only by such a datum.

**F4. A figure snaps to an exact relation it fails by less than the
domain's angle margin.** The failure of an exact relation among the givens
is measured as an angle:

- a point off a line, or apart from another point, by the angle its gap
  subtends from as far away as the figure's shortest given length. That
  length sets the scale at which the figure is drawn, and an angle seen
  only from closer up would make a thin figure snap across its whole
  length;
- two lengths unequal, by the difference of the base angles of the
  triangle they make;
- an angle not right, by its difference from a right angle.

A configuration within the margin of a relation is shown and sampled on
it: the interface snaps to it, and the sampler snaps the same way.

- If the relation leaves the statement meaningful, the snapped
  configuration is a case of the item (note 60 E1–E2), stated by F2.
- If it is degenerate (note 60 E1), the snapped configuration is outside
  the item. So the box leaves out the degenerate set together with its
  margin.

This replaces note 60 E3's exact-set clause: every degenerate set is left
out with the margin, whether its collapse is an angle or a set of places.

*Why.* F1 is the line that Euclid's own practice draws (Manders). It is
also the productions' rule, stated for every kind of exact feature, not
only equalities. A learner who reads a coincidence off a figure reads what
a small drag would undo. F2 follows from F1 and note 60: a coincidence
inside the box must be available to the learner, and only the data can
supply it. F3 holds because a free choice that lands on a drawn point is
the method's doing (note 59 D3), and a fixed point's coincidence is the
item's. F4 is needed because a figure has a finite resolution. Two points
10⁻⁷ apart are one point to every reader. A rule without a resolution
leaves bands where the figure shows one thing and the data say another,
and the review found such bands in five families. The domain has one
measure of what can be read, its angle margin. Measuring each failure as
an angle applies that measure without adding a constant. Snapping is how
a dragged figure meets a relation, so the interface and the sampler agree.

## What this changes

- Note 60 E3's exact-set clause is replaced by F4: a degenerate set is left
  out with its margin.
- Recognitions read co-exact features, or stated data (F2).
- Each family declares the exact relations its box meets: snapped and
  stated where meaningful, left out with the margin where degenerate.
  Book I's families record these in
  `content/euclid-book1/procedure/domain/families.json`.
