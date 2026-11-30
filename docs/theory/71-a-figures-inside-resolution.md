# 71. A figure's inside

> **Superseded** by [decisions.md, "2026-11-30. Notes that state game or pipeline rules are records; the rule lives in its code"](../decisions.md#2026-11-30-notes-that-state-game-or-pipeline-rules-are-records-the-rule-lives-in-its-code) (2026-11-30). The text below no longer applies; follow the pointer.

> **Superseded by [note 73](73-readings-through-known-lines-resolution.md) P1** (independent trace review 12 S1): reading (d) is withdrawn. A figure's inside is read only through its points, and its thinness is its declared collapse.

**Status:** research (Claude, 2026-11-26); applied. Governs: Book I box (productions.area_regions, depth, item_readings).

2026-11-26. Claude's research. Procedure only: no subject content.

The stop grids of note 70 L5 found one band where every stored method
fails and every free choice fails with it. Trace review 11 had left the
same band open: "The method needs a case, or the item's figure is missing
a reading." The question is which of the two.

In the band, the item asks about the area of a figure (it is to be
divided, or compared with another). The figure's corners pass the
domain's angle stop, but two opposite sides are so close that every
point inside it is within the margin of a side. The method reads a point
inside the figure against those sides, and the reading is within the
margin. The same holds for any argument about the figure's area. Such an
argument splits the figure into parts and names a point or a line inside
it, and in the band every such point is within the margin of a side.

## What the texts already fix

- **Note 59 D1.** Degeneracy is a property of the item's figure. **D3**:
  the box is never cut for a method.
- **Note 61 F4.** A gap smaller than the margin is seen as no gap.
- **Note 64 J2.** A point against a line is read by its gap.
- **Note 65 K1.** The item's readings are J2's forms over the item's
  figure. A method's reading within the margin is the method's failure.
- **Note 70 L5.** A failure on a stop grid is removed by the method's free
  choices, by a case of the method, or by the box, where the item's
  readings show the item cannot be shown.
- **DOMAIN.md.** Angles stop 1° short of a degenerate figure.

## Result

**N1. A figure the statement speaks of by its area is read by its inside.**

- **Which figures.** A figure the statement speaks of by its area is one
  of:
  - a triangle or four-sided figure the goal compares by area;
  - a figure every equivalent statement of the goal names by area;
  - a figure the statement asks a line to divide.

  These figures are derived from the family's declared goal, not listed by
  hand.
- **The reading.** For each such figure, the item's readings include:
  - **(d)** its depth, the largest distance a point inside it can keep from
    every side's straight line. It is measured by F4 at the figure's
    scale, as reading (b) measures a gap.
- **Where it applies.** The reading applies to convex figures, which every
  such figure in Book I is.
- **Within the margin.** Where the depth is within the margin, every point
  inside the figure is within the margin of a side. No point can be read
  as inside it, so the figure cannot be shown as a figure with an area.
  The box leaves it out (K1, J3–J4).

**N2. The band is the item's, so the box removes it.**

- A method's failure that every point inside the figure would cause is not
  a reading of that method. It is reading (d) of the item, and N1 charges
  it to the item.
- A failure the item's figure does not cause stays the method's (K1). It
  is removed by a free choice or a case, never by the box.

## Why

- **N1** applies F4 to a region.
  - A reader sees an area through its inside: the place where the figure's
    points are and its sides are not.
  - Where every inside point is within the margin of a side, the reader
    sees the sides and nothing between them. The figure is degenerate to
    the reader, which is the case DOMAIN.md's stop names.
  - Its corners can still pass the angle stop. A corner's bend measures
    two sides meeting, not two sides lying side by side.
  - The depth is the one number that says whether any inside point is
    readable. A point at the depth is the deepest a reader can place, and
    a point anywhere else is nearer a side.
- **The figures are those the statement speaks of by area.** A figure only
  named by its sides or angles is read by K1's forms (a)–(c), which
  already see its corners and sides. Area is the one claim that is about
  the inside.
- **N2** follows from D1 and D3.
  - The box is cut only by readings of the item's figure. N1 makes the
    inside one of them, because the statement speaks of it.
  - Every argument for the area has to work inside the figure. A band where
    nothing inside can be read is therefore not a method's narrow choice.
    It is the item's degeneracy.
  - Where the depth is larger than the margin, a method that still fails
    has a choice or a case to find, and K1 still requires it.

## What this changes

- **Earlier notes.**
  - N1 adds reading (d) to note 65 K1.
  - N2 reads note 70 L5's third remedy.
- **Book I code.**
  - `productions.area_regions` derives the figures from each family's
    declared goal.
  - `productions.depth` measures a convex figure's depth.
  - `item_readings` adds reading (d), and `box_check` runs it for every
    family.
