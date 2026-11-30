# Theory review 10 of note 105: what makes every answer to a research ask usable (round 5, reader B)

- **Reviewer:** thread "Review note 105 round 5 (reviewer B)", reader B of round 5 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 10: reader A of a round takes the first number of the pair, reader B the second.
- **Not read:** reader A's review of this round.
- **Reviewed:** [note 105](../../theory/105-usable-answers-resolution.md) round 5 at `304809e1`
  (`e5b46794`, the patch for reviews 7 and 8, and `304809e1`, its side fixes; note 103 R3).
- **Checked against:** `docs/research-asks.md` A1 to A9; `docs/workflow-correction.md` W1, W9, W10;
  CLAUDE.md rules 2, 9, 11 to 14 and its table "Find what governs your task"; decisions 2026-11-26
  "Research asks are constructed, not checked", 2026-11-30 "A question a well-defined question can
  settle goes to the researchers", 2026-11-26 "A lesson item allows three tries at each commit
  site", 2026-11-25 "Course guarantees at and below the hold budget", 2026-11-30 "A course's
  puzzles are a maximal feasible set (note 95)"; note 46 §2 (R3); note 68 §§2, 4, 5; note 81 §4;
  note 102 (its A4 and outcome table); reviews 7 and 8 of note 105, finding by finding; every draft
  under `docs/ask-drafts/`.
- **Method.** [`105-usable-answers-review-10-check.py`](105-usable-answers-review-10-check.py)
  (same directory; reads git objects only) prints every quote below, the drafts and their steps,
  and a toy run of note 68 §5's declared range under the two criteria note 68 itself names. I ran
  R6 as written on note 68 §5, on 102, on 104 r4 F2, and on a three-class case.

## Question

Does round 5's R6 do what the note says on the cases it cites, without borrowing a decision rule?
Are reviews 7 and 8 resolved?

## Verdict

Not accepted. F1 to F3 are **blocking**: each changes what the procedure would do. S1 to S4 are
**editorial or minor**: none changes an act on a measured case.

## Blocking findings

**F1. R6's learner bullet takes "a minimax" from note 46 R3 without saying which. The two criteria
note 68 itself names give different decisions on note 68 §5, so R6 reproduces note 68 only on the
reading it does not state, and by R6's own rule two readings of a source are A2's exit.**

- R6: "the quantity enters as note 46 R3 says ('a declared convention with a stated source, or a
  minimax over a declared range'): the option's value is computed that way". Note 46 R3 says "a
  minimax over a declared range" and names no criterion (check script, item 1).
- The project has used three: note 68 §4 item 1, "Maximin and minimax regret then tie every finite
  N"; the three-tries decision, "minimax regret in bias"; the quitting decision, "minimax relative
  regret" (item 2). §3 item 2 of this note says that among undominated acts no criterion meets
  every requirement, so the choice is a convention that needs a source. Review 7 F1 asked for the
  criterion to be named; round 5 names it for note 68's case ("whose value is minimax regret") but
  not in the rule.
- On note 68 §5 they disagree. The declared range only says the chance of encoding "rises with a
  second try", "may rise with a third" and gains nothing after, and "Every law in the range is
  otherwise free". A law that barely encodes at any try is then in the range; under it every bound
  fails the lesson alike and the bound with fewest commits loses least. So maximin (Wald's minimax
  of loss) picks t = 1, while minimax regret picks t = 3. The toy run in item 3 (one site, commit
  cost 1, failed-lesson cost 10, as §5's "one commit is less than a lesson attempt") gives worst
  cases −11.0, −11.5, −12.45, −13.4 for t = 1 to 4 (maximin: t = 1) and largest regrets 9.0, 8.55,
  1.45, 2.4 (minimax regret: t = 3). The toy's numbers are mine; the direction holds for any
  costs with a failed lesson dearer than a commit.
- So R6 as written does not fix the option's value on the one case it cites, and R6's first bullet
  sends "two readings of what a source says" to A2's exit, which would stop note 68 instead of
  reproducing its decision. "Reproduces note 68 with no ask" holds only when the author picks
  minimax regret, which is the borrowed convention the round set out to remove.
- **For a pass:** either name the criterion and its source (the three-tries decision is a source
  for minimax regret in bias on that quantity only; say whether it extends, and what the quitting
  decision's relative regret means for it), or state that where the readings of "a minimax" give
  different classes the comparison is A2's exit, and then say what happens to note 68 under R6
  rather than that it is reproduced.

**F2. The "no act chosen" row has no route to an act. A9 takes the row's action, A8 freezes the
row, and nothing connects the research note R6 opens to this decision.**

- R6: when the status quo is dominated and no input row sources a choice, the not-determined row
  is "no act chosen: the status quo keeps running, dominated by …", and "the missing rule is opened
  as Claude's research note … in the commit that sends the ask"; `send` waits only until that note
  exists (item 4).
- A9: "locate it in the outcome table and take that row's action". A8: after the commit "only the
  status banner above the first section may change". So on a not-determined answer the procedure
  takes no act, and when the research note later yields a rule, no step applies it to this
  decision: the frozen row cannot name it, and R6 does not say that a "no act chosen" row returns
  the decision to A4 once the rule exists. The dominated status quo then runs with no end stated.
  This is D4's outcome (a not-determined answer leaving a beaten option in place), now labelled,
  without the step that would end it.
- On 102 rebuilt (§6): the not-determined answer it actually got would leave S running, and
  nothing in R6 would ever choose between options 1 and 2 except a new ask on the same pair, which
  meets the same row.
- **For a pass:** say what the row does next, for example that it maps to "the act that note N's
  rule selects among the undominated classes once that rule is adopted; until then the status quo
  runs", with N fixed in A4's artefact before send, and that A9 applies it when the rule is adopted
  (or that the decision then returns to A4 with the rule as an input row). Show it on 102.

**F3. With three or more undominated classes, R6's per-pair unknowns and its one not-determined
row give conflicting acts on a partial answer, and can again put the not-determined act on an
option the answer shows beaten (D4).**

- R6's third exit: "one unknown per unseparated pair of classes; each cell selects a class", and
  "the not-determined row: if the status quo is in an undominated class, maps to it". The rule is
  evaluated at A4. A6's only rule for several unknowns is "the rows follow A5's order", which A5
  fixes for unknowns "ordered by which options depend on them", not for pairwise comparisons.
- Take undominated classes {S}, {X}, {Y}, pairwise unseparated, S the status quo: three unknowns.
  Answer: U(S, X) determined, X better; U(S, Y) and U(X, Y) not determined (A7: "Partial answers
  are welcome and land in the 'not determined' row"). The rows select X, S and S. S is beaten at
  the true point by the answer, yet two rows land on it; and the act is undefined, since the rows
  disagree. The correct position is R6's own dominated-status-quo case on {X, Y}, which no row
  reaches.
- No stored draft has three undominated options today (item 5: every draft that passed A4 exits
  at "infinite_or_tie" or "separated"), so this is not on a measured case; but R6 claims to
  construct the not-determined row, and the tool would construct the wrong one. Two of note 104's later drafts
  (`pick-fixed-ports`, `pick-star-ports`) have six options each.
- **For a pass:** define the outcome table on the joint answer: drop the classes the determined
  cells show beaten, then apply R6's exits to what remains (one class: it; several with the status
  quo among them: the status quo; several without it: the dominated-status-quo row).

## Earlier rounds' findings

- **Review 8 (round 4, reader B).**
  - F1 is resolved in substance: case 4 no longer stops before every ask on a dominated status
    quo, the stop is no longer called A2's exit, and note 46 R3 is no longer applied to procedural
    choices. The rule that replaces it is F1 and F2 here.
  - F2 is resolved: ties are merged into classes before A5, a cell selecting a tied class is
    followed by the first exit for the choice within it, and 104 r4 F2 is run (one class). F3
    here is a related gap for partial answers, not a partial tie.
  - F3 is resolved: `carry-learning-cost` is in M2, M3, R7's cases and §7, with its owner and its
    A2 stop. Its draft holds only A1 (item 5), as M2 says.
  - S1 is resolved: the exits keep `research-asks.md`'s three names, and §7 says they are
    rewritten as R6 states them. S2 is partly resolved (S2 here). S3 is resolved (brief 4 checks
    the definition's domain). S4 is resolved (a form refusal is not an exit and does not save).
- **Review 7 (round 4, reader A).**
  - F1: the borrowed convention for procedural choices is gone, and note 68 is run in "On the
    cases". Its ask to name the criterion (regret against relative regret) is not met: F1 here.
  - F2 is resolved, as review 8 F3.
  - S1 is resolved (the first exit takes "no undominated class"). S2 is resolved. S3 is resolved
    ("strictly better on every reading"; but S1 here). S4 is resolved (R7's residual names a draft
    removed by hand, and the theory reviewers' brief fails it).
- **Reviews 1 to 6** stay resolved as reviews 7 and 8 recorded.

## Checked (holds)

- **Dominance and ties.** With "beats" strict on every reading, every criterion in §3 item 2
  rejects a beaten option and is indifferent within a tie class, so dropping and merging need no
  convention, as R6's "Why" says.
- **Note 68 under the regret reading.** Taking note 68 §5's regrets (t ≤ 2: at least a lesson
  attempt; t = 3: one commit; t ≥ 4: at least one commit against t = 3, two against t = 2),
  t = 3 strictly beats every other bound and the unbounded status quo is infinite, so R6 gives the
  second exit, as stated. F1 is about the reading, not this arithmetic.
- **102 under R6.** S is beaten by option 2 (102's A4: "The status quo (S) is dominated by option
  2"), options 1 and 2 are unseparated, so the third exit with a dominated status quo, as §6 says.
- **104 r4 F2.** Two options giving the same legal bindings at every context of A3's grade 4
  domain tie on the objective there and merge; R5's residual (same acts, different words) and
  R6's case are consistent.
- **The side commit** changes only §7's wording on the exits' names, as note 103 R3 allows.

## Editorial and minor

- **S1.** "Beats" is strict, so a pair where one option is at least as good on every reading and
  better on some is "unseparated" and gets an ask. By §3 item 2 ("information is worth something
  only if some outcome changes the act") that ask is worth nothing: the weakly better option is
  optimal at every reading. Strict is defensible (Wald's criterion does not satisfy weak dominance),
  but say what A4 does with such a pair (choose the weakly better option, which every criterion
  admits as optimal, or send the ask knowingly).
- **S2.** `puzzle-set-standard`: its A1 decision was taken by decision 2026-11-30 "A course's
  puzzles are a maximal feasible set (note 95)" ("No research ask is sent"; its **Governs:** line
  names the draft). So §7's "If its A1 no longer holds" is already known to hold, and the
  migration is a withdrawal; rerunning A2 for a taken decision does nothing. R7 removes a draft
  only "by a note that withdraws it", while §7 withdraws it "in the same commit"; say which note.
  "The coordinator assigns it" is not yet an owner (W10: "listed with its owner").
- **S3.** R6's mechanism: the tool "refuses `send` until the research note it names exists", but
  the tool cannot name a note that has no number yet. Say that A4's artefact names the note (or
  its slug), and the tool checks that file.
- **S4.** R6's not-determined bullet for an undominated status quo "maps to it", where the cell
  rows map to classes. When the status quo's class has tied members, say it maps to the status
  quo itself (what runs), not to the class, which would invoke the first exit on no answer.

## Handed on

None. Every finding is on the note's text.
