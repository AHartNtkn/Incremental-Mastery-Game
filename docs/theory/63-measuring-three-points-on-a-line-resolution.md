# How three points on one line are measured, and the extents a method chooses

> **Superseded** by [decisions.md, "2026-11-30. Notes that state game or pipeline rules are records; the rule lives in its code"](../decisions.md#2026-11-30-notes-that-state-game-or-pipeline-rules-are-records-the-rule-lives-in-its-code) (2026-11-30). The text below no longer applies; follow the pointer.

> Note 64 replaces H1–H2 (three points on one line are measured by the bend at the middle point, whatever is drawn) and H5 (the scale), and reads H4 with its J6.

2026-11-26. Claude's research. Procedure only: no subject content. The
reading check of note 62 G2, run on sweeps of Book I's boxes, refuses
readings that the families' angle margins keep. The refusals come from
one cause. Note 61 F4 measures "a point off a line" as an angle, but
three points on one line can be read as any one of them off the line of
the other two, and the three choices give different measures.

## What the texts already fix

- The domain's angle margin: a figure stops 1° short of an angle
  collapse, because a smaller angle cannot be read.
- Note 61 F4: a point off a line is measured by the angle its gap
  subtends from as far away as the figure's shortest given length. Its
  *Why*: measuring each failure as an angle "applies that measure without
  adding a constant".
- Note 61 F3: a method's free choices avoid exact relations, by the
  margin.
- Note 62 G3: a relation is one relation whichever point shows it, and its
  failure is the least of F4's measures over the readings that show it.

## The conflict

Take three points, one between the other two, bent by an angle δ at the
middle one, with arms as long as the figure's scale. Each outer point is
off the line through the other two by an angle of about δ. The middle
point is off the line through the outer two by about δ/2. Taking the least
of the three, as G3 read alone suggests, halves the domain's margin for
every straight angle. That adds a constant, which F4 forbids. It also
disagrees with the box texts, which state the margin as the angle.

## Result

**H1. A point off a line is measured from a line the figure draws.** A
reading of three points on one line asks whether a point lies on a
straight line. The reader sees a point against a line drawn in the
figure, never against the chord between two points that no line joins.
So the measure is the least of F4's measure over the choices of a point
and a line through the other two that a drawn straight line contains.
Where no straight line through two of the three is drawn, all three
choices count.

**H2. G3 is read with H1.** "Every reading that shows it" means every
point a drawn line shows the relation through. The least is taken over
those.

**H3. "Subtends from as far away as" is read as a distance from the
point.** A gap g, seen from a point as far from it as the figure's
shortest given length s, subtends asin(g / s). A point that far along one
arm of an angle δ is then measured as δ exactly, so F4's measure and the
domain's angle margin agree at the margin.

**H4. A method's free extents are free choices (note 61 F3).** How far a
line is produced, and where on a line a point is taken, are the method's
choices. The method takes them so that no reading it makes is within the
margin, wherever the box allows such a choice. A reading the free choices
cannot keep out of the margin is the item's, and note 62 G1–G4 apply.
This narrows note 59 D3 only where no free choice is left: there the
configuration, not the method, makes every placement unreadable.

**H5. The scale is a length the box bounds.** F4's "shortest given
length" is taken over the given lengths that the box keeps away from
nothing (the domain's rule that ratios of lengths stay within bounds). A
given length the box lets shrink, such as a line drawn from a free given
point to a corner, is a gap the relation measures, not the scale it is
measured against. A family names those lengths where its given figure has
others.

*Why.* H1 is F4 applied to what is drawn: F4 measures what a reader can
see, and a reader judges a point on a line by the line on the page. With
H1, the bent line above is measured as δ, the domain's own margin, with
no constant added. For a point near a drawn segment between its ends, H1
measures the point's gap from that segment, which is what the snap
measures, so the snap and the check agree. H4 follows from note 59 D3
and note 61 F3: an extent the method chose is the method's doing, so a
reading made unreadable by it is the method's fault, not the item's. H5
holds because a scale that shrinks with the gap measures every gap as
large: a point drawn next to a corner would never be within the margin of
it, and the figure would show two places the reader cannot tell apart.

## What this changes

- The reading check (note 62 G2) measures three points on one line by
  H1. In Book I, the drawn lines are passed to the reading predicates by
  `Trace.step` and by `productions.reading_findings`.
- Methods choose produced lengths and taken points by H4.
