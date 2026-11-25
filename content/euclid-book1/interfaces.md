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
- **Inferences** are statement and reason: drag a rule card from the shelf
  to the ledger, fill its premise slots by tapping figure parts and earlier
  ledger lines, name the conclusion's two segments by dragging point to
  point, then commit. One commit per inference (a declared ordered bundle).
  The interface never writes a conclusion; a wrong conclusion, premise or
  rule can be committed and is graded (lesson: refused with the reason;
  test: kept, marked unsound, and everything derived from it is unsound).
- **The shelf is a menu:** rules from the item's declared palette whose
  conclusion sort matches the goal (note 15 §7.12 item 3).
- **Tools** (a proved construction used again) are holes: compact = cite
  the tool on its input and choose the side; expanded = do the construction
  in place inside a frame and return its output.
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
