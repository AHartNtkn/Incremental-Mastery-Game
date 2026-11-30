# Theory review 17 of note 105: what makes every answer to a research ask usable (round 9, reader A)

- **Reviewer:** thread "Review note 105 round 9 (reviewer A)", reader A of round 9 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 17: reader A of a round takes the first number of the pair.
- **Not read:** reader B's review of this round.
- **Reviewed:** [note 105](../../theory/105-usable-answers-resolution.md) round 9 at `744c0b85`:
  `3c0338f5` (method (a) of note 103 R2: R6 patched for reviews 15 and 16) and `744c0b85` (the
  editorial side commit, note 103 R3). The round changed R6 (Exclusions, Families, Readings, Pairs,
  cases 1, 4 and 5, Why, Mechanism, On the cases), §6's R6 row and closing paragraph, §7's
  `puzzle-set-standard` and `research-asks.md` items, and the status line.
- **Checked against:**
  - `docs/research-asks.md` A1 to A9 (A4's three exits, A5's unknown and its exit, A6);
    `procedure/ask.py`; every draft in `docs/ask-drafts/`;
  - `docs/workflow-correction.md` W1, W2, W6, W9, W10;
  - CLAUDE.md rules 2 and 11 to 14 and its table "Find what governs your task"; decisions
    2026-11-26 "Research asks are constructed, not checked" and 2026-11-30 "A question a
    well-defined question can settle goes to the researchers";
  - notes 46 (R3), 68 (§§4, 5), 95, 103 (R2, R3) and 107 (R1);
  - the cases: note 102, its resolution and its row in `research-question-quality.md`; note 100
    reviews 10 to 16; note 101 review 1; note 104 (§§3 to 5) with its drafts and reviews;
  - reviews 1 to 16 of note 105, finding by finding.
- **Method.** [`105-usable-answers-review-17-check.py`](105-usable-answers-review-17-check.py)
  (same directory; reads git objects only) reproduces every quote below, reads
  `pick-fixed-ports`'s objective rows, free guarantee and evaluations, and computes its undominated
  options under round 9's several-rows sentence as written and under Pareto. It also prints the toy
  tables of B2 to B4. I ran round 9's R6 by hand on note 102 and on each stored draft with an A4.

## Question

Does round 9's R6 give the right exit on every case it can meet, and on the stored ones? Are the
findings of reviews 1 to 16 resolved?

## Verdict

Not accepted.
- **B1** is blocking, with a **live instance**: `pick-fixed-ports`.
- **B2, B3 and B4** are blocking, with **no live instance**.
- **E1 and E2** are editorial. Neither changes an act on a stored case.

Review 15's B2 and review 16's B3 (for the unbounded kind) are resolved. Review 15 B3 and review
16 B1 are resolved for a status quo that one option dominates. What is left of review 15 B1,
review 16 B2 and review 16 B3 is B1, B2, B3 and B4 here.

## Blocking findings

**B1. The several-rows sentence, as written, is not Pareto. It says an option dominates "only if
it does on every row", so a tie on one row blocks dominance. On `pick-fixed-ports` that turns
the second exit into a refusal. Live instance: `pick-fixed-ports`.**

- **What the round says** (check item 1). "With several objective rows, one option dominates
  another only if it does on every row, unless an input row sources an order among them".
  "Dominates" is defined just before it: "at least as good on every reading and better on at
  least one". So to dominate on a row is to be strictly better somewhere on that row. Where two
  options tie on one row, neither dominates the other on that row. Under the sentence, neither
  dominates the other at all. The commit message says "several objective rows by Pareto", but
  the text does not say that. It also states only a necessary condition ("only if"). It never says
  when an option does dominate across rows.
- **The live case** (check item 2). `pick-fixed-ports` has two objective rows, `fidelity` and
  `menus`. Its free guarantee says "Every ordered option decodes every stored step". So the five
  ordered options tie on `fidelity`. On `menus` they are nested, and (H) is above each of them.
  - **As written:** no ordered option dominates another, because each pair ties on `fidelity`.
    No pair ties on both rows either, so every pair is unseparated. That leaves five undominated
    classes with (S) out, which is case 5: refused.
  - **Under Pareto** (at least as good on every row and reading, better on one): (H) alone is
    undominated. That is the second exit, deciding (H), as the draft stores it ("separated") and
    as note 104 §4 decides it. "On the cases" says "the narrower readings are dropped where note
    104 drops them".
  - `pick-star-ports` and `pick-reading` keep their first exit either way: (O_L) is unbounded,
    and case 1 comes first.
- **For a pass:** define dominance over several rows directly. For example: "at least as good on
  every row at every reading, and better on at least one row at one reading", unless a sourced
  order applies. Say how ties combine with that order (an order such as rule 11's tie-breaks is
  lexicographic). Check the result on `pick-fixed-ports`.

**B2. "Unseparated" covers two different things. In one, the pair turns on an input that is
still uncertain, and an answer can separate it. In the other, every input is fixed and the pair
trades off across contexts, operating-point instances or objective rows. Case 3 builds an ask
for both. In the second kind, no answer about any fact can separate the pair. What is open is
the objective, which is A4's first exit. No live instance.**

- **What the round says.**
  - A reading is a value of each input, and "each context of the operating point is a separate
    reading" when the objective is per context.
  - Several rows are compared as coordinates "unless an input row sources an order".
  - Case 3: "Exactly two undominated classes, and the status quo is in one of them. Go on to A5
    with one unknown for the pair."
- **What a fact can separate.** Take X = (1, 0) and Y = (0, 1) per context, with every input
  fixed and Y the status quo (check item 3). They are unseparated, so case 3 builds an ask. But
  both vectors are already known, and no value of any input changes them. A5's unknown is "the
  single quantity whose value would separate the options", and here there is none. What is left
  open is how the objective weighs the two contexts. That is A4's first exit: "the objective does
  not rank this decision where the game runs", so the objective for that choice becomes the
  decision. Two objective rows that disagree with no sourced order are the same case.
- **Why this matters for the note.** A5's exit ("a cut that cannot be derived … Go back to A2")
  or R3 may still catch such a pair, but only through the author's judgment. The tool has what
  it needs to compute the exit, because it knows which coordinates are input values and which
  are contexts or rows. §4 asks the tool to "compute every verdict it can from the author's
  judgments". Case 3's "built" claims an ask that §3 item 2 says is worth nothing: no correct
  answer changes the act.
- **Operating-point instances.** Review 16 B2 asked whether each operating-point instance's
  contexts are readings (`regime-l-terminal-value` has L1, L2 and L3; `lesson-refusal-cap` is
  evaluated "on both instances"). Round 9 dropped the phrase "the operating-point instance" but
  does not answer that question. Instances, like contexts, are places where the game runs, not
  states it is uncertain between. A trade-off across them belongs to the case above.
- **Live instance: none.** No stored draft has an unseparated pair (every stored A4 verdict is
  `separated` or `infinite_or_tie`). Note 102's pair (1, 2) is unseparated through two readings of
  a source, which R6 already sends to A2's exit (see E1).
- **For a pass:** case 3 applies only to a pair that is ranked (one dominates, or they tie) at
  each value of the uncertain inputs, with the ranking flipping between values. A pair left
  unseparated at a fixed value of the inputs (across contexts, instances or rows with no
  sourced order) goes to the first exit, with the objective for that choice as the decision.
  Name this in R8's brief 5.

**B3. Case 4 cannot fire for an excluded status quo. "Exclusions first" drops it before any pair
is classified, so the tool has no record of any option dominating it. Every excluded status quo
with two or more classes then goes to case 5. Case 5's closing text then says nothing about
running an act that breaks a sourced constraint. No live instance.**

- **What the round says** (check item 1).
  - An excluded option "is dropped before any comparison", and the tool "lists every remaining
    pair".
  - Case 4 applies when "the status quo is not among them (dominated, or excluded by a
    constraint), and exactly one undominated class with one member dominates the status quo".
  - Case 5 applies when "it was excluded by a constraint and none dominates it".
- **What follows** (check item 4). The excluded status quo is in no listed pair, so "dominates
  the status quo" is never recorded for it. The words "or excluded by a constraint" in case 4
  never apply, and "none dominates it" in case 5 is true by construction. Review 13 E1 made the
  same point in its own terms: "An option excluded by a constraint has no class".
- **Case 5's end state.** It is stated only for a dominated status quo ("keeps running an act
  that is dominated"). For an excluded one, "the decision stays where it is" means that an act a
  sourced constraint forbids keeps running, and nothing says so. Review 15 B3 asked for exactly
  this case ("for an excluded status quo, meets the constraint where") and to name it.
- **Live instance: none.** `lesson-refusal-cap` has an excluded status quo. Its finite options
  tie, so it takes the first exit before case 4.
- **For a pass:** do one of these.
  - Say how case 4 tests an excluded status quo. For example, classify its pairs on the
    objective before it is dropped, for case 4's test only.
  - Or take "excluded" out of case 4. Then state case 5's end state for an excluded status quo
    as plainly as for a dominated one, and say that no stored draft is in that position.

**B4. An infinite family gets one recorded kind, "unbounded". A family with a best member, or
with many undominated members, still enters as one entry. The tool can then decide, or ask
about, something that is not one setting. No live instance.**

- **What the round says.** "When the argument shows that every member is dominated by another
  member, the family is unbounded". The mechanism "takes the stated argument as one entry" and
  "marks an infinite family unbounded when its argument shows no best member".
- **Review 16 B3**, for a pass, asked for three kinds: a best member m (the family enters as m);
  every member dominated (the first exit); members unseparated from one another (refused).
  Round 9 gives the second and resolves the live instances, `pick-star-ports` and `pick-reading`.
  It does not give the other two.
- **What the tool does with them** (check item 5).
  - **A frontier**, for example F_t = (t, 1 − t) over t in [0, 1]. No member dominates another,
    so the family is not unbounded. Entered as one entry, it is one class. With the status quo in
    another class, case 3 builds an ask whose side selects "F", which is not one setting. With
    nothing else left, the second exit decides "F". By the note's own count, such a family has
    more than two undominated classes, which is case 5.
  - **A best member.** The second exit decides the family entry. The text never says that the
    entry is replaced by m.
- **Live instance: none.** The stored infinite families are (O_L) (unbounded) and the finite
  (H*r) (entered as members).
- **For a pass:** give the family entry the other two kinds, as review 16 B3 set out, and say
  what the tool computes from each.

## Earlier rounds' findings

- **Review 15 (round 8, reader A).**
  - B1 is resolved in substance. The objective is read "in the form its row states", per context
    or as its aggregate, and several rows are named. The sentence that combines rows is B1 here.
    What an unseparated pair under a per-context objective leads to is B2 here.
  - B2 is resolved. An unbounded family that no outside option dominates takes the first exit,
    and case 1 comes before the second exit. On the toy X = (10, 0), O_L = (0, L), (O_L) is
    unbounded and X does not dominate it, so the result is the first exit.
  - B3 is resolved for a status quo that one option dominates (case 4). The several-dominators
    case keeps the status quo running and says so. The rule claims no act there, routes the case
    to research (rule 2), and leaves it to be measured when it occurs (W1). I accept that: it
    chooses no criterion, so it does not contradict §3 item 2. The excluded status quo is B3 here.
  - E1, E2 and E3 are resolved: the rule 7(a) example is dropped, review 14's check is called
    exhaustive, and §7 gives R4's conjoined indicator as the route. E4 is resolved: round 9 is
    two commits.
- **Review 16 (round 8, reader B).**
  - B1 is resolved as review 15 B3 above. Its first suggestion is now case 4.
  - B2 is resolved for an aggregate objective. Its related point about several operating-point
    instances is open (B2 here).
  - B3 is resolved for the unbounded kind and its live instances. The best-member and frontier
    kinds are B4 here.
  - E1, E2 and E4 are resolved. E3 is resolved in words; the mechanism is B3 here. E5 is
    resolved: §7 names note 95 §4's sentence and says why the restart is no longer needed.
- **Reviews 13 and 14** stay resolved as reviews 15 and 16 recorded. Review 13 E1 ("An option
  excluded by a constraint has no class") is the ground of B3 here. Review 14 E1 (case 4 against
  the second exit) holds: case 4 needs two or more classes.
- **Reviews 1 to 12** stay resolved.
  - Round 9 touched none of R1 to R5, R7, R8 or §§1 to 4.
  - The R6 findings among them hold under round 9:
    - review 4 F1: no not-determined row falls on a dominated status quo, because case 4
      switches first;
    - reviews 5 F2 and 6 F1: as review 15 B3 above;
    - reviews 7 F1, 8 F1, 9 F1 and 10 F1: moot, since no minimax is borrowed;
    - review 7 S1: case 1 now fires on its example;
    - review 8 F2: a tied class goes to the first exit;
    - reviews 9 F2, 10 F3, 11 B1 and 12 F3: more than two classes are refused;
    - review 9 F3: "at the operating point" stays;
    - review 10 F2 and 12 F1: case 4 lands a decision before the restart, and case 5 states
      its route.

## Checked (holds)

- **Case 4's switch.** If an undominated D is the only undominated option that dominates S, then
  every other undominated option is unseparated from S. One that S dominated would be dominated
  by D through transitivity. One that tied S would be dominated by D. So landing D picks nothing
  among the undominated options on the objective. It moves A6's existing no-information act (the
  status quo) to an act that is at least as good on every reading. No criterion of §3 item 2
  prefers S to D.
- **102 under R6 alone.** Take the author's A4 as given: options 3 and 4 excluded, S dominated
  by option 2 only, and (1, 2) unseparated. Then case 4 lands option 2, and the restart has two
  classes with the status quo in one. What the full set of rules does with 102 is E1.
- **The stored drafts under round 9**, reading the several-rows sentence as Pareto (B1):
  - `pick-set-or-ordered`: the second exit.
  - `pick-fixed-ports`: the second exit, (H).
  - `pick-star-ports` and `pick-reading`: the first exit, because (O_L) is unbounded.
  - `carrier-per-act`: the first exit (tie).
  - `lesson-refusal-cap`: the status quo is excluded and the rest tie, so the first exit.
  - `regime-l-terminal-value`: the first exit (infinite).
- **Method.** Note 103 R2's alternation holds: round 8 was (b) and round 9 is (a). Note 103 R3's
  separation holds: the defect fix and the editorial changes are separate commits.

## Editorial (no change to an act on a stored case)

- **E1. For 102, "On the cases" and §6's R6 row describe an ask that the note's own rules do not
  build.** They say the restart reaches "the third exit, whose not-determined row is option 2",
  and "then the ask on 1 against 2". But §6's R3 row says "with R1's clause, 'act' has two
  readings: A2's exit". M1 says of the same comparison: "That is A2's exit, a pending input, not
  a question". R6's Readings bullet agrees: "Two readings of what a source says are not readings
  but A2's exit (R3)". Under R1 and R3, 102 stops at A2 before A4 runs. What R6 alone does, on
  the author's A4, is land option 2 and restart. The restart's pair (1, 2) is then A2's exit
  again, not the third exit. Say that in both places.
- **E2. The "Why" misstates what rounds 2 to 6 tried.** It says they tried "a convention for which
  of several dominating options to land". They tried conventions for the act on no answer when
  the status quo is dominated (minimax regret by note 46 R3, "no act is chosen", a named research
  note), whatever the number of options that dominate it. Round 8's wording was accurate. Say
  "a convention for the act when the status quo is dominated and more than one undominated option
  remains", or cite the rounds for what they did.

## Handed on

None. Every finding is on the note's text.
