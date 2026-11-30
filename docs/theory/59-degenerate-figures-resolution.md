# Which configurations a family's box may leave out as degenerate

> **Superseded** by [decisions.md, "2026-11-30. Notes that state game or pipeline rules are records; the rule lives in its code"](../decisions.md#2026-11-30-notes-that-state-game-or-pipeline-rules-are-records-the-rule-lives-in-its-code) (2026-11-30). The text below no longer applies; follow the pointer.

> Note 62 G4 and note 64 J4 leave out configurations that cannot be shown; note 64 J6 keeps D3: the box is never cut for a method's reading.

> Note 60 says what D1's "points the item names" are (E1, E2) and which of
> D2's clauses governs (E3, replaced by note 61 F4).

2026-11-26. Claude's research. Procedure only: no subject content. It
settles a question raised by an independent trace review. A subject's
domain stores each sampled item as a family with a declared box of
parameters (note 39, note 15 §7.2). The box may stop short of a
"degenerate figure" (the subject's domain notes). Which configurations
count as degenerate? In particular, may a box leave out a configuration in
which a construction made by the stored method would land on a point
already drawn?

## What the texts already fix

- Note 15 §7.2: the bank estimates the target distribution, and the
  family is that distribution's unit. A family's box is a restriction of
  the item's wording, recorded as `restricted` at translation.
- Note 15 §7.16 rules 1 and 11: a trace is every step a learner takes to
  solve the item, and every admitted method of the item has a trace. The
  method serves the item; the item is not cut to fit a method.
- The decision of 2026-11-26 on the step builder after the fourth trace
  review: no two names stand for one place.
- The subject's domain notes list the restrictions a box may make: angles
  stop 1° short of a degenerate figure, ratios of lengths are bounded, and
  "any" points are placed in the figure's frame.

## Result

**D1. Degeneracy is a property of the item's figure, never of a method.**
A configuration of a family is degenerate when the item's own figure
collapses there: two points the item names fall at one place, a straight
line it names has no length or two lines it names as different fall into
one, a figure it names has no area, or an angle it names is nothing or
two right angles. The item's figure is what its statement names: the
givens, the points and lines its hypothesis says are drawn, and those its
conclusion speaks of.

**D2. A box may leave out only degenerate configurations, and stops short
of them by the domain's margins.** Where a parameter is an angle, the
margin is the domain's angle margin. Where the collapse is a point the
item names falling on another (a set of places of measure zero), the box
leaves out exactly that set, with the reason.

**D3. A method meets its own coincidences.** When a construction the
method makes would land on a point already drawn, inside the box, the
method meets that case: it recognizes it as a case decision and names the
point once, or it makes its construction so that it does not land there
(for example, by laying an auxiliary point off on the other side). The
box is never cut for it.

*Why.* The box estimates where the item's problems lie (§7.2). Cutting it
where a method's construction happens to coincide with the figure would
fit the domain to the solver, so that a different method would see a
different domain, and the distribution would depend on the work it is
meant to measure. The item's own figure is fixed before any method, so a
rule stated on it is the same for every method. Where the item's figure
collapses, the item's words no longer describe one figure (two names for
one place, which the productions refuse), so the configuration is outside
the item, and the domain's margins apply as for every other degenerate
case.

## What this changes

- The decision of 2026-11-26 after the fourth trace review said that a
  case where a construction would land on an existing point is a
  degenerate figure kept out of the box. That sentence is narrowed to
  D1–D3.
- Each subject's box restrictions name the collapse of the item's figure
  they avoid. Book I's are recorded with its families
  (`content/euclid-book1/procedure/domain/families.json`).
- ~~The step builder refuses any new point at a drawn place, so a method
  that reaches one inside a box fails when its trace is made (D3).~~
  *(Superseded by note 60 and note 61 F3: a point at a drawn place is named
  once, and only on a stated datum.)*
