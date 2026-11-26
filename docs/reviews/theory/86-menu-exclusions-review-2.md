# Theory review: note 86, when a look finds a wrong template (review 2)

**Verdict: fail, three must-fix findings and one to correct.** The
revision resolves review 1's objection in form. A look is no longer a
reason. The source's assessed act is a sourced input (C1, CLAUDE.md
rule 12). Rule 1 feasibility precedes rule 11, so nothing overrides
(iv), and a silent source leaves the derived selection standing.

But the route rests on a measurement that is wrong, and that error hides
what the route does:

- grade 4 already records assessed acts and applies them through
  §3 (c,d). That table is what types `pv.split` and `pv.compose`, the
  retyping the look disliked (SS1);
- under §3 (c,d), as grade 4 already reads it, a source that states the
  carry as *writing* a digit makes every drag of a finished value a
  recognition response. So the carry is typed, not tiled, and the note
  gives no test that separates the tray from the board (SS2);
- the record is derived, and the acts live in tool code. "No tool change
  is required" is wrong: recording any new act changes a tool (SS3).

Reviewer: the thread that wrote review 1, not note 86 (CLAUDE.md rule 3,
workflow-correction.md W8). Reviewed at `165bc39`
([note 86](../../theory/86-menu-exclusions-judged-rendered-resolution.md)).
No tool records reviews of theory notes, so this file is the record.

## What was checked against what

- The revision against review 1's RR1–RR6 and its "What would pass".
- §§2–3 against note 15 §7.18 rules 1, 2, 8, 10, 11 and 14; the
  resolution of problem 38 §3 (c,d) and "What the builder records";
  problem 38 T3's C1.
- §1 and §8 against `content/grade4/procedure/tools/translate.py`, the
  grade 4 `pipeline.json` (the record stage) and CLAUDE.md rules 12–14.
- §6 by rendering the case §3 makes possible and §6 does not consider
  (below).

## Review 1's findings

| Finding | Status | Where |
|---|---|---|
| RR1 a convention changed to reach a result | Resolved | §3: the look prompts a reading, and the reason is the source's act, which does not depend on the selection's output |
| RR2 C1 and rule 12 | Resolved in form | A stated act is a sourced convention. SS2 is about whether two builders map it to the same templates |
| RR3 override of (iv) | Resolved | Rule 1 precedes rule 11. With a silent source, (iv) stands, and note 81 §4 item 3 stays the route |
| RR4 least e | Resolved | No exclusion remains. Rule 1 infeasibility lowers e only as it always could |
| RR5 preview | Resolved | §5 states that grade 4 has no preview, how previews are drawn until it does, and who supplies it |
| RR6 residuals and licensing | Not resolved | §8 now says no tool change is needed (SS3) |

## What I saw

The note proposes no screen. Its §6 reruns the selection after grade 4
reads its sources. Review 1's images show the board and tray outcomes.
This review renders the third outcome, which §3 allows and §6 leaves
out: the source states the carry as writing a digit, and §3 (c,d) is
applied as grade 4 already applies it to written forms (SS2). I took the
same scratch build of the compiler's 47 + 38 fixture as review 1, with
`pv.ones` and `pv.tens` on `number-field` and everything else unchanged.

![After six commits with the column digits typed: the chart shows 47 over 38, 15, the 5 in the answer cell and the 1 in the carry cell; the tray is gone; below are the carry chip, the seven-box field, the 0–19 board, one number field with Enter, and the carry/no carry chips](img/86-review-2-written-carry.png)

- The tray is gone. The 5 and the 1 are each typed into the one number
  field below the chart, the same field that later takes 85. Each then
  appears in its cell. The child does not put either digit anywhere: the
  field has no place, and the step decides the cell.
- The chart still takes 47 and 38 through the seven-box field, and the
  column facts still go on the 0–19 board.
- Eleven commits, five response kinds. One fewer than before, because
  the tray left, not because the column became one gesture.

## Would I be proud of it?

No. Typing a digit into a box under the chart and watching it jump into
a cell is further from writing "5" and "carry 1" than the tray was. And
47, 38 and 85 are still retyped. This is the outcome the note's route
gives if grade 4's source says the carry is "written". The note expects
the tray, and SS2 is why that does not follow.

## Findings

**SS1 (§1's measurement is wrong: grade 4 records assessed acts). Must
fix.** §1 says `translate.py` and `TRANSLATE.md` "record neither
protected acts nor the assessed act of any step". `translate.py` holds
`WRITTEN`, a table of step types "whose assessed act is writing a form
(§7.18 rule 8, resolution §3 (c)–(d))". Each type is cited to a
standard: 4.NBT.1 for the chart, 4.NBT.2 for numerals. For each such
type it refuses the board with the reason "a board of finished values
gives a recognition response". `pv.split` (chart-field) and `pv.compose`
(number-field) are in it. So the look's two typed fields in 47 + 38 are
not only a trace question for review 25, as §6 says. They are the
output of exactly the route §3 proposes, run already, on a source
reading that applies to every chart family. §6 has to send those rows
through its own Q1 as well. Does the column-addition source assess
writing the given numbers into the chart and reading off 85 as written
forms, or only the column work? §1 and §8 rest on the absence of
recorded acts, so both need rewriting.

**SS2 (the route has no test that separates tray from board, and its
obvious reading types the carry). Must fix.** §3 says "a template that
cannot express the act is infeasible" but does not say how a stated act
decides which templates can express it. §6 suggests the tray follows
from a source stating the carry "as writing the digit at its place". The
only text the note cites says otherwise. Resolution §3 (c,d): "If the
assessed act is producing a spelling from a prompt, dragging the prompt
onto the completed spelling supplies a recognition response. An editor
that requires the actual string can implement the written-production
contract." Rule 8: "Entry is faithful when the assessed act is producing
the written string." A tile is a finished digit picked from a menu, as a
board detent is. Grade 4 applies the clause this way (SS1). So "the
carry is written" makes the tray and the board infeasible together, and
both column digits are typed. 𝒯 grows, the case §3 mentions in one line.
The image above shows the result.

What could separate the two is the *place*, not the writing. With the
tray, the child chooses the cell. With the board, the step chooses it.
Under rule 10, arranging is competence only if "the registered act
requires establishing the relation". The registered `pv.tens` is
15 ↦ 1, which has no place. So if the source assesses where the carry
is written, rule 2 applies. The type's signature lacks an assessed part
("refine the signature and re-run *Split*"), and the finding goes to the
trace stage, not to the record. The note must:

- state the test from a stated act to feasible templates, from §3 (c,d)
  and rules 8 and 10;
- work 47 + 38 through it for each act a source might state: a written
  digit, a digit at a chosen place, or nothing;
- say which of those lands at the trace stage.

Without the test, two subjects reading the same sentence can map it to
different builds, which is the C1 problem RR2 raised.

**SS3 (where the act is written, and the tool change it takes). Must
fix.** §3 and §7 say the act is "recorded in the family's record
(rule 14)". The record is derived: `pipeline.py run grade4 record`
writes it (CLAUDE.md rule 13), and rule 13 forbids writing it by hand.
Today an act is applied only because it is a constant in `translate.py`
(SS1). So recording a new act means one of two things:

- editing that constant, which changes the record stage's constructor
  and, under rule 12, needs a `decisions.md` entry naming the rule it
  implements;
- moving acts into a chosen input with its source citation, which the
  tool reads. That needs a declared input in `pipeline.json` and goes
  through workflow-correction.md's eight steps with grade4-tools' owner.

§8's "No tool change is required" is wrong either way. The note should
pick the second route, which is rule 12's own shape (a sourced convention
written as an input, applied by the one function). It should also state
the residual: the existing `WRITTEN` entries were typed from standards
and not from the family's checked method, and no review has checked them
against the sources (W9).

**SS4 (Q3's previews for a recorded act). Correct.** §7 item 3 covers "a
recorded act" that changes what a player sees. A rerun after reading the
source can type a step (SS2), so the before and after previews should be
required at that point. Q3 says so in general. The rule should name the
case, because there the look comes after the change, and that is the
moment a typed carry would otherwise ship unseen.

## What would pass

1. §1 and §8 corrected for `WRITTEN`. §6's `pv.split` and `pv.compose`
   rows sent through Q1 as well as review 25 (SS1).
2. The test from a stated act to feasible templates, with 47 + 38 worked
   for each act a source might state, and the trace-stage case named
   (SS2).
3. Acts as a sourced chosen input read by the record tool, with the tool
   change routed through workflow-correction.md (SS3).
4. Item 3 of the rule names a recorded act's rerun (SS4).
