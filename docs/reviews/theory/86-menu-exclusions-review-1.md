# Theory review: note 86, declared menu exclusions judged on rendered previews (review 1)

**Verdict: fail, three must-fix findings and three to correct.** The
note's diagnosis holds. Rule 11 has grown a criterion for each screen,
sources have been stretched past their populations, and no reviewer has
seen a screen. Q3 (proposals that change a screen attach before and
after previews) is sound and agrees with the decisions already
adopted. The look confirms the 47 + 38 problem it names: the carry is
the one digit written from its own two-detent board.

But the mechanism Q1 adopts, an unsourced exclusion adopted because of
how the selection's output looks, is not what the governing texts allow:

- rule 6 publishes the instrument conventions before candidates, and
  note 80 already read it as forbidding a convention changed to reach a
  result (RR1);
- C1, which the resolution of problem 38 proves its rule meets, forbids
  "builder's judgment that two builders could make differently". CLAUDE.md
  rule 12 admits sourced conventions as chosen inputs, and §4 says an
  exclusion needs no source (RR2);
- the one applied case reverses rule 11 (iv) on the case (iv) was
  adopted to decide. §4 says (i) to (vi) are not reopened, and
  refusal 2 leaves rule 11's feasibility clauses out (RR3).

Reviewer: this thread, which did not write note 86 (CLAUDE.md rule 3,
workflow-correction.md W8). Reviewed at `202fdac`
([note 86](../../theory/86-menu-exclusions-judged-rendered-resolution.md),
written at `b8e5602`). No tool records reviews of theory notes, so this
file is the record.

## What was checked against what

- §§2–3 and 7 against note 15 §7.18 rules 6–11, with the amendments
  (i)–(vi), and the resolution of problem 38 §3 (the decision procedure,
  tests 1–4, evidence and optimality) and §5 (selection). Also problem 38
  T3's criteria C1–C5 (`38-open-problem-hands-on-tasks.md`), which §3
  claims to prove "by construction".
- Against CLAUDE.md rules 1, 2, 5 and 12 and note 56 (§1 and §2's P21,
  "Candidate menu complete").
- §6 against notes 79 §2.1, 80 §§1, 3.1 and 3.3, and 81 §§3–5.
- §5 and §8 against the decisions "Reviews of what a player handles
  look at it rendered" and the `pipeline.py preview` decision, and
  against workflow-correction.md (W1, W8, W9, the eight steps).
- The look (below).

## What I saw

`python3 procedure/pipeline.py preview grade4 add_multi` renders
nothing. Grade 4 declares no `preview` in its `pipeline.json`, and the
tool says so. So the look follows §1's own route. I compiled the
compiler's 47 + 38 fixture (`interfaces/src/engine/chart.test.ts`) in a
scratch copy of `interfaces/`, drew it with `src/render/ItemView.tsx`
after the first n worked-solution commits, and took screenshots with
Playwright. The instrument was written for the look:

- the laws of the six templates;
- `add.fact` on a 0–19 board, `pv.tens` on {1, 2} (note 80 §3.1);
- place labels ones, tens, hundreds.

"Before" sets `pv.tens` to `number-board`. "After" is the fixture as
stored, with `pv.tens` on `tile-to-cell`. Nothing was written to the
repository except these images.

![Before, after six commits: the chart holds 4 7 over 3 8, 15 in the ones working cell, 5 in the ones answer cell and 1 in the tens carry cell; below, the 0–9 tray, a carry chip, a seven-box typed field, a 0–19 board, a separate two-detent board showing only 1 and 2, a number field and carry/no carry chips](img/86-review-1-before-carry.png)

![After, after six commits: the same chart, the 1 in the carry cell written from the tray; the two-detent board is gone](img/86-review-1-after-carry.png)

![After, all eleven commits: the chart reads 1 carried, 47 over 38, working 7 and 15, then 8, answer 85; the products rack shows carry, no carry and 85](img/86-review-1-after-done.png)

- **Before.** Under the chart sit the 0–9 tray and, lower down, a
  separate strip holding only two detents, "1" and "2", with nothing to
  say what it is for. The 5 of 15 is a tile dropped into the answer cell.
  The 1 of 15 is the 15 dragged onto "1" on that strip, and it then
  appears in the carry cell. Two digits of one column sum, written into
  two cells of one chart, are written two different ways.
- **After.** The strip is gone. Both digits of 15 are tiles dropped into
  their cells. That is how a teacher draws "write the 5, carry the 1".
  The rest is unchanged:
  - a seven-box typed field used twice to put 47 and 38 into the chart,
    though both are already shown in the rack;
  - the 0–19 board for every column fact;
  - the 8 brought down by a drag;
  - a typed number field for 85, which is already in the answer row;
  - the decision chips stacking up as products ("carry", "no carry").
- Eleven commits both times, through the same six response kinds that
  §1 counts. The carry moves from one board to the tray, and `add.fact`
  keeps its board. §6's four kinds need review 25 to drop `pv.split` and
  `pv.compose` as well.

## Would I be proud of it?

No. The exclusion fixes the one thing it targets, and the after screen is
better than the before. But 47 + 38 still asks the child to retype 47,
38 and 85, numbers the screen already shows. A careful teacher would
not draw that, and §6 rightly leaves it to grade 4 review 25. This No is
about the screen. The verdict on the note rests on RR1 to RR3, not on
this No. Even the after screen comes out of the selection through a
route the governing texts do not admit.

## What holds

- **Q1's reading of rule 5 is right as far as it goes.** Rule 6 says the
  conventions "contain no list of types to be typed", rule 8 makes 𝒯 an
  output, and the resolution of problem 38 §5 declares a menu. A menu may
  differ by type without declaring 𝒯.
- **Refusal 1 is the right test for 𝒯, and correctly joint.** Comparing
  the two whole selections, not the per-type menus, catches an exclusion
  that moves another type through rule 7(d) or canvas fit (problem 38
  §5, "Global coupling and order").
- **§6's case analysis is right.** Excluding slot-fill for `copy` leaves
  it no drag. `pv.split` and `pv.compose` are trace questions, not menu
  questions. The look shows this.
- **Q3 is sound.** It extends the decisions on rendered reviews and on
  `preview` to theory notes, which the `preview` decision already
  anticipates ("theory reviews about what a player sees attach its
  images").
- **§1's measurement** reproduces. The six amendments under rule 11 and
  note 79's application under rule 10 are on main. The 21 review rounds
  had no rendered grade 4 item: the record stage has not run.

## Findings

**RR1 (an exclusion is a convention changed to reach a result). Must
fix.** Rule 6: "Instrument conventions are published *before
candidates*." The resolution of problem 38 §3: "Publish the canvas
bounds, option vocabulary, error model, response law and any limits …
before generating candidates. These are conventions about the
instrument, shared across families." Note 80 §1 applied this to the
very tray in question: "Rule 6 does not allow changing a convention to
reach a result, so this choice needs a reason of its own." Note 86 makes
the reverse its design. An exclusion row carries "the path of a rendered
preview of an affected family before the exclusion", a picture of the
selection's output. It is adopted because the look disliked that output,
and its reason is "not a derivation". That is a convention changed to
reach a result. §2 quotes rule 6's "Declare the carriers …" and leaves
out "before candidates".

The fix is not to drop exclusions. It is to give each one a reason of
its own that does not depend on the selection's output. The governing
texts already have a place for such a reason. Rule 1 preserves the
family's *checked methods*, and its assessed act "must come from the
family's work". §3 (c,d) of the resolution decides gestures by the
assessed act: "If the assessed act is …". An exclusion whose reason
cites the taught method's own act is a sourced convention. One example:
the source method writes the carry digit in the carry place with the
same act as the answer digit, a written digit, not a lookup of a
computed value. Such a reason holds whatever the selection returns. The
look may prompt the search for that reason. It cannot be the reason.

**RR2 (C1 and CLAUDE.md rule 12 forbid an unsourced input that decides
a template). Must fix.** Problem 38's T3 asks for a rule meeting C1:
"computable from traces, checkers, the declared base and readers, and
declared conventions (H8). No learner data, no playtest, *no builder's
judgment that two builders could make differently*." The resolution
(§3) claims its selection "proves C1 and C5 by construction". §8 of
note 86 says an exclusion "can encode one reviewer's preference" and
that "the independent item review is the only check on the rest". That
is the judgment C1 excludes. CLAUDE.md rule 12 names the chosen inputs:
"sampled items, taught methods, reasons, sourced conventions, proofs".
§4 says "an exclusion needs none" (no source). So it is none of these.
Note 56 §2 row P21 constructs the candidate menu as "every published
template whose responses can express the step's result". An exclusion
outside the published conventions breaks that construction, and the note
does not mention P21. With RR1's fix (a sourced reason, published as a
convention) the exclusion becomes a declared convention, P21 reads it,
and C1 holds. Without it, the note has to answer C1 directly, and I see
no answer.

**RR3 (the case reverses rule 11 (iv) while §4 says it does not reopen
it). Must fix.** Note 80 §3.1 adopted (iv) and applied it to this exact
type: "`pv.tens` has r = 2 … the board is faster, and rule 6 makes the
tray infeasible for `pv.tens`." Note 81 §4 item 3 names the sourced route
to put the carry on the tray anyway: a per-rule learning time for 9- to
10-year-olds, placing (vi) above (iv). That ask exits at A2 because its
operating point can be computed once the DAG and durations stages run.
Note 86 §6 says "tile-to-cell is feasible for `pv.tens` (note 80 §3)",
but note 80 §3.1 says the opposite. The tray becomes feasible only
because the exclusion removes the board that dominates it under (iv).
Refusal 2 ("every rule 1 to 10 and 12 test") leaves out the infeasibility
clauses of rule 11, (i), (iii) and (iv), so it cannot see this. The note
must do one of two things:

- (a) say plainly that an exclusion can lift a rule 11 infeasibility by
  removing the dominating template, and that the 47 + 38 case reverses
  (iv)'s adopted outcome. Then justify it against CLAUDE.md rule 1 (a
  derived result is binding) and against note 81 §4 item 3, the route
  already open for this question;
- (b) add rule 11's feasibility clauses to refusal 2, so that an
  exclusion cannot override a derived dominance. The 47 + 38 case then
  goes back to note 81's ask, or to an RR1-style reason from the taught
  method that rule 1 makes binding ahead of (iv).

(b) keeps rule 11 meaningful and is my recommendation. (a) makes every
derived criterion overridable by declaration in each subject.

**RR4 (least e is not merely a declared priority). Correct.** §3 lets an
exclusion lower the least e "because rule 11's evidence term is a
declared priority (§2)". In the resolution of problem 38 §5, the
sentence "These priorities are declared design conventions" closes the
second bullet (medium commits, sentences, certification cost). The first
bullet's terms, the drag count and the infimum of e, "determine optimal
assignments under C2–C4 and allow global tradeoffs required by C5".
§3's evidence paragraph ties maximizing worst-site evidence to proving C1
and C5. The reading that the evidence term is only a preference is at
best one reading of an unclear text. CLAUDE.md "How to settle an open
question" step 2 asks the note to settle it from the results, not
assume it. Either restrict exclusions to keep the least e (a further
refusal), or argue from C4 why a lower worst-site e still meets it. In
the 47 + 38 case nothing is lost: the tray gives `pv.tens` a feasibility
e of 0.9 on the 0–9 tray against 0.5 on its board. So the restriction
costs the case nothing.

**RR5 (the preview the rule names does not yet render grade 4).
Correct.** §5 makes `pipeline.py preview` the source of the before and
after images. It exists, but grade 4 declares no `preview`, so it renders
nothing. The stored `translation_types.json` still has the earlier tray
(the union of R_T) and a 435-detent board. A preview from "the current
inputs" (§8) would not show the screen the note describes until the
record stage runs on the adopted rules. This review's images, like §1's,
come from a hand-written fixture and instrument. Until a subject
declares `preview`, Q3's rule cannot be met by the tool it names. §5
should say so and name who supplies grade 4's preview commands (the
`preview` decision names the subject's tools and the item compiler's
builder).

**RR6 (§8's owner list skips step 2 for the gate it adds). Correct.**
Under workflow-correction.md, a change to `translate.py --record` and to
`construct.joint_best` needs a governing rule and a `decisions.md` entry
that licenses the files (CLAUDE.md rules 12–14). §8 says "licensed by the
decision this note becomes". That is right in form, but the decision
would have to name both refusals and RR3's choice. The note should also
state W9's residual for refusal 1: the "without exclusions" run checks
only the conventions as declared. A convention narrowed at the source
(RR1's route) would go through no refusal. That is acceptable only
because such a convention needs a source.

## What would pass

1. An exclusion carries a reason of its own, from the family's checked
   method or another source, and not from the selection's output. It is
   published with the conventions, and P21 reads it (RR1, RR2).
2. Refusal 2 includes rule 11's infeasibility clauses. Or the note argues
   directly why an exclusion may override a derived dominance, and why
   note 81's ask is not the route for the carry case (RR3).
3. A refusal that keeps the least e, or an argument from C4 (RR4).
4. §5 states that grade 4 has no preview yet and who supplies it (RR5).
   §8 states refusal 1's residual (RR6).

Applied to 47 + 38, item 1 may well justify the carry on the tray: the
source writes the carry as a digit, the same act as the ones digit. If
so, the after screen above is the right one. It should get there through
the source's reason, not the look's.
