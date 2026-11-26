# 86. When a look finds a wrong template: the source's assessed act, judged on rendered previews

**Status:** research (Claude, 2026-11-26); revised after [review 1](../reviews/theory/86-menu-exclusions-review-1.md) (RR1–RR6), awaiting review 2. Governs: what a subject does when a rendered look finds a step's selected template wrong (CLAUDE.md rule 5, note 15 §7.18 rules 1, 6, 8, 11, 14), and how a proposal that changes what a player sees is judged. Update this line and the index row when it becomes a rule (CLAUDE.md, "How to settle an open question" step 4).

2026-11-26. Claude's research. Procedure only. Opened from the second
common-sense review of the content workflow (thread "Re-inspect content
generation with common sense"), adjustment 4.

**Revision 1, in one line.** The first version let a subject exclude a
template from a type's menu because a look disliked the output. Review 1
showed that this is a convention changed to reach a result (rule 6, note
80 §1), an unsourced judgment that C1 and CLAUDE.md rule 12 exclude, and
an override of rule 11 (iv) on the case (iv) decided. This version adds
no new input or mechanism. It routes the look's finding through what
rule 1 and rule 14 already require: the family's assessed act, taken
from its checked method.

**The questions.**

- **Q1.** CLAUDE.md rule 5 says which steps are typed "is decided there
  by evidence, never declared". When someone looking at a rendered item
  finds a step's template wrong for the act, what may the subject do?
- **Q2.** Should such a finding become a new subject-independent
  criterion of rule 11, as notes 78, 80 and 81 did?
- **Q3.** How is a proposal that changes what a player sees judged?

## 1. Measured on main, 2026-11-26

- **Rule 11 grew six amendments in one day.** Notes 78, 80 and 81 added
  (i) to (vi) under rule 11 (note 15 §7.18), after 6, 3 and 2 review
  rounds, and note 79 added a rule 10 application after 10. Each was
  opened because a person, reading a description of the outcome, judged
  the screen wrong (note 78 review 4: "one no careful designer would
  ship").
- **Sources were used outside their populations** to make those rules
  computable: an adult keystroke-level model for 9- to 10-year-olds (note
  78), a study of adults learning text editors (note 81), an assumed
  trial count in Inkpen (2001) (note 79). Each note says so.
- **No reviewer saw a screen.** No compiled grade 4 item existed during
  the 21 rounds on notes 78 to 81. Rendering the compiler's 47 + 38
  fixture (`interfaces/src/engine/chart.test.ts`) through
  `interfaces/src/render/ItemView.tsx` with the adopted selection shows
  11 commits through six response kinds. Review 1 of this note rendered
  it before and after moving the carry to the tray (its images): the
  carry is the one digit of the column written from its own two-detent
  board.
- **Grade 4 records no assessed acts.** Rule 14 and the resolution of
  problem 38 ("What the builder records") require each family's record
  to retain its "checked methods, protected acts and interchangeable
  representations". `content/grade4/procedure/tools/translate.py` and
  `content/grade4/TRANSLATE.md` record neither protected acts nor the
  assessed act of any step.

## 2. What the governing texts already say

- **The assessed act comes from the source.** Rule 1: "an assessed act of
  writing or choosing must come from the family's work"; the resolution
  of problem 38, introduction: "from the family's work and checked
  method".
- **The assessed act decides which gestures can express a step.** The
  resolution of problem 38 §3 (c,d): "If the assessed act is selecting an
  option after interpreting a feature, a drag of the relevant operand
  onto that option can match it. If the assessed act is producing a
  spelling from a prompt, dragging the prompt onto the completed spelling
  supplies a recognition response. An editor that requires the actual
  string can implement the written-production contract." Rule 8: "Entry
  is faithful when the assessed act is producing the written string."
- **These are feasibility, ahead of rule 11.** Rule 11: "Feasibility
  first: rules 1–10 …", then the ranked criteria and the amendments.
- **Conventions are published before candidates** (rule 6), and a
  convention may not be changed to reach a result (note 80 §1). C1
  excludes "builder's judgment that two builders could make differently"
  (problem 38 T3). CLAUDE.md rule 12 admits as chosen inputs "sampled
  items, taught methods, reasons, sourced conventions, proofs".

## 3. Result for Q1: the look prompts a search of the source; the source decides

When a rendered look finds a step's template wrong, the subject does one
thing: it reads the family's checked method (the stored, step-checked
worked solution and the source it came from) for the assessed act of that
step, and records what it finds in the family's record as rule 14 already
requires.

- **If the source states the act** (for example, that a digit is written
  at a place, or that an option is chosen after reading a feature), that
  statement is a sourced input, written before candidates, read by rule 7
  and §3 (c,d) for every family that holds the type (rule 7(d)). A
  template that cannot express the act is infeasible under rule 1, which
  precedes rule 11, so rule 11's clauses, (i) to (vi) included, rank what
  remains. Nothing is overridden: a template rule 1 refuses was never a
  candidate for (iv) to compare.
- **If the source does not state it,** or states nothing that separates
  the candidate templates, the derived selection stands, whatever the
  look thought. The finding is recorded with its preview for the rule's
  own research (Q2).

The look may prompt the search. It is never the reason. Two builders
reading the same source reach the same act, so C1 holds, and the input is
a sourced convention under rule 12. No refusal is added. 𝒯 can change only
as rule 8 already allows, when the source's act is producing a written
string.

## 4. Result for Q2: a rule 11 criterion only from the objective

A finding that the source does not settle becomes a rule 11 proposal only
as notes 78 to 81 were meant to be: derived from the selection's objective
with sources used within their range. It is not adopted to reach a screen,
and its review sees previews (Q3). Rules (i) to (vi) stand.

## 5. Result for Q3: proposals that change a screen are judged on previews

A theory note, decision or recorded act that changes what a player sees
attaches a rendered preview of at least one affected family before and
after the change, and its review looks at them as well as at the
argument. This extends the decisions "Reviews of what a player handles
look at it rendered" and the one that adds `pipeline.py preview`, which
already anticipates theory reviews attaching its images.

The tool does not yet render grade 4 (review 1 RR5). Grade 4 declares no
`preview` in `pipeline.json`, and the stored `translation_types.json`
predates notes 78 to 81. Until grade 4's record runs on the adopted rules
and grade 4 declares its preview commands, a preview is drawn as review
1's and §1's were: the compiler's fixtures, compiled in a scratch copy and
drawn with `ItemView.tsx`, with the instrument stated. Grade 4's preview
declaration belongs to grade4-tools, with the item compiler's builder for
the render.

## 6. Applied to 47 + 38

| Step | Look's finding | Where it goes |
| --- | --- | --- |
| `pv.tens` (carry digit) | written from its own two-detent board, beside the ones digit written from the tray | Grade 4 reads its column-addition sources for the act of recording a carry. If they state it as writing the digit at its place, as for the ones digit, that is the recorded act, and the selection is rerun. If they don't, (iv) stands, and note 81 §4 item 3's optional ask remains the route |
| `pv.split` on the given numbers | 47 and 38 retyped into a seven-box field though the rack shows them | Trace review 25: is writing given numbers into the chart a step the learner takes when they are given lined up? |
| `pv.compose` | 85 retyped though the answer row shows it | Trace review 25 |
| `copy` (no-carry answer digit) | brought down by a drag, a third way of writing a digit | Note 79's accepted two-gesture case; rule 7(d) leaves it no other drag |

This note does not say what grade 4's sources state. That is the grade 4
owner's reading.

## 7. The rule

1. **(Q1)** A look that finds a template wrong prompts a reading of the
   family's checked method for the step's assessed act. A stated act is
   recorded in the family's record (rule 14) before candidates and
   applied as rule 1 feasibility. An unstated act changes nothing.
2. **(Q2)** A finding the source does not settle may become a rule 11
   proposal only by derivation from the objective, with sources in range.
3. **(Q3)** A proposal that changes what a player sees attaches before and
   after previews, and its review looks at them. Until a subject declares
   `preview`, the previews come from the compiler's fixtures with the
   instrument stated.

## 8. What this changes, and what it cannot enforce

- **No tool change is required by this note.** Grade 4 recording each
  family's protected acts is already required by rule 14. Its absence is
  a gap for grade4-tools against an existing rule, not a new rule. It goes
  through `docs/workflow-correction.md` if the record's format changes.
- **Residual (W9).** A misread source records a wrong act. Only the
  translation review, which checks the record against the sources, catches
  it. A subject can also fail to look at all; the item review's look step
  catches that at the end, not earlier.
- **CLAUDE.md rule 5** is unchanged. On adoption, rule 5 and note 15 §7.18
  rule 11 gain a pointer here.
