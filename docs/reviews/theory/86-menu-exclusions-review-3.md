# Theory review: note 86, when a look finds a wrong template (review 3)

**Verdict: fail, one must-fix finding and one to correct.** SS1 to SS4
are resolved. The structure now follows the governing texts:

- the look prompts a reading of the source;
- the stated act is a sourced input, applied as rule 1, 8 and 10
  feasibility ahead of rule 11;
- an assessed relation the signature lacks goes to the trace stage
  under rule 2;
- acts become a chosen input through workflow-correction.md;
- reruns show previews.

The must-fix finding (TT1) is an error that review 2 introduced and the
revision adopted. §3.1 counts a tile from a tray that offers the cell's
whole declared language as a recognition response. The adopted texts
say such a tray is the cell's editor alphabet. That reverses row 2 of
§6.

Reviewer: the thread that wrote reviews 1 and 2, not note 86 (CLAUDE.md
rule 3, workflow-correction.md W8). Reviewed at `0098585`
([note 86](../../theory/86-menu-exclusions-judged-rendered-resolution.md)).
No tool records reviews of theory notes, so this file is the record.

## What was checked against what

- The revision against review 2's SS1–SS4 and its "What would pass".
- §3.1 against note 15 §7.18 rules 2, 7, 8, 9 and 10; the resolution of
  problem 38 §3 (the vocabulary paragraph, (c,d), the "Bounded numbers"
  bullet); note 80 §3 (the tray's declaration, adopted as rule 11 (v));
  grade 4's declared `chart-field` (`translation.json` conventions:
  "one digit 0-9 in each place of the chart", "keypad per cell").
- §6's two tables, row by row, through §3.1 as written and as TT1
  corrects it.
- §8 against CLAUDE.md rules 12–14 and workflow-correction.md.

## Review 2's findings

| Finding | Status | Where |
|---|---|---|
| SS1 grade 4 records acts | Resolved | §1 describes `WRITTEN` correctly, including that its citations are standards, not families' methods. §6 sends `pv.split` and `pv.compose` through Q1 |
| SS2 no test from act to templates | Resolved in form | §3.1 gives the test (form by rules 8 and (c,d), relation by rule 10, missing signature to rule 2), and §6 works four statements. Its form clause is wrong for one-character cells (TT1) |
| SS3 where acts are written | Resolved | §8: a chosen input file with citations, read by the tool, declared in `pipeline.json`, through workflow-correction.md with grade4-tools' owner and a licensing decision. Migration and residual stated |
| SS4 previews on rerun | Resolved | §7 item 3 names the rerun after an act is recorded or removed, and its previews go to the translation review |

## What I saw

The note proposes no new screen. Each §6 row ends at one of three
screens already rendered for this note, with the instrument stated
there:

- the carry on its own board (review 1, `img/86-review-1-before-carry.png`);
- the carry on the tray (review 1, `img/86-review-1-after-carry.png`);
- the carry typed into a field (review 2, `img/86-review-2-written-carry.png`).

Under TT1, row 2 moves from the typed screen to the tray screen. I
did not render again: no input to those renders changed, and the
pipeline's preview still renders nothing for grade 4.

## Would I be proud of it?

No, of every one of those screens, for review 1's reason: 47, 38 and 85
are still retyped. The tray screen is the best of the three. Under TT1,
a source that says the carry is written leads to it rather than away
from it. This No is about the screens, which §6 leaves to grade 4's
reading and to trace review 25. It is not about the note's procedure.

## Findings

**TT1 (a tray over the cell's whole language is the cell's editor, not a
recognition menu). Must fix.** In review 2 (SS2) I wrote that "a tile is
a finished digit picked from a menu, as a board detent is", so a source
saying the carry is *written* refuses both. §3.1 part 1 adopted it: "a
board detent, an option, and a tile from a tray alike". That was wrong,
and the governing texts show it.

- **What (c,d) refuses is a menu of completed answers.** "Dragging the
  prompt onto the completed spelling supplies a recognition response." A
  menu is narrowed by the step's results when it offers finished values
  chosen from the step's results rather than the language. The
  "Bounded numbers" bullet sets the test for narrowing: "A narrower menu
  is eligible only if its omissions are permitted by the source
  response/act and do not compute a unit or reveal its answer."
- **A board is such a menu.** It shows R_T, the type's results (rule 11
  (iii)). For `pv.tens` that is {1, 2}. Its omissions come from the
  results, so a written-form act refuses it. Grade 4's `WRITTEN` refuses
  exactly the board, with that reason.
- **The tray is not.** Rule 11 (v) and note 80 §3 give it "the cell's
  declared language, 0 to 9", for the stated reason that "a tray is a
  cell's response language … like a field's keys, which are not trimmed
  per step". Grade 4 declares the chart cell's field as "one digit 0-9 in
  each place of the chart" with a "keypad per cell". For a one-character
  cell, the tray's tiles and the keypad's keys are the same ten
  alternatives over the same language. The child must produce the actual
  character, and nothing is narrowed by the answer. So the tray meets
  the written-production contract wherever the string is one character
  of the cell's language and the player puts it in the cell.
- **The distinction is language-complete against result-narrowed, not
  drag against type.** §3.1 part 1 should read: under a written-form
  act, a template is feasible if its alternatives at the commit are the
  full declared language of the written string, entered per character
  where the string is longer. That covers an editor, and a tray over a
  one-character cell's language. A menu narrowed to the step's results
  or other finished values is refused (the board, an option list). Rule
  9 still applies. A one-drag template writes one character, so a
  multi-character written string (`pv.split`'s 47, `pv.compose`'s 85)
  keeps its field. That shows the correction does not let the tray
  absorb those rows.

**The effect on §6.** Row 2 ("the carry is written as a digit") changes
outcome. The board is refused, and the tray and an entry stay feasible.
Rule 11's "most distinct original target types assigned a drag" then
puts `pv.tens` on the tray, and `pv.ones` too if it is stated alike. 𝒯
does not grow. Row 3 is unchanged in where it lands (the trace stage).
After refinement, the tray is the placed editor its last column
describes. Row 1 is unchanged: with a silent source, (iv) stands. The
"type joins 𝒯" sentence and the closing remark that the outcome "may be
the typed carry" need the same correction. Review 2's image of the typed
carry shows a build this test does not produce.

**TT2 (when no template survives). Correct.** §3.1 can leave a type
with no feasible template. One case is a written relation whose placed
editor is not in the published vocabulary. The note should say what
the governing texts already give. Rule 1: "A family for which the
construction fails has a reportable obstruction." Resolution §3:
"Extend a vocabulary by an explicit, reusable carrier or gesture law and
re-certify it", which is a rule 6 convention published before
candidates, not a template invented for the case. One sentence after
§3.1's last paragraph is enough.

## What holds

- §3's two branches and §3.1's relation part follow rules 2 and 10
  exactly. The trace-stage routing (rows 3 and 4) is right. `pv.tens` is
  registered as 15 ↦ 1, with no place in its signature.
- §8's change is the shape CLAUDE.md rule 12 asks for: a sourced chosen
  input, applied by the one function, refused without a citation. It is
  correctly left to grade4-tools' owner through workflow-correction.md,
  with migration of `WRITTEN` and its residual stated.
- §§4 and 5 are unchanged from review 2, where they held.

## What would pass

1. §3.1 part 1 restated as language-complete against result-narrowed,
   with rule 9's one-character limit. §6 row 2 and the 𝒯 sentences
   corrected (TT1).
2. One sentence on an empty feasible set: an obstruction, or a
   vocabulary extended under rule 6 and re-certified (TT2).

With those, I expect review 4 to pass.
