# 86. When a look finds a wrong template: the source's assessed act, judged on rendered previews

> **Superseded** by [decisions.md, "2026-11-30. Notes that state game or pipeline rules are records; the rule lives in its code"](../decisions.md#2026-11-30-notes-that-state-game-or-pipeline-rules-are-records-the-rule-lives-in-its-code) (2026-11-30). The text below no longer applies; follow the pointer.

**Status:** adopted 2026-11-26 (decision "A look that finds a wrong template prompts a reading of the source's assessed act"), after [review 1](../reviews/theory/86-menu-exclusions-review-1.md), [review 2](../reviews/theory/86-menu-exclusions-review-2.md), [review 3](../reviews/theory/86-menu-exclusions-review-3.md) and [review 4](../reviews/theory/86-menu-exclusions-review-4.md) (pass). Governs: what a subject does when a rendered look finds a step's selected template wrong (CLAUDE.md rule 5, note 15 §7.18 rules 1, 6, 8, 11, 14), and how a proposal that changes what a player sees is judged.

2026-11-26. Claude's research. Procedure only. Opened from the second
common-sense review of the content workflow (thread "Re-inspect content
generation with common sense"), adjustment 4.

**Revision 1, in one line.** The first version let a subject exclude a
template from a type's menu because a look disliked the output. Review 1
showed that this is a convention changed to reach a result (rule 6, note
80 §1), an unsourced judgment that C1 and CLAUDE.md rule 12 exclude, and
an override of rule 11 (iv) on the case (iv) decided. Revision 1 routed
the look's finding through what rule 1 and rule 14 already require: the
family's assessed act, taken from its checked method.

**Revision 2, in one line.** Review 2 found that grade 4 already applies
assessed acts, as a constant in tool code cited to standards (SS1), that
the route had no test from a stated act to the templates it allows
(SS2), that recording an act is a tool change (SS3), and that the rerun
after one needs previews (SS4). This version corrects §1 and §8, adds
the test (§3.1) and works 47 + 38 through it (§6), moves acts into a
sourced input routed through workflow-correction.md (§8), and names the
rerun in the rule (§7). Revision 3 (review 3, TT1–TT2) states the
form test as language-complete against result-narrowed, so a tray over a
cell's whole language passes a written act and a board does not, and
says what follows when no template survives.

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
  11 commits through six response kinds. Reviews 1 and 2 of this note
  rendered it with the carry on the tray, on its own board, and typed
  (their images).
- **Grade 4 applies assessed acts, but as a constant cited to
  standards.** `content/grade4/procedure/tools/translate.py` holds
  `WRITTEN`, a table of step types "whose assessed act is writing a form
  (§7.18 rule 8, resolution §3 (c)–(d))", cited to 4.NBT.1, 4.NBT.2,
  4.NF and 4.OA. For each it offers only an entry template and refuses
  the board as a recognition response. `pv.split` (chart-field) and
  `pv.compose` (number-field) are in it, and they are the two retyped
  fields of 47 + 38. Rule 1 requires the act to "come from the family's
  work"; a standard is not a family's checked method, and no review has
  checked these entries against the families' sources. The record keeps
  no protected acts (rule 14), and no other step type has a recorded act.
  The grade 4 builder reports that no grade 4 source states how a carry
  is recorded.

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
- **A relation is competence only if the registered act establishes
  it.** Rule 10: "Arrangement is competence iff the registered act
  requires establishing the relation; otherwise it is a declared
  transport." Rule 2: if the typing rule puts an assessed production
  under a key that lacks it, "refine the signature and re-run *Split*".
- **These are feasibility, ahead of rule 11.** Rule 11: "Feasibility
  first: rules 1–10 …", then the ranked criteria and the amendments.
- **Conventions are published before candidates** (rule 6), and a
  convention may not be changed to reach a result (note 80 §1). C1
  excludes "builder's judgment that two builders could make differently"
  (problem 38 T3). CLAUDE.md rule 12 admits as chosen inputs "sampled
  items, taught methods, reasons, sourced conventions, proofs", applied
  by the one function that implements the rule.

## 3. Result for Q1: the look prompts a search of the source; the source decides

When a rendered look finds a step's template wrong, the subject does one
thing: it reads the family's checked method (the stored, step-checked
worked solution and the source it came from) for the assessed act of that
step. The same reading applies to an act already applied without that
source, such as a `WRITTEN` entry cited only to a standard (§1).

- **If the source states the act,** the statement is a sourced input,
  written before candidates with its citation (§8), and the test of §3.1
  turns it into feasibility under rules 1, 2, 8 and 10 for every family
  that holds the type (rule 7(d)). Rule 11's clauses, (i) to (vi)
  included, rank what remains. Nothing is overridden: a template rule 1
  refuses was never a candidate for (iv) to compare.
- **If the source does not state it,** or states nothing that separates
  the candidate templates, the derived selection stands, whatever the
  look thought. The finding is recorded with its preview for the rule's
  own research (Q2).

The look may prompt the search. It is never the reason, and the outcome
may be a screen the look likes less (§6 row 1: a silent source keeps the board, review 1's image). Then the
remedy is Q2, not a different reading.

### 3.1 The test from a stated act to feasible templates

A stated act is read into two parts, each taken from the source's words
and nothing else, so two builders reading the same sentence reach the
same build (C1).

1. **Form.** Does the source assess producing the written string (a
   numeral, a spelling, an expression), or only the value?
   - *Written string:* a template is feasible only if its alternatives
     at the commit are the full declared language of the written string,
     entered per character where the string is longer (rule 8, §3 (c,d)
     and its "Bounded numbers" test). That covers an editor, and a tray
     over a one-character cell's whole language (rule 11 (v), note 80 §3:
     the tray's tiles and the cell's keypad are the same ten
     alternatives). A menu narrowed to the step's results or to other
     finished values supplies a recognition response and is refused: a
     board over R_T, an option list. Rule 9 still holds: one drag writes
     one character, so a multi-character written string keeps its field.
   - *Value only, or silent on form:* every template that passes rule 7
     stays feasible, and rule 8's e and rule 11 decide.
2. **Relation.** Does the source assess establishing a relation the step
   produces, such as the place a digit is written at?
   - *Yes, and the registered production's signature includes it:* the
     relation starts unestablished (rule 10), so a template whose layout
     or step supplies it is infeasible.
   - *Yes, and the signature lacks it:* the record cannot apply it. Under
     rule 2 the type's key is missing an assessed part, so the finding
     goes to the trace stage: refine the signature, re-run *Split*, and
     the record then applies the refined type by part 2's first case.
   - *No, or silent:* the relation is a declared transport (rule 10), and
     templates are not separated by it.

The two parts combine: an act that is written *at a chosen place*, with
the place in the signature, admits only an editor the player places.
Each outcome is a function of the stated act and the registered
signature alone.

If no template survives, the family has a reportable obstruction (rule
1), unless the vocabulary is extended by an explicit, reusable carrier or
gesture law published under rule 6 before candidates and re-certified
(resolution §3); a template is never invented for the case.

## 4. Result for Q2: a rule 11 criterion only from the objective

A finding that the source does not settle becomes a rule 11 proposal only
as notes 78 to 81 were meant to be: derived from the selection's objective
with sources used within their range. It is not adopted to reach a screen,
and its review sees previews (Q3). Rules (i) to (vi) stand.

## 5. Result for Q3: proposals that change a screen are judged on previews

A theory note, decision, or recorded or removed act (with the rerun it causes) that changes what a player sees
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

The carry step `pv.tens` is registered as 15 ↦ 1: its signature has a
value and no place. Through §3.1, for each act a source might state:

| What the source states for recording the carry | Form | Relation | Feasible templates | Where it lands |
| --- | --- | --- | --- | --- |
| Nothing (the grade 4 builder's reading of its sources) | silent | silent | all that pass rule 7 | The derived selection stands: (iv) puts the carry on its own board. Note 81 §4 item 3's optional ask stays the route |
| The carry is written as a digit | written | silent | the tray and an entry; the board (over R_T = {1, 2}) refused | The record. Rule 11's most drag types puts `pv.tens` on the tray, and `pv.ones` too if stated alike; 𝒯 does not grow. Review 2's image of a typed carry is not a build this test produces |
| The carry is written at its place, above the next column | written | place, not in the signature | — | The trace stage (rule 2): refine `pv.tens` to produce the place, re-run *Split*; the record then admits only an editor the player places |
| The carry is put at its place, form not assessed | value | place, not in the signature | — | The trace stage, as above; after it, the tray (the player chooses the cell) passes and the board (the step chooses it) is refused |

The other rows of the look go through the same test:

| Step | Look's finding | Where it goes |
| --- | --- | --- |
| `pv.split` on the given numbers | 47 and 38 retyped into a seven-box field though the rack shows them | Its `WRITTEN` entry cites 4.NBT.1, not the family's work. Q1: does the column-addition family's checked method assess writing the given numbers into the chart as written forms? If not, the entry has no source under rule 1 and form is silent. Also trace review 25: is the chart step taken at all when the numbers are given lined up? |
| `pv.compose` | 85 retyped though the answer row shows it | The same: its entry cites 4.NBT.2. Q1 on the family's method, and trace review 25 |
| `copy` (no-carry answer digit) | brought down by a drag, a third way of writing a digit | Note 79's accepted two-gesture case; rule 7(d) leaves it no other drag |

This note does not say what grade 4's sources state. That is the grade 4
owner's reading. A written carry lands on the tray, but 47 and 85 stay
in fields under rule 9 whatever their sources state, unless trace review
25 removes those steps. Each rerun shows its before and after previews (§7 item 3).

## 7. The rule

1. **(Q1)** A look that finds a template wrong prompts a reading of the
   family's checked method for the step's assessed act, and so does an
   act already applied without such a source. A stated act is written as
   a sourced input (§8) before candidates and applied by §3.1: its form
   through rule 8 and §3 (c,d), its relation through rule 10, and a
   relation the registered signature lacks goes to the trace stage under
   rule 2. An unstated act changes nothing.
2. **(Q2)** A finding the source does not settle may become a rule 11
   proposal only by derivation from the objective, with sources in range.
3. **(Q3)** A proposal that changes what a player sees attaches before and
   after previews, and its review looks at them. This includes the rerun
   of the selection after an act is recorded or removed: the rerun's
   before and after previews of every affected step type are attached to
   the translation review, which looks at them before the items ship.
   Until a subject declares `preview`, the previews come from the
   compiler's fixtures with the instrument stated.

## 8. What this changes, and what it cannot enforce

- **Acts become a sourced input, which is a tool change.** Today an act
  is applied only because it is a constant (`WRITTEN`) in
  `content/grade4/procedure/tools/translate.py`, an input of the types,
  certify and record stages. Recording, changing or removing an act
  should not mean editing a constructor. The change, by CLAUDE.md rule
  12's own shape: each subject keeps its assessed acts in a chosen input
  file, one entry per step type, giving form and relation (§3.1), the
  family whose checked method states it, and the citation; the tool
  reads that file, applies §3.1, and refuses an entry without a citation
  to a family's work. The file is declared as an input of those stages
  in `pipeline.json`. This is grade4-tools' tool, so it goes through
  `docs/workflow-correction.md`'s eight steps with its owner and a
  `decisions.md` entry licensing the `translate.py` change; this note
  does not make it. Protected acts (rule 14) belong in the same record.
- **Migration.** The existing `WRITTEN` entries move into the file with
  their current citations marked as standards, not checked methods, and
  are re-read against the families' sources (§6). An entry the family's
  method does not support is removed, and the rerun shows its previews.
- **Residual (W9).** The `WRITTEN` entries were typed from standards and
  not from the families' checked methods, and no review has checked them
  against the sources. A misread source records a wrong act; only the
  translation review, checking the input file against the sources,
  catches it. A subject can also fail to look at all; the item review's
  look step catches that at the end, not earlier.
- **CLAUDE.md rule 5** is unchanged. On adoption, rule 5 and note 15 §7.18
  rule 11 gain a pointer here.
