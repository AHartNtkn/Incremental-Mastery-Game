# Theory review 7 of note 105: what makes every answer to a research ask usable (round 4, reader A)

- **Reviewer:** thread "Review note 105 round 4 (reviewer A)", reader A of round 4 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 7: reviews are numbered per note, and reader A of a round takes the first number
  of the pair.
- **Not read:** reader B's review of this round.
- **Reviewed:** [note 105](../../theory/105-usable-answers-resolution.md) round 4 at `180242f0`
  (the round's patch `d6aae325` and its side commit `180242f0`).
- **Checked against:**
  - `docs/research-asks.md` A1 to A9 and its property table; `procedure/ask.py` (its exits, `save`,
    `send`); the drafts in `docs/ask-drafts/`;
  - `docs/workflow-correction.md` W1, W2, W6, W9, W10;
  - CLAUDE.md rules 1, 2, 9, 11 to 14 and its table "Find what governs your task"; decisions
    2026-11-26 "Research asks are constructed, not checked" and 2026-11-30 "A question a
    well-defined question can settle goes to the researchers";
  - note 46 (R3) and the two decisions R6 cites as applying it: 2026-11-26 "A lesson item allows
    three tries at each commit site" with note 68 §5, and 2026-11-25 "Course guarantees at and below
    the hold budget"; the old question standard's Q6 (`research-question-quality.md` before
    `f69bb328`);
  - note 103 (how an author answers findings);
  - the cases: note 102 and its A4; note 100 reviews 10 to 16; note 101 review 1; note 104 (§5)
    and its reviews; notes 81, 82, 85, 95;
  - reviews 1 to 6 of note 105, finding by finding.
- **Method.** [`105-usable-answers-review-7-check.py`](105-usable-answers-review-7-check.py) (same
  directory; reads git objects only, needs full history) reproduces every count and quote below.
  I ran R6 as written on the one decision the project took by its convention (note 68 §5), and
  R7 on every stored draft.

## Question

Does each rule do what it claims, on the cases and on the decisions it cites? Do the counts hold?
Does §7 migrate what the rules change (W10)? Are the findings of reviews 1 to 6 resolved?

## Verdict

Not accepted (F1 and F2 on the question; S1 to S4 are minor).

## Findings on the question

**F1. R6's case 4 takes its convention from note 46 R3 and from the decision on three tries per
commit site, but R6 run on that decision does not give that decision. The source is also read for
more than it says.**

- R6's "Why" says the project's rule "for a quantity nothing measures is note 46 R3", and that the
  decisions applying it "took minimax regret over the declared range". Note 46 R3 reads: "**Nothing
  is fitted to learners.** No quantity describing learners may be estimated from data …; one may
  enter only as a declared convention with a stated source, or a minimax over a declared range"
  (check script item 3). It is a rule for learner quantities in the learning objective. It does not
  speak of other inputs, such as an economy parameter or a model constant, and it does not say
  minimax *regret*. R6 applies it to every input row with a range. The old question standard's Q6,
  which R3 cites, says nothing about minimax either.
- Of the two applying decisions, the quitting decision (2026-11-25) uses "minimax relative regret",
  not minimax regret. Only the three-tries decision uses minimax regret. Both are about learner
  quantities (encoding by tries; a quit hazard). So the record supports minimax regret over a
  declared range of a learner quantity, once. R6's general rule rests on that one case. This is
  the class "a governing text read for more than it says" (100 r12 F2), which §1 M3 lists. §3 item 2
  requires the convention among undominated acts to have a source (CLAUDE.md rule 1), and two
  criteria that differ (regret and relative regret) can choose differently there.
- More decisive: R6 contradicts the decision it cites. Note 68 §5 declared a range for the
  encoding law and compared bounds of t tries per site. In that range "some law … encodes the unit
  only at a third try", so t = 3 beats t = 2 there. "In laws where the third try adds nothing, its
  regret against t = 2 is" one commit, so t = 2 beats t = 3 there. Neither beats the other on every
  reading, so under R6 they are unseparated and both undominated. The status quo (unbounded) "is
  excluded". Note 68 took A4's second exit: "the derivation separates the options … decide … No ask
  is sent" (check script item 4). Under R6:
  - if the excluded status quo counts as not undominated, this is case 4. Minimax regret picks
    t = 3 as an interim act, and the construction restarts with t = 3 as the status quo. Then it is
    case 3, and an ask is built on t = 2 against t = 3. Its unknown is whether a third try adds
    encoding, a learner quantity. Note 46 R3 bars estimating it, and rule 9 bars asking about it;
  - if the status quo counts as undominated, this is case 3 at once, with not-determined mapped to
    an option the constraint excludes.
  Neither gives the decision R6 cites, which decided with no ask. In the project's practice, a
  note-46 R3 range enters the objective as a minimax, and that minimax can separate the options (the
  second exit). R6 instead treats each point of the range as a reading over which an option must
  win everywhere. R6's "On the cases" runs 102 and the three-option case, not note 68.
- **For a pass:** say how a range declared under note 46 R3 enters A4. One answer consistent with
  note 68: its minimax is the option's value, so it can separate options (the second exit). Then
  ranges of other inputs are readings as R6 has them. Restrict case 4's convention to what its
  source covers, or give a source for a general one. Without such a source, case 4 for other inputs
  stops (at A2's exit, or with the choice among the undominated acts as a new A1 decision). Name
  the criterion the decisions actually use (regret against relative regret), and run R6 on note 68
  §5 in "On the cases".

**F2. §1 and §7 miss a third draft stored at an A2 exit with only A1, so R7 does not hold on
adoption (W10).**

- `docs/ask-drafts/carry-learning-cost.json` holds only A1. Note 81 §4 item 3 cites it and says "it
  exits at A2". Its operating point "is computed from the course plan, not asked, and the DAG and
  durations stages that give it have not run" (check script item 2). The commit that stored it says
  "A2 exit kept (operating point not yet sourced)" (`e875d4da`).
- M2 names `puzzle-set-standard` and `pick-star-size-bound` as A2 exits holding only A1. M3's last
  row lists only those two. §7 migrates or lists only those two. Neither §1 nor §7 mentions
  `carry-learning-cost`.
- R7's rule: a draft stopped at an exit is committed "with every step it reached and the step that
  stopped it". This draft does not meet it. W10: "what is not migrated yet is listed with its
  owner. A rule that existing work does not yet meet is a status line, not a rule."
- **For a pass:** count it in M2 and M3. In §7, rerun it through A2 under the new save (its
  operating-point row then stops it with the A2 artefact), or list it as not migrated with its
  reason and owner, as for `puzzle-set-standard`.

## Earlier rounds' findings

- **Review 6 (round 3, reader B).**
  - F1: the asymmetry is gone. Case 4 has one rule whether one option or several beat the status
    quo, and "chooses among nothing unranked" is struck. The dominated status quo is never kept, so
    the conflict with §3 item 2 and strong domination is resolved. The source of the convention is
    F1 here.
  - F2 is resolved. The name test is dropped. §5's "What it cannot refuse", its "On the cases", §6's
    R5 row and §6's closing paragraph now say that D3 is refused only when `on` is written as
    narrowly as the definition, and otherwise goes to readers. R8 brief 4 ("over the whole scope of
    what it selects") covers it.
  - F3 is resolved. M2 records note 85's withdrawal and the Superseded banner, M3's class drops the
    coin draft, and the gate refusal is dropped from R7 and §7.
  - S1 is resolved: the second row is 34 and 104's total is 45, with `compile.ts`, brainstorm 08's
    banner and one decision entry (check script item 1). S2 is resolved (R2 on model, data and
    summary rows). S3 is resolved (104 r4 F2 in M2, M3 and R5's residual). S4 is resolved (the
    parenthesis is gone). S5 is resolved (the dated correction goes in 102's per-note row, which is
    written by hand).
- **Review 5 (round 3, reader A).**
  - F1 is resolved, as review 6 F2.
  - F2: the two cases are now one, as review 6 F1. See F1 here.
  - F3 is resolved for the drafts it named: `pick-star-size-bound` is rerun, `puzzle-set-standard`
    is listed as not migrated with its reason, and the coin draft stays withdrawn. See F2 here for a
    third draft.
  - S1 is resolved (counts, and the banner is a unit when the table links it). S2 is resolved: A7
    is named in the status line and the index row, and A7's fallbacks must lie in `on`. S3 is
    resolved. S4 is resolved: R7 names A2's, A3's, A5's, A4's and A6's exits, and with no gate,
    how a deletion is recognised no longer matters. S5 is resolved. S6 is resolved. S7 is resolved:
    A1 names at least one row, and M2's note 104 heading names review 4.
- **Reviews 1 to 4** stay resolved as reviews 5 and 6 recorded. The three-option case of reviews 1
  and 2 is now case 4, and §5 says so.

## Checked (holds)

- **R1's counts.** Row 1 is 11: the decision, note 15 §7.18, the resolution of 38's eight `## `
  sections, `procedure/README.md` step 5. Row 2 is 34: note 66's six, note 56 §4, `compile.ts`,
  note 15 §7.16, brainstorm 08 §§2–5 and its banner, brainstorm 07's eleven, note 25's seven, the
  decision "Rules for composed skill tests (theory/25)", and `interfaces/README.md`, which has no
  `## ` heading and so is one unit. 104's total is 45.
- **R5 (d)'s premise.** 102's instance names are descriptions that U1's definition does not contain.
  The drafts on main name instances "a '*' port", "grade 4's bank", "L1", "L2", "L3". So no
  string test separates a restriction from ordinary use, as the note says.
- **R6 on 102.** 102's A4 says the status quo S is dominated by option 2, and leaves options 1 and 2
  unseparated with no objective value per reading. So it is case 4, no regret can be computed, and
  the construction stops at A2's exit, as §5 and §6 say.
- **M2's coin-draft account** holds: note 85 writes "withdrawn: Rule S answers its question", and the
  decision that cited the draft carries a Superseded banner.
- **R7's mechanism** matches `ask.py`: the A4 and A6 exits call `save`, and the A2, A3 and A5 exits
  call `die` without it. `send` unlinks the draft.
- **The status line and the index row** name A1, A2, A4, A5, A6, A7, A8 and A9, as §7 does.

## Minor (side)

- **S1. R6's case 1 never fires on its own example.** At note 104 §5's `*` ports, "every option's
  information is finite and the options are strictly ordered". Each option is beaten by a larger
  one, so under R6's definition no option is undominated. "The undominated options are an infinite
  family with no best member" describes an empty set. State the case as "no option is undominated
  (each is beaten by another)". Cases 1 to 4 then cover every outcome.
- **S2. "The third exit" names two things.** In `research-asks.md`, A4's third exit is "Some options
  remain unseparated. Go on to A5", which is R6's case 3. R6 gives the name to case 4's landing.
  §7 amends A4's text. Say how the exits are renumbered, or name case 4's landing differently.
- **S3. "Beats" is not said to be strict.** Milnor's strong domination is "better in every state".
  Under the decision of note 68, t = 3 and t = 4 give the same result in a law where the unit is
  encoded at the first try. So whether t = 3 beats t ≥ 4 depends on whether "beats" means strictly
  better on every reading, or at least as good on every reading and better on one. R6 does not
  say which. The answer decides whether an infinite family stays undominated.
- **S4. R7's removal rule has no mechanism and no residual.** "A draft is removed only by `ask.py
  send`, or by a note that withdraws it" is not enforced, since the gate is dropped. R7's residual
  (W9) names unstaging by hand, but not a removal by hand outside those two routes. Add it to the
  residual. The theory reviewers' brief could check removals as it checks committed drafts.

## Handed on

None. Every finding is on the note's text.
