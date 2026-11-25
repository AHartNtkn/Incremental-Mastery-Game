# Book I teaching interfaces (subject specifics of brainstorm 08)

Subject content: Anthony is the learner for this subject and does not read
this file (decision 2026-11-25). The organization and gates are in
`docs/brainstorm/08-building-teaching-interfaces.md`; code is in
`interfaces/`.

## Workspace and gestures

- **Constructions:** the player drags a compass from a centre to a point,
  joins and extends with a straightedge, and marks a crossing by tapping it.
  These are base (README), performed by the player and never automatic:
  the prototype's automatic intersections are gone.
- **Inferences** are statement and reason: tap a rule card on the shelf,
  fill its premise slots by tapping figure parts and earlier ledger lines,
  name the conclusion's two segments by tapping their end points (a
  repeated point is blocked), then commit. One commit per inference (a
  declared ordered bundle). Premises of one type are read as a set: the
  same premises tapped in another order are the same move. The interface
  never writes a conclusion; a wrong conclusion, premise or rule can be
  committed and is graded (lesson: refused with the reason; test: kept,
  marked unsound, and everything derived from it is unsound).
- **The shelf is a menu:** the cards of the item's palette on the declared
  `rules` menu that have a type-correct binding in the current state. With
  two or more on it, picking one is a graded choice keyed by the picked
  card and the menu class (`choose[X|options]`); not picking the others is
  not graded (note 15 §7.15 item 5, revised). A negative judgment is graded
  only where the interface asks for it as its own commit. Whether a choice
  is posed, and with which menu, can depend on the order of the moves.
  Open (DAG thread): whether a choice gate on one menu covers the same
  choice on a larger menu.
- **Recognition** questions (find the alternate angle, the matching pair of
  triangles, a yes/no judgment of congruence data) are answered by picking
  one of every type-correct option; the buttons are ordered per seed, and
  the right answers are drawn per seed (labels, which pairs carry which
  pattern), so no letter or position pattern carries over from the worked
  example.
- **Tools** (a proved construction used again) are holes. Implemented
  today: compact only. Citing the tool on its input with a side adds the
  apex and its two segments and writes no statement; stating the
  triangle's sides is a separate statement move of the tool's unit.
  Expanded (redo the construction in place inside a frame and return its
  output) is designed but **not built**: `openFrame`/`closeFrame` exist in
  the session and nothing calls them yet.
- **Recognition** (find the matching triangles) is a drag of one triangle
  outline onto another with a vertex correspondence; foils are the
  confusable pairs menu coverage requires.

## First slice

| Skill module | DAG node | What the slice tests |
|---|---|---|
| `inf.radii` | `gate:inf.radii` | single inference, its own gate item |
| `inf.trans_seg` | merged into `inf.radii` today | whether a realized gate separates it |
| `tool.equilateral` | `equilateral-on-segment` | construction with inferences inside |
| `tool.copy` | `copy-segment-to-point` | calls the equilateral construction compact or expanded |
| `inf.sub_seg` | `gate:inf.sub_seg` | needed by the copy construction |

## Known gaps (from fresh reviews)

- **Statement form is fixed by the card.** A rule card concludes one kind of statement (equal
  segments, equal angles, a sum of two right angles, a right angle, parallels). Confusing the
  form (for example, stating that the two angles beside a line are equal) cannot be committed
  with that card; it shows only at a choice between cards. A builder that lets the player pick
  the form would make it a committable wrong option.
- **G8's "prompt names the statement" check** matches only segment equalities.
- **Hovering an angle statement** does not mark the angle on the figure.
- **Seeds in the view:** the guide plays seed 0 (the worked example); lesson and test each draw
  a fresh seed.
  Single-step gate items are relabelled per seed: other seeds draw new point letters from the
  whole alphabet and shuffle the order of the given statements, and grading maps the letters
  back to the authored figure. G4 fails an item whose worked-example moves pass more than a
  quarter of fresh seeds (a copied move must not pass a test).
- **Triangle recognition foils:** every figure holds a foil drawn congruent and carrying three
  marks, so neither the look of a pair nor the count of its marks gives the answer. Judge items
  may have all verdicts the same.
- **Choice gates:** a pick realized on a larger menu counts for every smaller menu that holds
  the pick (note 15 §7.15 item 13).
- **Forced premises:** sub-area-gate and eq-gt-gate give only the premises the rule needs, so
  their wrong options are in the conclusion (order, which parts), not in the choice of
  premises. cong-area-gate carries a non-included angle as a premise foil.
- **Realized claims** in the gate run come only from items that pass their own gates (G4, G5,
  G8, then G7 to a fixed point).
- **Recognition on an inference commit** (DAG thread, note 15 §7.12 item 3): when the state offers more
  than one type-correct binding of a rule's premises, the commit also grades the registry recognition
  whose pattern covers the rule (rec.alt, rec.sas, rec.sss, rec.asa, rec.ext); the number of bindings is
  logged as a distraction field. A point-slot rule declares its figure shape (for example three points
  on one drawn line), which narrows type-correct bindings without removing wrong ones of that shape.
- **Congruence shelf:** every problem that uses a congruence test shows the same four cards (ASA sides,
  SAS angles, SAS third side, SSS angles), so its pick is the choice gate's pick on one union menu.
- **Single-rule problems give exactly the rule's data** (no foil premises), so they grade no recognition;
  their wrong options are in the conclusion. The cluttered problems carry the recognition.
- **Common sides** shared by two triangles are given statements with the reason "common" (AD = AD).
- **Choice gates** (review of authored batch B): every card on the shelf has a binding, and at least one
  foil card concludes the same kind of statement as the pick and has a sound use, so the caption alone
  does not pick the card. Named-goal problems avoid spelling out the premises in the goal.
- **Rider palettes** carry only the congruence cards that can bind in their figure; a rider that poses a
  congruence choice carries the whole shelf, whose other cards are that choice gate's foils.
- **A pick is graded only against a rival** (review of authored batch C): a commit grades
  `choose[...]` only where another card on its shelf, with a binding, concludes the same kind of
  statement. Where the pick is the only card that can give that kind (a right angle, a parallel, a
  contradiction), the caption names it, so no choice is graded and no choice gate exists for it.
- **Rider palettes and choice gates** (review of authored batch C): a palette card that does not precede
  the rider is allowed only if it is on the certified menu of a realized choice gate for a choice the
  rider makes on every route. Shelf membership alone is not enough.
- **SAS side test:** the target pair carries exactly the SAS data. Any second angle in a pair with two
  sides at one vertex is ASA data for the same side, a tie, so the inclusion cue is not added there.
- **Cited constructions** (authored batch D): every proved construction is a compact tool built from one
  declaration (kit/cite.ts): its inputs (a point, a drawn segment, a drawn length on a line, an angle
  between drawn lines), its possible results, and the citation record. The player drops the tool on its
  inputs and chooses a result shown where it would land. What the construction gives is a separate
  statement card on the tool's own shelf (the constructed point is its premise), so no card choice is
  graded there. Incidence of a new point (a cut on AB, a bisector meeting the base) is set by the
  construction, never read off the picture. Which tool to use is a plan (ch.*), not a graded card pick.
- **Common side** is its own rule card (inf.common, "a side shared by two triangles is common to both"),
  needed where the figure is constructed and no common side can be given. Its premises are the two
  triangles' corners off the shared side, and the player finds the side; naming a side of only one
  triangle is the wrong option. Given figures keep the "common" given of batch C.
- **Misused tools are committable** (review of batch D): cutting off from the less is offered and scored
  as a misuse, and its statement gives nothing. The citation record keeps the result chosen (which end,
  which side), so a statement never re-reads the picture to learn it. The builder checks each tap for its
  type only, names each input's role, and can be cancelled.
- **Relettering and constructions:** points a script creates are relettered in the order they appear;
  a cited tool's inputs are put back in canonical order and its variant mapped to the same result.
- **I.27 without a through-line:** equal alternate angles give parallels when the arms are drawn lines;
  the arm need not run on past the crossing (the copied angle of I.31 ends at the crossing).
- **Worked-example copy check** still exempts only scripts with base gestures; a problem made only of
  cited tools and statements (bisect-segment) is relettered per seed instead.
- **Three angles on a straight line** (authored batch E): the straight-line unit has a second card for two
  segments from one point of the line on one side of it; it gives the three angles' sum, offering only
  angles at that point as parts. A cited parallel's two ends are named left to right, so a relettering
  of the given line does not swap them.
- **Review of batch E:** the two straight-line cards share a unit, so a pick between them is never graded
  (a design choice: they are one rule read across one or two segments). Point slots name their role in
  the builder (line end, point on the line, segment end). A copied angle must have both arms drawn to
  count. Every point a worked example makes stays on the 640x460 canvas on 200 seeds.
