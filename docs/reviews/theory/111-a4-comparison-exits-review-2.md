# Theory review 2 of note 111: A4's comparison of options and its exits (round 1, reader B)

- **Reviewer:** thread "Review note 111 round 1 (reviewer B)", reader B of round 1 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 2: reader A of a round takes the first number of the pair, reader B the second.
- **Not read:** reader A's review of this round (review 1), and the reviews of note 105's rounds
  11 and 12 (reviews 21 and 22).
- **Reviewed:** [note 111](../../theory/111-a4-comparison-exits-resolution.md) round 1 at
  `48b7096a`, with the small fixes of `cecd2964`, and the note it rescopes,
  [note 109](../../theory/109-held-status-quo-resolution.md).
  - `48b7096a` is the defect fix (method (b) of note 103 R2, the step rederived). Its message says
    the editorial items of reviews 19 and 20 are in the rewritten text and that note 103 M14 should
    not count their children (note 103 R3, as review 20 E4 allowed).
  - `cecd2964` (note 105 round 12) changes note 111 in three places: "under note 105 R7 as §3
    extends it" in cases 3 and 7 and the mechanism, the residual's sentence on brief 5, and two
    items of §3.
- **Checked against:**
  - `docs/research-asks.md` A1 to A9 (A2's objective row and exit, A3's instances, A4's three
    exits and the property table's Q15, A5, A6); `procedure/ask.py`; every draft under
    `docs/ask-drafts/`;
  - CLAUDE.md rules 1, 2, 9 and 11 to 14; decisions 2026-11-26 "Research asks are constructed, not
    checked" and 2026-11-30 "A question a well-defined question can settle goes to the
    researchers", "Two independent reviewers read each review round of a theory note", and
    2026-11-26 "A lesson item allows three tries at each commit site";
  - notes 46 (R3), 68 (§§4, 5), 95, 102 (its A4), 103 (R2, R3), 104 (§§3 to 5), 105 (§3, R3, R4,
    R5, R7, R8 as of `cecd2964`) and 107 (R1);
  - `interfaces/src/engine/session.ts` (what `lesson-refusal-cap`'s landing place runs);
  - reviews 5 to 20 of note 105, finding by finding, on R6.
- **Method.** [`111-a4-comparison-exits-review-2-check.py`](111-a4-comparison-exits-review-2-check.py)
  (same directory; reads git objects only) prints every quote below and implements §2's cases 1 to
  7 on finite tables (families reduced to whether an unbounded part remains). It runs:
  - a table where the status quo is dominated by two candidates unseparated on one open fact (B1);
  - `pick-star-ports` from exactly the records the mechanism lists, and again with the one record
    it does not list (B2);
  - a two-reading table on which case 1's exit turns on its unstated quantifier, beside
    `regime-l-terminal-value`'s stored A4 (B3);
  - an excluded status quo at case 1 (B4).

  I ran §2 by hand on note 102's A4 and on each stored draft with an A4.

## Question

Does note 111's rule give the right exit on the stored cases and on the inputs its own rules
reach, does each case that ends with the status quo out say so and route it, and are note 105's
findings on R6 (reviews 5 to 20) resolved?

## Verdict

**Fail.** Four blocking findings, one with a live instance (B2: `pick-star-ports`, through the
mechanism) and one whose stored case is decided only by an unstated reading (B3:
`regime-l-terminal-value`). Four editorial items.

## Blocking findings (they change what the procedure does)

**B1. Case 7 holds, with no ask, a status quo dominated by exactly two candidates that are
unseparated on an open fact. An ask there is well defined: each determined answer lands a
candidate that is better than what runs, and "not determined" leaves the held state. The note's
reason for refusing it is the wrong one for this position, and review 8 F1's second half is still
open. No live instance.**
- **What the note says** (check item 1).
  - Case 6 builds an ask only with "S feasible and in one of them".
  - Case 7: "S out with no candidate or several. No ask is built: one cut selects between two
    classes only, and with S out the not-determined row has no act (A6)." Where S is out, S runs
    and note 109 takes the question.
  - The Why: "**An unseparated pair over an open fact** is what an ask is for", and case 7 holds
    "a choice among several candidates for replacing S, which is a choice among undominated
    options".
- **The position.** S = (0, 0), X1 = (2, 1), X2 = (1, 2) on two readings of one open fact P (false,
  true). X1 and X2 each dominate S; X1 is ahead where P is false and X2 where P is true, so they are
  unseparated on P. C(S) = {X1}, {X2}: case 7, held.
- **Why the reason does not hold here.**
  - "One cut selects between two classes only": there are exactly two. Under case 6's own logic,
    the cell holding "P false" selects X1 and the cell holding "P true" selects X2. Each is at
    least as good as S on every reading, so each determined answer improves on what runs.
  - "With S out the not-determined row has no act": the held state that case 7 itself produces
    is "S runs, out; note 109". That is an act, the same one. Mapping "not determined" to it
    adds no new D4: the answer leaves things where case 7 leaves them without the ask. So the ask
    is at least as good as holding at every reading and every answer, and better whenever the
    answer is determined (check item 1). By note 105 §3 item 2 ("Information is worth something
    only if some outcome changes the act"), it has value; refusing it is the dominated choice.
  - "A choice among undominated options" with no source: not in this position. Which of X1 and
    X2 to land is decided by P, a fact the inputs fix. That is not a criterion (note 109 §2 item
    3's "not determined" holds for candidates unseparated by no fact, not for these).
  - The note is not consistent with itself across inputs: the same table with the flip over a
    measured input meets case 5, which has no S condition, and is measured.
- **Against the governing route.** CLAUDE.md rule 2 and decision 2026-11-30 send "a decision or
  ambiguity that a well-defined question can clear up" to the researchers. Review 8 F1 named this
  exact gap ("whenever the status quo is dominated and the remaining choice turns on a fact, no ask
  is built") and, for a pass, asked either for the ask or to "state that a dominated status quo
  never reaches an ask, give that a source against rule 2's route". Case 3 now lands a single
  candidate, which covers 102's shape. With two candidates on a fact, the note neither builds the
  ask nor gives the source. Note 109 then routes the position by the first exit, as a choice of
  criterion, which it is not.
- **Live instance: none.** No stored draft has S out with two candidates (`pick-star-ports`: none;
  `pick-reading`, `lesson-refusal-cap` and 102's A4: one).
- **For a pass:** let case 6 also take "S out and C(S) is exactly the two classes", with the
  not-determined row stating that no setting lands and S runs, out (note 109), as case 7 would
  leave it; or give a source for refusing the ask against rule 2. Then narrow note 109 §2 item 3
  and §1's case list to candidates that no fact separates.

**B2. A4 records a family against an outside option in one direction only: whether the option
dominates the family's unbounded part, and how it stands against members of U. It never records
that a member of an unbounded part dominates an outside option. On `pick-star-ports` the tool,
computing from exactly the listed records, lands (H_D) by case 3 instead of the case 4 the note
states. Live instance: `pick-star-ports`.**
- **What the note says** (check item 2). "For each family and each option outside it, A4 records
  whether the option dominates every member of the unbounded part, and which members of U, if any,
  dominate the option or are dominated by it." The mechanism lists "each infinite family's
  argument, U, whether it is closed, and its records against outside options", and pairs only
  among "remaining options". The unbounded part is not an option in any pair.
- **The draft.** (O_L) is "Above (H_D), and rising strictly with L"; (H_D) is "below (O_L) for every
  L beyond its length". U of (O_L) is empty, so all of (O_L) is an unbounded part. (H), (H*r),
  (H*) and (H_D) are outside options.
- **What the tool computes.** Among the outside options the pairs are nested, so (H), (H*r) and
  (H*) are dominated, and (H_D) is dominated by nothing that any listed record names. So (H_D) is
  the one undominated class, and the unbounded part remains. Case 2 does not apply (an unbounded
  part remains). Case 3 does: S is dominated (by (H_D) among others), and C(S) = {(H_D)}. The tool
  lands (H_D), an option the family dominates (check item 2).
- **What the note says it gives.** "(O_L) has no undominated member …; S is … dominated, and C(S)
  is empty. Case 4". That needs (H_D) dropped, which needs the record the mechanism omits. With it
  added, the same computation gives case 4 (check item 2).
- **Review 20 B4** asked for exactly this record ("for each family and each outside option, which
  dominates the other (every member, some, or none)"). It is resolved for the family's own kinds
  (U, closed, unbounded part) and half-resolved for outside options.
- **For a pass:** record, for each family and each outside option, also whether some member of
  the family (in U or in the unbounded part) dominates the option, and say that the tool drops
  the option then. Rerun `pick-star-ports` and `pick-reading` from the records.

**B3. Case 1 does not say at which readings "every option's value is infinite" must hold. Round 1
made open facts readings, and a value that is infinite "unless" a fact holds is now infinite at some
readings only. The note's own case, `regime-l-terminal-value`, is classed from its stored
`finite: false` and not rerun under the new readings, which review 19 B1 asked for. Live
instance: `regime-l-terminal-value`, whose exit turns on that quantifier.**
- **What the note says** (check item 3). Case 1: "Every option's value is infinite at the
  operating point." A reading gives a value to "a fact the inputs fix that A4's recorded
  derivation leaves open: an underived proposition, or a quantity between bounds A4 computed". On
  the cases: `regime-l-terminal-value` takes case 1 because "its stored A4 says each bias is
  'minus infinity unless the planner is gain-optimal, and nothing shows either planner is'".
- **The toy.** X = (−∞, 5), Y = (−∞, 3) at readings "fact false", "fact true". Read "at some
  reading", case 1 fires: the first exit. Read "at every reading", it does not; X is equal at the
  first reading and ahead at the second, so X dominates and the second exit decides X (check item
  3). One table, two exits.
- **On the draft.** Whether each planner is gain-optimal on L2 is an underived proposition the
  inputs fix, and each gain lies between computed bounds. Where O0 is gain-optimal and O1 is not,
  O0 is ahead (gain g*, finite bias against minus infinity); the converse reading puts O1 ahead.
  Read "at every reading", case 1 does not fire, the pair is unseparated on open facts with S =
  O0 in one class, and case 6 builds an ask (or A6's exit stops it, which the stored derivation
  argues for the gain difference only). Read "at some reading", it is case 1. The stored exit is
  the first, and the note's result depends on a quantifier it does not state.
- **Review 19 B1's pass** had three items: readings for open facts (done), measured inputs measured
  (done, case 5), and "Check the result on `regime-l-terminal-value`'s A4 and on 102's restart
  pair". 102's restart pair is checked (A2's exit). This draft is not.
- **For a pass:** state case 1's quantifier over readings, give its reason (at a reading where a
  value is finite, can an answer that excludes the infinite readings separate the options?), and
  rerun `regime-l-terminal-value` under it.

**B4. Cases 1 and 5 can stop with the status quo out and no setting landed, and neither the
closing sentence nor note 109's scope names them. No live instance.**
- **What the note says** (check item 4): "Wherever a case ends with S out and no setting landed
  (cases 3 with tied members, 4 and 7), what replaces S is note 109's question, and the note that
  stops the construction says that S runs and why it is out." Note 109's **Governs:** line names
  the same three cases.
- **Case 1.** An excluded S, compared with nothing, with every remaining option infinite at the
  operating point: case 1 restarts at A1 with the objective as the decision, S runs and breaks its
  constraint, and nothing requires the stopping note to say so (check item 4). This is review 20
  B2's request ("in case 1, say what runs when the status quo is dominated or excluded") for the
  case that kept the number 1.
- **Case 5.** S out, two candidates unseparated over a measured input: S runs while the input is
  measured. That is transient and ends at the restart, so naming it is enough.
- **Live instance: none.** `regime-l-terminal-value`, the one case-1 draft, has S feasible and
  undominated.
- **For a pass:** name cases 1 and 5 in the closing sentence and in note 109's **Governs:** line
  and §1's list, or say why each cannot end with S out.

## Earlier rounds' findings (note 105 reviews 5 to 20, on R6)

- **Review 20.** B1 resolved: case 3 (switch) precedes case 4, and `pick-reading` narrows to the
  tied ordered class (wording: E2). B2 resolved for cases 3, 4 and 7, with note 109 widened to
  them and its stored instances listed; open for cases 1 and 5 (B4), and one listed instance is
  wrong (E1). B3 resolved: note 109 §3 routes by the first exit, says the held state can be
  permanent, and note 111 reads note 105 §3 item 2's "never chosen" as about choosing. B4 resolved
  for the family's own kinds (U, closed, frontier, unbounded part); open for outside options (B2).
  E1 to E3 resolved (no multi-instance example; the Why's trade-off reason; a traded-off row under
  a sourced order). E4 resolved by the commit message.
- **Review 19.** B1 resolved in the definitions (open facts are readings; measured inputs go to
  case 5, following note 107 R1); its check on `regime-l-terminal-value` is B3. B2 resolved: its
  family has U = {m} and an unbounded part, which takes case 4. E1 to E3 resolved. E4 resolved:
  note 109 no longer calls its question well defined, and its first position (S undominated) is
  outside it.
- **Reviews 17 and 18.** Pareto across rows (17 B1, 18 B1), the traded-off kind (17 B2), the
  excluded status quo (17 B3, 18 B2: C(S) is every undominated class), family kinds (17 B4, 18 B4)
  and instances (18 B3) are resolved. 17 E1 (102 stops at A2's exit, the restart pair again) and
  E2, and 18 E1 to E6, are resolved.
- **Reviews 15 and 16.** Contexts entered by each row's form and several rows (15 B1, 16 B2),
  the second exit beside an infinite family (15 B2: case 2 needs no unbounded part), the excluded
  status quo in the gloss (15 B3, 16 E3) and the exclusion example (15 E1, 16 E1) are resolved.
  Keeping a dominated status quo (15 B3, 16 B1) is resolved as review 20 B3's pass allowed: it is
  stated wherever it happens and routed to note 109, except cases 1 and 5 (B4). 16 B3 as 20 B4.
  15 E2, E3 and 16 E2, E4, E5 resolved.
- **Reviews 13 and 14.** Weak dominance (13 B1, 14 B1) and its computation (13 B2) are resolved:
  "dominates" is at least as good at every reading and ahead at one, and the artefact records it.
  Families (14 B2) resolved. 13 E1, E2, E5 and 14 E1 to E6 resolved; 13 E2 and 14 E3 (a learner
  range entered as readings) are in the residual, for readers.
- **Reviews 11 and 12.** The narrowing ask (11 B1, 12 F3) is struck: case 7 narrows by research
  only. A row waiting on a note in flight (12 F1) is gone. Note 68 (12 F2) is no longer called a
  reproduction; what runs there is E1. 11 E1 and 12 S1 resolved in the Why; 11 E2, 12 S2 (regret's
  option set) moot; 11 E5 resolved by §3's strikes.
- **Reviews 9 and 10.** The form of note 46 R3's minimax (9 F1, 10 F1): a learner range is not a
  reading and enters as note 46 R3 "and the note applying it state"; a form no row sources is an
  unsourced input, A2's exit by A2's own text. Three or more classes (9 F2, 10 F3) take case 7, no
  ask. The operating point (9 F3) is kept in the coordinates and case 1. The "no act chosen" row
  (10 F2) is gone. 9 S1 to S3 and 10 S1 to S4 resolved or moot.
- **Reviews 7 and 8.** The minimax-regret convention (7 F1, 8 F1 first half) is gone. 8 F1's
  second half (a dominated status quo whose remaining choice turns on a fact reaches no ask, with
  no source against rule 2) is open for two candidates (B1). Partial ties (8 F2) are merged into
  classes. 7 S1 to S3 and 8 S1 resolved.
- **Reviews 5 and 6.** The asymmetry between landing a beater and keeping S (5 F2, 6 F1) is
  resolved: case 3 lands the only candidate and every other position states that S runs. 5 S5 and
  6 S4 (the parenthesis, which status quo a restart carries) resolved: case 3 restarts with the
  landed member, case 4 with S running.

## Checked (holds)

- **The stored drafts under §2's text** (by hand, against each draft's A1 to A4):
  - note 102: A2's exit under note 105 R1 and R3; on its own A4, options 3 and 4 out, S
    dominated by option 2 alone ("both accept the same acts wherever S commits"), C(S) = {2}, case
    3, and the restart pair is A2's exit again;
  - `pick-set-or-ordered`: case 2 (the ordered pick);
  - `pick-fixed-ports`: case 2, (H): equal on `fidelity`, above every ordered option on `menus`;
  - `pick-star-ports`: case 4 by the rule's words (but see B2 for the tool);
  - `pick-reading`: the ordered options tie on `fidelity` and on the aggregate `evidence` (0.5),
    (O_L) is closed with one tied U, S is dominated, C(S) is the tied class: case 3, narrowed;
  - `lesson-refusal-cap`: S excluded by the `finite executions` constraint row, the finite options
    tie: case 3, narrowed (but see E1 on what runs);
  - `carrier-per-act`: one tied class with S in it: case 4;
  - `regime-l-terminal-value`: see B3;
  - `pick-mixed-signatures`, `carry-learning-cost`, `pick-star-size-bound`, `puzzle-set-standard`:
    A1 only, no A4.
- **No stored draft has more than one operating-point instance** (each A3 flags one).
- **Pair kinds.** At a reading the four outcomes (ahead, ahead, equal, traded off) are exhaustive;
  over readings "traded off at some reading" and "at every reading one at least as good" partition
  what dominance and ties leave. Unseparated pairs now name what flips them, and cases 5 and 6
  split on it.
- **Case 3 with one member.** Landing the only undominated dominator of S picks nothing among
  candidates; the toy of review 20 (S = (1, 0), D = (2, 1), E = (0, 3)) lands D and restarts at
  case 4 with D running, as "On the cases" says.
- **Families by U.** Reviews 19 B2's and 20 B4's families each get U and an unbounded part and
  take case 4.
- **§3's strikes** of A5's "three unknowns" and A6's "With several unknowns" follow from case 6's
  one unknown and note 105 R4's conjoined indicator.

## Editorial (no change to an act on a stored case)

- **E1. `lesson-refusal-cap`: S does not run.** "On the cases" says "S runs until then, failing the
  finiteness row", and note 109 §1 lists the draft with "In each, S runs today". The landing place
  runs three tries per commit site: `interfaces/src/engine/session.ts` has `REFUSED_PER_SITE = 2`,
  by decision 2026-11-26 "A lesson item allows three tries at each commit site", taken by note 68
  §5 at A4's second exit after a narrower declared range separated the options (check item 5).
  So a setting was landed, by a rerun with another input, not by a choice among tied members. The
  draft records the exit reached under the earlier range. Say so in "On the cases", and drop it
  from note 109's stored instances (two remain).
- **E2. A tied class is "landed".** The note defines landing as "a commit that changes what the
  landing places hold", then case 3 says "The class is landed" and, for tied members, "S runs until
  a member is landed". With tied members nothing in the landing places changes. Say "the decision
  is narrowed to the class (recorded as the second exit is)" for that branch.
- **E3. "Two undominated classes are traded off"** (case 4) beside "Exactly two" in cases 5 and 6.
  With three classes of which one pair is traded off, "some two" gives case 4 (the objective as the
  decision) and "exactly two" gives case 7 (a research note for sources). Both stop with a research
  note and no ask, but the decision researched differs. Say which.
- **E4. Case 5 when the project cannot measure the input.** "That input is measured where the
  project can measure it" leaves the other branch unstated (an input range sourced from outside
  the project, not about learners). Say where it goes (case 7's research note, or A2's exit).

## Handed on

None. Every finding is on the text of note 111 or note 109.
