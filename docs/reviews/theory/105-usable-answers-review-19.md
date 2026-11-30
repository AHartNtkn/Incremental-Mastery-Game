# Theory review 19 of note 105: what makes every answer to a research ask usable (round 10, reader A)

- **Reviewer:** thread "Review note 105 round 10 (reviewer A)", reader A of round 10 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 19: reader A of a round takes the first number of the pair.
- **Not read:** reader B's review of this round.
- **Reviewed:** [note 105](../../theory/105-usable-answers-resolution.md) round 10 at `eb466178`:
  - `8cd8e737`, the defect fix (method (b) of note 103 R2: R6 rederived for reviews 17 and 18).
    It rewrites R6 (readings and coordinates, pair kinds, families, cases 1 to 5, Why, Mechanism,
    On the cases, Residual), R7's exit list, R8's brief 5 and the status line, and opens
    [note 109](../../theory/109-held-status-quo-resolution.md) with its index row.
  - `eb466178`, the side commit (note 103 R3): §6's R6 row and its "Mechanically" paragraph.
  - Note 109 as new text.
- **Checked against:**
  - `docs/research-asks.md` A1 to A9 (A3's instances, A4's evaluation and exits, A5's unknown, A6);
    `procedure/ask.py`; every draft in `docs/ask-drafts/`;
  - `docs/workflow-correction.md` W1, W2, W6, W9, W10;
  - CLAUDE.md rules 1, 2 and 9 to 14 and its table "Find what governs your task"; decisions
    2026-11-26 "Research asks are constructed, not checked" and 2026-11-30 "A question a
    well-defined question can settle goes to the researchers";
  - notes 46 (R3), 68 (§5), 95, 103 (R2, R3) and 107 (R1);
  - the cases: note 102, its resolution and its row in `research-question-quality.md`; note 100
    reviews 10 to 16; note 101 review 1; note 104 (§§3 to 5) with its drafts and reviews;
  - reviews 1 to 18 of note 105, finding by finding.
- **Method.** [`105-usable-answers-review-19-check.py`](105-usable-answers-review-19-check.py)
  (same directory; reads git objects only) reproduces every quote below, prints the stored A3 and
  A4 fields it cites, and computes the toy tables of B1, B2 and E2. I ran round 10's R6 by hand on
  note 102 and on each stored draft with an A4.

## Question

Does round 10's R6 give the right exit on every case it can meet, and on the stored ones? Does
note 109 hold what R6 sends it? Are the findings of reviews 1 to 18 resolved?

## Verdict

Not accepted.
- **B1** is blocking, with **no live instance** on the stored drafts. It is a regression of this
  round: it removes the case the construction exists for.
- **B2** is blocking, with **no live instance**.
- **E1 to E4** are editorial. None changes an act on a stored case.

Every finding of reviews 17 and 18 is resolved (see "Earlier rounds' findings").

## Blocking findings

**B1. R6 now lets a pair be unseparated only across readings, and a reading is a value of an
uncertain input. An ask is about a fact the inputs fix that A4 has not derived (R3). Such a fact is
neither a reading nor a coordinate, so a pair that turns on it has no kind under R6, and brief 5
fails it. The one case that builds an ask is then reachable only through input ranges, which no
answer can narrow. No live instance.**

- **What round 10 says** (check item 1).
  - Readings: "A reading is a value of each input that is still uncertain, within its sourced range
    (an interval an input row gives, as note 96's range of d)."
  - Unseparated: "at every reading one is at least as good as the other, X ahead at one reading and
    Y at another. An answer that narrows the readings can separate them."
  - The preamble and the Why: "An answer to an ask can narrow the first", and "An answer narrows
    the readings".
  - Mechanism: each pair's derivation "names the reading or coordinate that separates or trades
    off". Brief 5: readers check "that what separates or trades off each pair is named correctly as
    an uncertain input or a coordinate".
- **What an ask is about.** R3: "Each unknown is a quantity or proposition on A3's domain whose
  value the input rows fix: anyone who accepts every row gets the same value", and "the ask goes
  only for a comparison A4 cannot separate after a recorded attempt". A5: the unknown "is defined on
  A3's domain from A2's inputs". So the unknown is a consequence of fixed inputs that A4 has not
  derived. It is not an input, and it has no sourced range.
- **What R6 does with such a pair** (check item 1). Fix every input, so there is one reading. At
  that reading the inputs fix whether X or Y is ahead, but A4 has not derived which. R6's kinds need
  the comparison at each reading:
  - if X is in fact ahead, the kind is "X dominates"; if Y is, "Y dominates";
  - "unseparated" needs two readings with opposite winners, and one fixed input set gives one
    reading.
  The author cannot record a kind without the derivation the ask is for. If the author records
  "unseparated" and names the fact's two values as the readings, brief 5 fails the pair, because
  the fact is neither an uncertain input nor a coordinate.
- **What reaches the third exit instead.** Only a pair whose winner changes over an input's sourced
  range. An answer about a fact cannot narrow such a range. The note's own example is note 96's d,
  a detection rate the project measures, and note 107 R1 rules for the same kind of quantity that
  "it is measured (M2), not asked".
- **This round made it.** Round 9's kinds ended in a residual class ("they **tie** (equal on every
  reading), or they are **unseparated**"), so a pair A4 could not separate fell there. Round 10
  defines "unseparated" positively. Review 8 F1 found the same gap for round 4's regret ("For a pair
  left unseparated by a fact A4 could not derive, which is the only kind of pair R3 lets an ask be
  about, A4 has no per-reading values"). It was closed as moot when the regret went, and it comes
  back here through the definition of the kinds.
- **On the record.** `regime-l-terminal-value`'s stored A4 has this shape. Each option's bias is
  "minus infinity unless the planner is gain-optimal, and nothing shows either planner is". Its
  first exit stands on the stored `finite: false`, so its act does not change. No stored draft has
  a pair that reaches the third exit, so there is no live instance. But the third exit is the only
  case that builds an ask. W1 counts "an input the tool's own rules reach from a state ordinary use
  produces", and an A4 that cannot derive a fact is ordinary use.
- **For a pass:**
  - Let a reading also be a value that A4's recorded derivation leaves open for a fact the inputs
    fix: an underived proposition, or a quantity between computed bounds. Name the fact in the
    pair's derivation, and add it to brief 5's list beside inputs and coordinates.
  - Say what a pair unseparated only over a measured input's range leads to. Under note 107 R1 it is
    measured, not asked.
  - Check the result on `regime-l-terminal-value`'s A4 and on 102's restart pair.

**B2. The three kinds of infinite family do not cover every family. A family can have exactly one
undominated member that is not a best member, with the other members forming an endless chain.
The "frontier" parenthesis says "two or more members undominated", so the family fits no kind. If
the tool counts it as a frontier, it can build an ask whose other side selects no setting, which is
review 17 B4's defect. No live instance.**

- **What round 10 says** (check item 2).
  - "**best member** m (m at least as good as every member at every reading)";
  - "**unbounded** (every member dominated by another member)";
  - "**frontier** (anything else: two or more members undominated within the family)".
  - The mechanism "counts classes (a frontier as at least two)", and case 1 fires when "an
    unbounded family remains".
- **The family** (check item 2). Two readings. F_0 = m = (5, 0), and F_t = (t, t) for t in (0, 1).
  - For s < t, F_t dominates F_s. So no member with t > 0 is undominated. The supremum (1, 1) is
    not a member.
  - m against any F_t: m is ahead at r1 (5 > t) and F_t is ahead at r2 (t > 0). So m is undominated,
    and it is not a best member.
  - That gives one undominated member. So the family is not best member, not unbounded, and not two
    or more undominated: it fits none of the three kinds. "Anything else" and its parenthesis
    disagree on it.
- **What the tool can then do.** Say m is the status quo and the family is the only entry. Counted
  as a frontier of two classes, the pair is unseparated with the status quo in one class, which is
  case 3. The other side of the cut selects "the chain", which has no undominated member and so no
  setting to land. Counted as more than two classes, it is case 5, held.
- **What the note's own logic gives.** The chain is an unbounded part that no option dominates
  throughout: m does not dominate any F_t. As with (O_L), no option is best under every criterion.
  Laplace picks m, and maximin over the chain has a supremum of 1 that no member attains. That is
  case 1, the first exit.
- **Reachable.** A family whose end member behaves differently from the rest (a bound whose zero or
  "none" member is special) is a family R5 (b) admits. The stored infinite family, (O_L), is
  unbounded, so there is no live instance.
- **For a pass:** sort families by what the argument shows about the members that are not
  undominated:
  - a family is a frontier only when every member is dominated by, or tied with, one of its
    undominated members;
  - a family with any member dominated only along an endless chain has an unbounded part, which
    case 1 treats as it treats an unbounded family (dropped only if one option dominates every
    member of the chain).
  Fix the parenthesis to match.

## Earlier rounds' findings

- **Review 17 (round 9, reader A).**
  - B1 is resolved. "X is at least as good as Y when it is at least as good on every coordinate",
    and dominance means at least as good at every reading and ahead at one. Under this,
    `pick-fixed-ports` gives (H) dominating every other ordered option: the second exit, as note 104
    §4 decides.
  - B2 is resolved. A pair traded off at fixed inputs, across contexts, instances or rows, is the
    kind "traded off" and takes the first exit. The Why's wording on it is E2 here.
  - B3 is resolved by the second route it offered. An excluded status quo "is compared with
    nothing". Case 4 requires the status quo to be "feasible and dominated". Case 5 states the
    end state for an excluded status quo: it keeps running, and the research note names the
    constraint row it fails.
  - B4 is resolved for the best-member and frontier kinds it named. The family that fits none of
    the three kinds is B2 here.
  - E1 is resolved (`eb466178`): 102 stops at A2's exit, and after case 4 the restart's pair is A2's
    exit again. E2 is resolved: the Why now cites "minimax regret by note 46 R3, 'no act is chosen',
    a named research note".
- **Review 18 (round 9, reader B).**
  - B1 is resolved, as review 17 B1. `pick-star-ports` keeps (O_L) unbounded under Pareto.
  - B2 is resolved, and I accept the resolution. Case 5 builds no ask and claims no act. It states
    that the status quo keeps running because a decision not yet taken changes nothing that runs
    (note 109 §2 item 4). It names why the status quo is out, and it gives where the construction
    goes next: a research note that narrows, then a restart at A1. Note 109 holds the open act. This
    chooses no criterion, so it does not contradict §3 item 2. Its excluded half is review 17 B3
    above.
  - B3 is resolved. Operating-point instances are coordinates unless an input row aggregates them.
    The example is E1 here.
  - B4 is resolved as review 17 B4.
  - E1 is resolved: `pick-reading` ties, so it is one class with several tied members (the first
    exit). E2 is resolved: brief 5 and the residual name each row's form, instances as
    coordinates, and Pareto or a sourced order. E3 is resolved ("the only undominated class that
    is"). E4 is resolved: case 4 lands a class, and "a choice among tied members of the class is the
    first exit's". E5 is resolved ("no option is best under every criterion"). E6 is resolved: case
    4 records its derivation and saves its draft, and R7 and the mechanism name the switch and held
    cases.
- **Reviews 15 and 16** stay resolved as reviews 17 and 18 recorded. Review 15 B3 and review 16 B1
  are resolved through review 18 B2 above.
- **Reviews 1 to 14.** Round 10 touched none of R1 to R5 or §§1 to 4, so their findings there stay
  resolved. For the R6 findings:
  - review 4 F1: no not-determined row falls on a dominated status quo, because case 4 switches
    first and case 5 builds no ask;
  - reviews 5 F2, 6 F1 and 10 F2: as review 18 B2 above;
  - reviews 7 F1, 8 F1 (its regret part), 9 F1 and 10 F1: moot, since no minimax is borrowed.
    8 F1's underlying point, the fact A4 could not derive, is B1 here;
  - review 7 S1: case 1 fires on (O_L). Review 7 S3: dominance is weak (at least as good, ahead
    once), and the families follow it;
  - review 8 F2: a tied class goes to the first exit;
  - reviews 9 F2, 10 F3, 11 B1 and 12 F3: more than two classes are held, with no ask;
  - review 9 F3: "at the operating point" stays in R6's title and case 1;
  - review 12 F1: no ask waits on note 109 (its §2 item 5);
  - reviews 13 B1 and B2, 14 B1 and B2: weak dominance is computed by the tool from the pair
    kinds, and families enter by kind;
  - review 13 E1 and review 14 E1 hold as reviews 17 and 18 recorded.

## Checked (holds)

- **Pair kinds are exhaustive and exclusive, given each reading's comparison** (check item 1's
  `kind`). Any traded-off reading gives "traded off". Otherwise all equal gives "tie", one-sided
  gives "dominates", and two-sided gives "unseparated". B1 is about where those comparisons come
  from, not about the partition.
- **Case 4.** If an undominated class D is the only undominated class that dominates a feasible S,
  landing D chooses nothing among undominated options: no other undominated class dominates S, so
  the others stay options. No criterion of §3 item 2 prefers S to D.
- **The stored drafts under round 10.**
  - `pick-set-or-ordered`: the second exit.
  - `pick-fixed-ports`: the second exit, (H).
  - `pick-star-ports`: the first exit, (O_L) unbounded.
  - `pick-reading`: the first exit, one tied class.
  - `carrier-per-act`: the first exit (tie).
  - `regime-l-terminal-value`: the first exit on the stored infinite values (see B1).
  - `lesson-refusal-cap`: status quo excluded, the rest tie: the first exit.
- **102.** Under R1 and R3 it stops at A2's exit. On the author's A4 alone, case 4 lands option 2,
  and the restart's pair is A2's exit again. §6 and "On the cases" now agree.
- **Note 109 §2.** Items 1 to 5 follow from R6 and §3 item 2. Item 1's count is review 18's (12,200
  tables).
- **Method.** Note 103 R2's alternation holds: round 9 was (a) and round 10 is (b). Note 103 R3
  holds: the defect fix and the side commit are separate.

## Editorial (no change to an act on a stored case)

- **E1. The instances example names instances that are not at the operating point.** The note
  says "each operating-point instance A3 names (`regime-l-terminal-value`'s L1, L2 and L3)". The
  draft flags only L2 `operating_point: true`. L1 is the simplest instance and L3 is neither (check
  item 3). A4's exits are stated "at the operating point". If the simplest instance were a
  coordinate, a pair that dominates at the operating point but reverses on a one-node toy would be
  traded off. Name L2 only, and say that the tool takes the instances A3 flags `operating_point`.
  `regime-l-terminal-value` takes the first exit on infinite values either way.
- **E2. The Why says "a traded-off pair stays traded off at the readings where it is, so no answer
  decides it".** An answer that rules those readings out does decide it (check item 4: traded off
  at r1 and X ahead at r2; an answer "r2" leaves X dominating). The first exit is still right,
  for the reason case 5 gives: a cut with a traded-off reading on one side has no act on that side
  (A6). Say that instead.
- **E3. A sourced order with a row stated per context.** "Rows are compared in that order instead,
  each tie passing to the next row" does not say what happens when two options trade off across a
  row's contexts. Does that count as traded off at that reading, or does it pass to the next row?
  Rule 11's ordered criteria are all aggregates, so no stored case meets it. Say "traded off".
- **E4. Note 109's route when narrowing fails, and its first position.**
  - §3 calls the question "a well-defined one" and sends it to the researchers. Its decision is a
    choice of criterion among undominated options. §3 item 2 of note 105 says no criterion meets
    all the natural requirements, so choosing one "is a convention, which the project takes only
    from a source". Under note 105's own R3, no input fixes the answer, so the term is A2's exit,
    not a question. Say how such an ask would get past A2 and A4's first exit, or drop the claim and
    leave the route open. No act depends on it today (§2 item 5).
  - "The question" lists "more than two undominated classes, pairwise unseparated" among the
    positions, then asks only about the last two. In the first position the status quo is feasible
    and undominated, so A6's act holds. Say that it is outside note 109's question, and that what
    is open there is how to ask over more than two classes.

## Handed on

None. Every finding is on the text of note 105 or note 109.
