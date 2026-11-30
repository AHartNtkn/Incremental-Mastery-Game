# What a degenerate figure is when points fall together, and which margin applies

> **Superseded** by [decisions.md, "2026-11-30. Notes that state game or pipeline rules are records; the rule lives in its code"](../decisions.md#2026-11-30-notes-that-state-game-or-pipeline-rules-are-records-the-rule-lives-in-its-code) (2026-11-30). The text below no longer applies; follow the pointer.

> Note 61 F4 replaces E3's exact-set clause: a degenerate set is left out
> with the margin, and a figure snaps to an exact relation it fails by less
> than the margin. Note 61 F1–F3 say when a coincidence may be named once.

2026-11-26. Claude's research. Procedure only: no subject content. It
settles the open question of an independent trace review on note 59. Note
59 D1 calls a configuration degenerate when "two points the item names fall
at one place". It does not say whether a point "the item names" is one the
item's text letters, one the family letters, or any point the statement
speaks of. D2 has two clauses, an angle margin and an exact set, and does
not say which governs when an angle parameter carries one point onto
another.

## What the texts already fix

- Note 15 §7.2: the box estimates where the item's problems lie. The family
  is that distribution's unit.
- Note 59 D1: degeneracy is a property of the item's figure, never of a
  method. D3: a method meets its own coincidences, and the box is never cut
  for them. *Why*: where the item's figure collapses, "the item's words no
  longer describe one figure".
- The decision after the fourth trace review: no two names stand for one
  place.
- The interfaces are declarative and dragged: a learner can carry a figure
  into any configuration of the box, including a set of measure zero (the
  project's interface decisions; the request that started Book I's work).

## Result

**E1. A configuration is degenerate exactly when the item's statement no
longer describes a figure there.** Something the statement requires does
not exist as it requires: a straight line it requires between two points
has no length, a figure it requires has no area, an angle it requires is
nothing or two right angles, or two things it requires to differ (given as
different, or one taken on, off or beyond the other) fall together. "The
points the item names" in note 59 D1 are the points the statement
requires in these ways, lettered by the item or not.

**E2. Letters alone never make a collapse.** When two points that a family
or a method letters separately fall at one place, and every object the
statement requires still exists as it requires, the configuration is a
problem of the item. It stays in the box. The family gives that place one
name, recorded with the family (the item's own letter where it has one),
and applies it wherever the family's letters are used: in the sampler, the
checker and the interface. Each method meets the case under note 59 D3.

**E3. The margin follows the collapse, not the parameter that reaches
it.** The angle margin applies where the collapse is an angle: an angle the
statement requires becoming nothing or two right angles, or a figure it
requires losing its area that way. Where the collapse is a set of places,
under E1, exactly that set is left out, with the reason, even when an angle
parameter reaches it. A configuration that is not degenerate under E1 is
not left out by either clause.

*Why.* The box is the item's distribution (§7.2). Where the statement
still describes a figure and its conclusion is meaningful, the
configuration is a problem the item poses, so leaving it out would remove
problems of the item. Letters are a representation: two families of one
item, or two methods of one family, may letter differently. A rule stated
on letters would let the domain depend on the representation, as note 59
D1 forbids for methods. What the statement requires is fixed before any
lettering or method. A set of measure zero does not change the sampled
distribution, but the interfaces let a learner drag the figure onto it.
So the item must say what happens there, and the method must have a trace
there. The angle margin exists because a figure near a vanishing angle can
no longer be read. A point collapse has no such neighbourhood: near it the
figure is readable, and only the set itself fails.

## What this changes

- Note 59 D1's "two points the item names" is read as E1, and D2's two
  clauses as E3.
- A family whose box leaves out a coincidence of letters puts that
  configuration back, records the one name it gives the place, and has
  each method meet it. Book I's families record this in
  `content/euclid-book1/procedure/domain/families.json`.
- ~~A construction that lands on a point already drawn, inside the box, is a
  case the method meets (note 59 D3). Where it cannot be laid off
  elsewhere, the step names that point once, and the search, the step
  builder and the replay accept it under that name only.~~ *(Narrowed by
  note 61 F3: a free point is taken elsewhere; a fixed point is named once
  only on a stated datum.)*
