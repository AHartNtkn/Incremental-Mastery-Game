# 86. Interface conventions: declared menu exclusions judged on rendered previews

**Status:** research (Claude, 2026-11-26); awaiting independent review. Governs: whether a subject may declare which templates a step type may take (CLAUDE.md rule 5, note 15 §7.18 rules 6, 8, 11), and how a selection rule that changes what a player sees is judged. Update this line and the index row when it becomes a rule (CLAUDE.md, "How to settle an open question" step 4).

2026-11-26. Claude's research. Procedure only. Opened from the second
common-sense review of the content workflow (thread "Re-inspect content
generation with common sense"), adjustment 4.

**The questions.**

- **Q1.** CLAUDE.md rule 5 says which steps are typed "is decided there
  by evidence, never declared". Does that forbid a subject from declaring
  that a step type may not take a given template, when someone looking
  at the rendered item judges that template wrong for the act?
- **Q2.** When a gap in the selection is found by looking, should it
  become a new subject-independent criterion of note 15 §7.18 rule 11,
  as notes 78, 80 and 81 did, or something narrower?
- **Q3.** How is a proposed selection rule, or an exclusion, judged
  before it is adopted?

## 1. Measured on main, 2026-11-26

- **Rule 11 grew six amendments in one day.** Notes 78, 80 and 81 added
  (i) to (vi) under rule 11 (note 15 §7.18), after 6, 3 and 2 review
  rounds, and note 79 added a rule 10 application after 10. Each was
  argued from the selection's existing objective plus a source, and each
  was opened because a person, reading a description of the outcome,
  judged the screen wrong (note 78 review 4: "one no careful designer
  would ship"; note 80 review 1: the tray should be strictly faster).
- **The order of opening was screen first, rule second.** Note 80 left
  `pv.ones` tied between a board and the tray; note 81 then added the last
  criterion (vi), and its review 1 fixed how (vi) counts, which settled the
  tie on the tray. Each step was sourced. But the target screen was fixed
  before the rule that produces it.
- **Sources were used outside their populations** to make the rules
  computable: an adult keystroke-level model for 9- to 10-year-olds (note
  78), a study of adults learning text editors (note 81), and an assumed
  trial count in Inkpen (2001) (note 79). Each note says so.
- **No reviewer saw a screen.** No compiled grade 4 item existed during
  any of the 21 rounds on notes 78 to 81. Rendering the compiler's own
  47 + 38 fixture (`interfaces/src/engine/chart.test.ts`) through
  `interfaces/src/render/ItemView.tsx`, with the selection the notes
  adopted, takes minutes. It shows 11 commits through six response kinds:
  a typed 7-box chart field (twice), board drops, carry chips, a tray
  tile, a drag down, and a typed number field. The carry digit is written
  by a board drop and the ones digit by a tray tile, in adjacent cells of
  the same chart.

## 2. What the governing texts already say

- **The menu is declared.** Rule 6: "Declare the carriers, base readers,
  one-drag templates …, field templates …". The resolution of problem 38
  §5: "Generate a declared menu of carrier, layout and interface
  templates and their realization bounds."
- **What may not be declared is the typed set.** Rule 6: the conventions
  "contain no list of types to be typed". Rule 8: "𝒯 is an output", the
  set of types the selected build assigns fields. CLAUDE.md rule 5 says
  the same of "which steps are typed".
- **The ranking itself is declared convention.** Resolution of problem 38
  §5, after the ordered criteria: "These priorities are declared design
  conventions. The evidence calculation and the optimum can be reproduced
  without learner data." Rule 11's order is not derived from a learning
  objective; it is a declared preference whose optimum is then computed.
- **Chosen inputs are written, values the procedure determines are
  computed** (CLAUDE.md rule 12, note 56). Sourced conventions are named
  among the chosen inputs.

So rule 5's prohibition is on declaring 𝒯 (which types are typed), not on
declaring the menu. A menu that differs by type is still a menu.

## 3. Result for Q1: a per-type exclusion is a declared menu input, within two refusals

A subject may declare **exclusions**: rows (step type, template, reason,
preview) saying that the type's menu omits that template. They are chosen
inputs, like a trace's reasons, in `content/<subject>/procedure/` beside
the translation's other declared conventions. The record stage reads them
before rule 11's selection and stays the one function that computes the
build (note 56).

Two refusals keep rule 5 and rule 8 intact. Both are computable on what the
record already computes:

1. **𝒯 may not grow.** The record runs the selection with and without the
   exclusions, and refuses the exclusion set if the typed set with them is
   not a subset of the typed set without them. An exclusion can move a
   type from one drag to another, or from a field to a drag. It can never
   make a type typed. (A per-type check is not enough: through joint
   feasibility, such as canvas fit or a shared template under rule 7(d),
   removing a drag for one type can change another type's assignment. So
   the refusal compares the two selections, not the menus.)
2. **Feasibility is unchanged.** The excluded build must pass every rule
   1 to 10 and 12 test and keep e > 0 at every required site and within
   the declared bounds (rule 8). An exclusion never admits a template that
   the rules refuse.

Within those refusals an exclusion may lower the build's least e. That is
the trade it exists to make: rule 11's evidence term is a declared
priority (§2), and the exclusion is a declared, reviewed correction of
that priority for one type in one subject. The record reports the least e
with and without the exclusions, so the cost is visible.

**What makes an exclusion admissible is a look, not an argument.** Each
row carries the path of a rendered preview of an affected family before
the exclusion, and the row is adopted only through the subject's
item-review (decision "Reviews of what a player handles look at it
rendered"), whose reviewer looks at the preview after the exclusion as
well. The reason is a sentence about the act ("the carry is a digit
written in a cell, as the ones digit beside it is"), not a derivation.

## 4. Result for Q2: subject-local first, a rule only when it generalizes

A criterion found by looking belongs in rule 11 only when both hold:

- it is derived from the selection's objective with sources used within
  their range (the standard notes 78 to 81 tried to meet); and
- it is shown, on rendered previews of more than one subject or of
  families with unrelated methods, to change builds the way the look
  wanted, and nowhere to change them in a way the look rejects.

Until both hold, the finding is an exclusion in the subject that showed it.
This keeps rule 11, which binds every future subject, from collecting a
criterion per screen that one subject got wrong. It also removes the
pressure to stretch a source until it yields a number: an exclusion needs
none.

Rules (i) to (vi) stay adopted; this note does not reopen them. Had
exclusions existed, the `pv.ones` case of notes 80 and 81 would have been
one row with one screenshot.

## 5. Result for Q3: proposals that change a screen are judged on a preview

A theory note or decision that changes what a player sees, whether a rule
11 criterion, a rule 10 layout, or an exclusion, attaches a rendered
preview of at least one affected family before and after, made by
`pipeline.py preview <subject> <family>` (being built by the pipeline
tool's builder: one family's items rendered in a scratch copy, nothing
written to the ledger or derived files). Its independent review looks at
the previews as well as the argument. A review without the previews
answers only whether the argument is sound, and says so.

## 6. Applied to 47 + 38 (grade 4, `add_multi` and the column families)

Under the current menu, an exclusion can move one of the six response
kinds:

| Step type | Now | Exclusion | After | Refusals |
| --- | --- | --- | --- | --- |
| `pv.tens` (carry digit) | board over R_T (rule (iv)) | number-board | tray tile, same as `pv.ones` | tile-to-cell is feasible for `pv.tens` (note 80 §3); 𝒯 unchanged |

It cannot move the others:

- `copy` (the no-carry answer digit) takes slot-fill in every occurrence
  (rule 7(d)), and outside the chart it carries numbers the 0–9 tray
  cannot hold. Excluding slot-fill would leave no drag, and refusal 1
  would refuse it. This is note 79's accepted two-gesture case.
- `pv.split` on given numbers (retyping 47 and 38) and `pv.compose`
  (retyping 85) are fields because they are trace steps. Whether a
  learner takes them in a column method with the numbers given lined up
  is the trace review's question (grade 4 review 25), not a menu
  question.

If review 25 drops both steps and the exclusion is adopted, 47 + 38 takes
8 commits through four response kinds (board, chip, tile, drag down).
This is a prediction to check on the preview, not a result.

## 7. The rule

1. **(Q1)** A subject may declare per-type template exclusions as chosen
   inputs with a reason and a rendered preview. The record applies them
   before rule 11 and refuses them if the typed set grows or any
   feasibility test fails. It reports the least e with and without them.
   𝒯 stays an output; CLAUDE.md rule 5 is unchanged in substance and gains
   a pointer here.
2. **(Q2)** A gap found by looking is an exclusion in that subject until it
   is derived within its sources' range and shown on previews across
   subjects or unrelated methods. Only then is it proposed as a rule 11
   criterion.
3. **(Q3)** Notes, decisions and exclusions that change what a player sees
   attach before and after previews from `pipeline.py preview`, and their
   review looks at them.

## 8. What this cannot enforce (W9), and who would build it

- **Taste.** An exclusion can encode one reviewer's preference. Refusal 1
  stops it from making textbook exercises, and the independent item review
  is the only check on the rest.
- **The preview's fidelity.** A preview built from a stale record shows a
  stale screen. The preview command must render from the current inputs
  and say which ones it used.
- **Owners, once this passes review** (`procedure/owners.json`, through
  `docs/workflow-correction.md`):
  - grade4-tools: `translate.py --record` reads the exclusions, runs the
    selection with and without them, applies both refusals, and records
    both least-e values; the record stage declares the exclusions file as
    an input in `pipeline.json`.
  - procedure-p: if the refusals live in `construct.joint_best`, the change
    is there, licensed by the decision this note becomes.
  - pipeline: `preview` (already in progress); review forms for notes and
    item reviews that change a screen name the previews.
  - book1-translate: the same input, when its record stage is built.
  - CLAUDE.md rule 5 and note 15 §7.18 rules 6 and 11: a pointer to this
    note, through `decide.py add --supersedes` where text changes.
