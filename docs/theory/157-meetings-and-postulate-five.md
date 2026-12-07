# 157. Which meetings of straight lines the figure shows, and Postulate 5

**Status:** rule (Claude, 2026-12-07), built in Book I's `productions.py` (`rec.meets`, `post.5`, `def.I.23`) and `tools/solve.py` (`line_meet`, `post5_meets`). Governs: rec.meets reads a meeting only on one of its two finite straight lines; a meeting beyond both is Postulate 5's (post.5), as in Euclid's I.44; Book I's Π holds Post. 5 and Def. I.23. Update this line and the index row when it changes (CLAUDE.md, "How to settle an open question" step 4).

**The question.** Note 134 §3 step 0 asks Π to hold every statement of the target, since a production
missing from Π is a key no sketch can name. Book I's Π had no Postulate 5 (straight lines making the
interior angles on one side less than two right angles meet on that side) and no Definition 23
(parallels never meet). Its solutions took every meeting of two straight lines from the figure, by the
taught reading `rec.meets` (note 64: where a line not yet drawn will meet is not shown by the figure,
so the reading is a skill). Where is such a reading valid, and where must Postulate 5 be applied
instead? (Round-6 review of the bag, F1.)

## 1. What the drawn points show

A reading reads the order of drawn points: which side of a drawn line a point lies on, which point
lies between two others (note 61 F1–F2, note 64). Take the reading `rec.meets` on P, K, C, D: where
the straight line PK meets the straight line CD.

- **The meeting falls on CD (between C and D, or at an end).** Then the ray from P (or K) towards
  the meeting lies inside the angle CPD, which the drawn points show; by the crossbar theorem of
  ordered geometry, which holds without the parallel postulate, the ray meets the segment CD. So the
  meeting follows from the order of the four drawn points. Likewise when it falls on PK.
- **The meeting falls beyond both.** Then neither line has its two drawn points on opposite sides
  of the other line, and no other fact of order among the four points says they meet. In the
  hyperbolic plane, which satisfies every axiom of Book I except Postulate 5, two straight lines can
  carry four points in exactly this order and never meet (two ultraparallel lines, each with two
  marked points, neither segment crossing the other line). So the order of the drawn points does
  not imply the meeting: it is Postulate 5's conclusion, or a proposition's.

This is Euclid's own practice. He reads a straight line produced to meet a drawn straight line off
the figure (I.21's line produced to meet the opposite side), and cites Postulate 5 exactly where two
straight lines are both produced to meet (I.44).

## 2. The rule

- **R1.** `rec.meets` reads a meeting only where it falls on one of its two finite straight lines
  (between their ends or at one). It refuses a meeting beyond both. Where the meeting lies beyond the
  points a solution names the lines by, but between two other drawn points of one line, the
  solution reads it on those.
- **R2.** A meeting beyond both is concluded by `post.5`: from the fact that the interior angles a
  transversal EF makes with EB and FD on the side of B and D are together less than two right
  angles, EB and FD meet on that side. Where along each line they meet is then read as `rec.meets`
  reads it, so the step is a decision with the same options.
- **R3.** A problem whose requested result is a meeting is not discharged by reading it: under R1 the
  figure never shows the meeting of two lines that are not drawn across each other, which is what
  such a problem asks.
- **R4.** Def. 23 is in Π as `def.I.23`: a point on both of two straight lines held parallel is
  impossible. The point lies on a line by its letters or as the figure shows it, read as every other
  incidence is (exact, so outside a supposition the replay refuses it unless a datum or a
  construction puts the point there; note 61 F1-F2). It takes no stated line as an input, since
  inside a supposition positions are read and never taken as inputs (note 52). Π now holds every postulate (1–3 as the base gestures, 4 in the single term for a
  right angle that every right angle is written as, 5 as `post.5`) and every definition a solution
  can apply as a statement.

The solutions apply R2 as Euclid does in I.44: one of the two lines is parallel to a third that the
other meets at a drawn point F; a straight line from a point E of the first to F falls on the
parallels, so the interior angles on the side of the meeting are two right angles (I.29); the angle at
F that the second line makes with EF is part of the angle the third makes (Common Notion 5), so the
interior angles EF makes with the two lines are less than two right angles (I.29's equality with the
whole-and-part inequality added and the common angle taken away), and Postulate 5 applies
(`tools/solve.py` `post5_meets`). Where no drawn point of one of the three lines lies on the side of
the meeting, the solution draws that line on that side and takes a point on it, as Euclid produces the
lines in I.44; a transversal whose points read within the margin is passed over for another (note 64 J6).

## 3. What it changed

Four stored solutions read a meeting beyond both lines. Three now prove it by R2, and one reads it on two other drawn points of one line (R1), and the trace
stage puts `post.5` in the split from them. The domain screen's sketches name `rec.meets` for every
meeting; a sketch that reads a meeting beyond both drawn lines, or whose requested result is a
meeting (R3), names `post.5` instead, and the screen is rerun with it (note 134 C3).
