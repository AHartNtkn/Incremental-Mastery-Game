# Theory review 11 of note 105: what makes every answer to a research ask usable (round 6, reader A)

- **Reviewer:** thread "Review note 105 round 6 (reviewer A)", reader A of round 6 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 11: reader A of a round takes the first number of the pair.
- **Not read:** reader B's review of this round.
- **Reviewed:** [note 105](../../theory/105-usable-answers-resolution.md) round 6 at `f5f4eb55`
  (the round's commit `849a2b1`, method (b) of note 103 R2: R6 rederived whole). The note is
  unchanged on main since then.
- **Checked against:**
  - `docs/research-asks.md` A1 to A9 and its property table (Q15); `procedure/ask.py` (A1's
    status-quo refusal, A2's row kinds, A4 to A6); the drafts in `docs/ask-drafts/`;
  - `docs/workflow-correction.md` W1, W2, W6, W9, W10;
  - CLAUDE.md rules 2, 11 to 14 and its table "Find what governs your task"; decisions 2026-11-26
    "Research asks are constructed, not checked", 2026-11-30 "A question a well-defined question
    can settle goes to the researchers", 2026-11-26 "A lesson item allows three tries at each
    commit site", 2026-11-30 "A course's puzzles are a maximal feasible set (note 95)";
  - note 46 R3; note 68 §§4, 5; note 95; note 103 R2, R3;
  - the cases: note 102, its resolution and its row in `research-question-quality.md`; note 100
    reviews 10 to 16; note 101 review 1; note 104 and its reviews;
  - reviews 1 to 10 of note 105, finding by finding.
- **Method.** [`105-usable-answers-review-11-check.py`](105-usable-answers-review-11-check.py)
  (same directory; reads git objects only) reproduces every quote below and runs the two small
  tables of B1 and E1. I reran review 7's check script at `f5f4eb55` for R1's counts and the drafts.

## Question

Does round 6's R6 do what it claims, on the stored cases and on the decisions it cites? Are the
findings of reviews 1 to 10 resolved?

## Verdict

Not accepted. B1 is blocking: it changes what the procedure would do on a real case, though no
stored draft has that shape today. E1 to E5 are editorial: none changes an act on a measured or
stored case. Every finding of reviews 9 and 10 is resolved.

## Blocking finding

**B1. When there are more than two undominated classes, R6 names "an ask on one pair" as a way
to narrow them. The construction cannot build that ask. Under R5 (c), every decision with two
open components ends in this case.**

- R6, case 4: "The construction stops, and the decision is narrowed first: by Claude's research
  note, or by an ask on one pair whose answer drops an option, after which A4 is run again"
  (check item 1).
- That ask needs an A1, and neither available A1 works:
  - If A1 lists every option, A4 again finds more than two undominated classes. The tool
    "computes the exit" and stops at case 4.
  - If A1 lists only the pair, the other undominated options must be "excluded with a source"
    (R5 (b)). Nothing sources that: they are undominated. If the status quo is not in the pair,
    `ask.py` refuses the A1 ("the status quo must be one of the options").
  - The pair ask's cells would have to select "drop X" or "drop Y". A6 and A9 have no such action.
    They select an option that lands.
- The case is not rare. R5 (c) adds mixed settings as options, so a decision with two components,
  each open, has four settings. When each component's effect has an unknown sign, all four are
  undominated (item 2). Every two-component decision then reaches case 4. Under R6, the research
  note is the only route left. Round 5 would have sent that decision as one ask, with flaws that
  reviews 9 F2 and 10 F3 found.
- **Live instance:** none. Under R6's classes, every stored draft that reached A4 ends with one
  undominated class or at the first exit. No stored draft lists components yet (R5 is new), so
  none can show the two-component case.
- **For a pass:** do one of these.
  - Define the narrowing ask: its A1 (the pair, with the other undominated classes held aside by
    R6 case 4 as the stated reason, in place of a source), its status quo when the pair does not
    hold the one that runs, and A6 and A9's action ("drop the loser and rerun A4"). Show it on the
    two-component case.
  - Or strike that route, keep the research note as the only route out of case 4, and say in R6's
    "Why" that a decision with several open components is narrowed one research note at a time.

## Earlier rounds' findings

- **Review 10 (round 5, reader B).**
  - F1 is resolved. A learner-range row names its form and its option set, each with a source.
    Without them it takes A2's exit. Note 68 cites the three-tries decision for the form. (E2 and
    E3 below are smaller gaps in the same bullet.)
  - F2 is resolved. The not-determined row names note N, opened first with `note.py new`. A9
    applies N's rule when N is adopted. §7 carries A9's change.
  - F3 is resolved. With more than two undominated classes, no ask is built (case 4). B1 above is
    about the way out of that case, not about partial answers.
  - S1 is resolved: weakly dominated options are dropped (but E1). S2 is resolved:
    `puzzle-set-standard` is withdrawn by this note, with its owner and the reason (note 95). S3 is
    resolved: the note is numbered before send, and the parser checks its Governs line. S4 is
    resolved ("maps to the status quo option").
- **Review 9 (round 5, reader A).**
  - F1 is resolved, as review 10 F1. Its last request, "Say that the classes are recomputed when
    A1's options change", is replaced by a sourced option set. E2 is what remains of it.
  - F2 is resolved, as review 10 F3.
  - F3 is resolved. "The comparison that decides is the one at the operating point", and the first
    exit is taken there. Q15 holds.
  - S1 is resolved (the Governs line names the draft's slug). S2 is resolved. S3 is resolved
    ("every option's objective value is infinite").
- **Reviews 1 to 8** stay resolved, as reviews 7 to 10 recorded.

## Checked (holds)

- **R1's counts.** Review 7's script at `f5f4eb55`: row 1 is 11, row 2 is 34, and 104's total is 45.
- **The drafts.** `carry-learning-cost`, `pick-star-size-bound` and `puzzle-set-standard` hold
  only A1, as M2, M3, R7 and §7 say. Note 95's decision names `puzzle-set-standard` on its Governs
  line, so withdrawing it by this note matches R7.
- **102 under R6.** S is dominated by option 2, and options 1 and 2 are unseparated. That gives
  two classes with the status quo dominated. A research note is opened, and the not-determined
  row names it, as §6 says. (Under R1 and R3, 102 stops at A2 first; §6 states R6's row as
  conditional on the author's dominance claim.)
- **Note 68 under R6, as it stands today.** The row cites the decision's "minimax regret in bias".
  t = 3 is the one undominated option, so the second exit applies, with no ask.
- **The operating point.** A tie there, with a difference only on the simplest instance, is a tie.
  If it is the only undominated class, the first exit follows, as Q15 requires.
- **The not-determined row with a dominated status quo.** It is fixed before send, it is frozen
  with the ask, and A9 has the action that ends it. That closes review 10 F2's gap.
- **`send` removes the draft, but N's Governs line still identifies the ask.** The sent note's
  filename keeps the slug (`NN-open-problem-<slug>.md`), and Governs is free text that no tool
  resolves.

## Editorial (no change to what the procedure does on a stored case)

- **E1. The "Why" sentence overclaims for the weak case.** "Dominance needs no convention: every
  criterion Milnor compares rejects a dominated act". Under weak dominance, maximin can tie the
  two options: X = (1, 5) and Y = (1, 3) both have worst case 1 (item 3). So maximin does not
  reject Y. Dropping Y is still admissible under every criterion, because X is optimal whenever Y
  is. The rule's own reason ("no answer can make the dominated option better") is enough. Say
  that, and keep Milnor for the strict case.
- **E2. The regret's option set is not tied to A1's options.** The row names "the option set the
  regret is taken against", but R6 does not say how that set relates to A1's options. Regret
  against a set that omits a listed option is not minimax regret for this decision, and review
  9 F1's third table shows the classes moving with the set. On note 68: the row's set is "the
  tries-per-site options", but `lesson-refusal-cap`'s A1 also lists "N = k … counted per item" and
  "N = 1" (item 4). Say that the set is A1's options, or contains them, and that it is the set as
  it stands after R5 (c)'s additions.
- **E3. The parser cannot see an unmarked range.** "A2's parser refuses an aggregated-range row
  that names no form or option set". But A2's row kinds are objective, model, operating point,
  constraint and parameter (item 5). Nothing marks a row as an aggregated range, so the parser
  refuses only rows the author has marked.
  - A learner range entered as a plain range of readings gets dominance over every learner law,
    not a minimax. That can leave a pair unseparated and send an ask on a learner quantity, which
    rule 9 bars.
  - Name the field (for example `aggregate: {form, options, source}`). Add "a learner range not
    marked as aggregated" to R6's residual, and to R8's brief 5.
- **E4. Note 68 is reproduced only through its own decision.** Note 68 §5 states "The minimax
  regret is attained only at t = 3" with no source for the form, and §4 had noted that "Maximin
  and minimax regret then tie every finite N" on the wider class. Under R6, §5 as written would
  have stopped at A2's exit. The decision that §5 produced now supplies the form. Say so in "On
  the cases", rather than presenting note 68 as a case R6 reproduces.
- **E5. Two sentences of A5 and A6 have no use under one unknown per ask.** These are A5's
  "'Exists, is finite and is attained' is three unknowns, ordered by which options depend on them"
  and A6's "With several unknowns, the rows follow A5's order". §7 amends A5 and A6 but does not
  name them (item 6). Strike them, or say what a pair needing several quantities does.

## Handed on

None. Every finding is on the note's text.
