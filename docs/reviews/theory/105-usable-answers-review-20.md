# Theory review 20 of note 105: what makes every answer to a research ask usable (round 10, reader B)

- **Reviewer:** thread "Review note 105 round 10 (reviewer B)", reader B of round 10 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 20: reader A of a round takes the first number of the pair, reader B the second.
- **Not read:** reader A's review of this round (review 19).
- **Reviewed:** [note 105](../../theory/105-usable-answers-resolution.md) round 10 at `eb466178`,
  and the note it opens, [note 109](../../theory/109-held-status-quo-resolution.md).
  - `8cd8e737` is the defect fix (method (b) of note 103 R2, the step rederived). It rewrites R6
    (readings and coordinates, the pair kinds with "traded off", three kinds of infinite family,
    cases 1 to 5 with case 5 "held"), R7's and R8's references to R6, the status line, and adds
    note 109 and its index row.
  - `eb466178` is the side commit (note 103 R3). It rewrites §6's R6 row and its "Mechanically"
    paragraph so that 102 stops at A2's exit.
- **Checked against:**
  - `docs/research-asks.md` A1 to A9 (A2's objective row and exit, A3's instances, A4's three
    exits, A5, A6); `procedure/ask.py`; every draft under `docs/ask-drafts/`;
  - `docs/workflow-correction.md` W1, W2, W6, W9, W10, W11;
  - CLAUDE.md rules 1, 2, 9 and 11 to 14 and its table "Find what governs your task"; decisions
    2026-11-26 "Research asks are constructed, not checked" and 2026-11-30 "A question a
    well-defined question can settle goes to the researchers";
  - notes 46 (R3), 68 (§5), 95 (§4), 103 (R2, R3) and 107 (R1);
  - the cases: note 102, its resolution and its row in `research-question-quality.md`; note 100
    reviews 10 to 16; note 101 review 1; note 104 (§§3 to 5) with its drafts and reviews;
  - reviews 1 to 18 of note 105, finding by finding.
- **Method.** [`105-usable-answers-review-20-check.py`](105-usable-answers-review-20-check.py)
  (same directory; reads git objects only) prints every quote below and does four computations:
  - It classifies a three-option table under round 10's pair kinds, and shows which case fires.
  - It reads the A2 row kinds and A4 values of the three stored drafts that take the first exit
    with the status quo out.
  - Over the 12,200 tables of review 18's count (X1 and X2 both dominate S and are unseparated),
    it counts how often two of Milnor's four criteria each pick a single, different member.
  - It checks a family with one undominated member that is not a best member.

  I ran round 10's R6 by hand on note 102 and on each stored draft with an A4.

## Question

Does round 10's R6 give the right exit on the stored cases and on the inputs its own rules reach,
and does note 109 give the held case a route to an act? Are the findings of reviews 17 and 18, and
through them reviews 1 to 16, resolved?

## Verdict

Not accepted.
- **B1** is blocking, with a **live instance**: `pick-reading`. Its new path (traded-off classes)
  has no live instance.
- **B2** is blocking, with **live instances**: `pick-star-ports`, `lesson-refusal-cap` and
  `pick-reading`. It changes no act on them; it changes what R6 and note 109 say runs, and
  note 109's claim that no stored draft is in its case.
- **B3** is blocking, with **no live instance**. It is the route that review 18 B2 asked for.
- **B4** is blocking, with **no live instance**.
- **E1 to E4** are editorial. None changes an act on a stored case.

The findings with no live instance are on inputs R6 itself quantifies over, so W1 counts them:
"An input the tool's own rules reach from a state ordinary use produces counts as ordinary use".

## Blocking findings

**B1. Case 1 comes before case 4. So a status quo that exactly one undominated class dominates is
not switched when that class has tied members, when an unbounded family remains, or (new in round
10) when two undominated classes are traded off. Case 4's own argument lands the class in each.
Live instance: `pick-reading`.**

- **What the round says** (check item 1). The cases are taken "the first case that applies".
  - Case 1 fires on "an unbounded family remains", on "two undominated classes are traded off",
    and on "one undominated class remains and it has several tied members".
  - Case 4 fires when "The status quo is feasible and dominated, and exactly one undominated class
    dominates it". It lands the class because "it is the only undominated class that is, so no
    choice among undominated options is made", and "A choice among tied members of the class is
    the first exit's".
- **The new path.** Take S = (1, 0), D = (2, 1) and E = (0, 3) on two coordinates (two contexts
  of a per-context row, or two objective rows), at one reading (check item 1).
  - D dominates S. D and E are traded off, and so are S and E.
  - Case 4's condition holds: S is feasible, and D is the only undominated class that dominates
    it. Every nonnegative weighting of the coordinates ranks D at least as high as S (0 of 10,000
    random weightings put S above D).
  - Case 1 fires first, so nothing is landed and S, dominated, keeps running while the objective
    is researched.
  - Under round 9 the same pair D, E was "unseparated", and round 9's case 4 landed D. So round 10
    reopens reviews 5 F2, 6 F1 and 15 B3 (keeping a dominated status quo) for a status quo that one
    class dominates, the case those reviews closed.
- **The live instance.** `pick-reading`'s objective rows are `fidelity` and `evidence` (check
  item 2), so S, which "Fails rule 7(a) at 1,142 + 435 steps", is dominated, not excluded (review
  16 E1). The ordered readings tie, so they are one undominated class, and it dominates S.
  - Case 4's condition holds, and its text says what to do with a tied class: land it, and send
    the choice within it to the first exit.
  - Case 1's "one undominated class remains and it has several tied members" fires first. "On the
    cases" gives only "the first exit".
  - Note 104 reached case 4's act by building a second draft, `pick-set-or-ordered`, whose second
    exit landed "an ordered pick". On `pick-reading` alone, R6 lands nothing.
- This is also review 18 E4's ask for the single-class case. Round 10 took it for two or more
  classes only.
- **For a pass:** apply case 4's switch before case 1, so that a status quo that exactly one
  undominated class dominates is switched first and the restart then meets case 1 with that class
  running. Say what runs after a class with tied members is landed (see B2). Rerun "On the cases"
  for `pick-reading`.

**B2. The first exit leaves a dominated or excluded status quo running, and neither R6 nor note
109 says so. Note 109 limits its question to case 5 and says no stored draft is in its case. Three
stored drafts take the first exit with the status quo out. Live instances: `pick-star-ports`,
`lesson-refusal-cap` and `pick-reading`.**

- **What the round says** (check item 2).
  - Case 5 says: "Until the decision is taken, the status quo keeps running … and the research
    note says so, naming it dominated or naming the constraint row it fails." Case 1 says nothing
    about what runs.
  - Note 109's question: "Which act should run while the decision is pending … when the act that
    runs now is dominated or breaks a sourced constraint and more than one undominated option is
    left?" Its status line: "No stored draft or sent ask is in the case. Governs: note 105 R6 case
    5 (held)". Its §4: "No stored draft or sent ask is in the case …, so the ask is built when
    note 105 is adopted".
- **The stored drafts.**
  - `pick-star-ports`: S is "Separated from every ordered option", which are all below some
    member of (O_L) on `menus`. S is dominated and no option is undominated: the first exit.
  - `lesson-refusal-cap`: S, "no bound", is "excluded by the finiteness constraint", and its three
    finite options tie. The act that runs breaks a sourced constraint, and more than one
    undominated option is left. That is note 109's question word for word, reached by case 1.
    Note 68 then chose among the tied options by minimax regret, which note 109 §1 cites ("for its
    own decision").
  - `pick-reading`: S is dominated by the tied ordered class (B1). The first exit.
- **Why this is blocking.** Reviews 15 B3, 16 B1 and 18 B2 asked that R6 not keep a dominated or
  excluded act without saying so and routing it. Round 10 does that for case 5 only. Case 1
  reaches the same state on stored work, and reviews 3 S5 ("The restart then keeps a status quo
  known to be beaten") and 5 S5 ("It does not say which status quo the restarted A1 carries")
  were never answered. Note 109's "no stored draft is in the case" is the stated reason its ask
  waits for note 105's adoption. It is true of case 5, and false of its own question.
- **What does not change.** R6 gives each of these drafts the exit it stores, and S runs in each
  until a decision is taken. The defect is in what the rule and note 109 say, and in note 109's
  scope.
- **For a pass:** in case 1, say what runs when the status quo is dominated or excluded, as case
  5 does, and name it in the research note. Either widen note 109's question and **Governs:**
  line to that position wherever R6 reaches it, with its stored instances, or say why the first
  exit's restart (the objective as the decision) settles it so that note 109 is not needed there.

**B3. Note 109's route when narrowing fails is an ask the construction cannot build. Note 105
§3 items 1 and 2 say the question it would send is not well defined, and A2 stops it for want of
a sourced objective. So the held case still has no route to an act, which review 18 B2 required.
No live instance.**

- **What note 109 says** (check item 3). "What is then needed is a rule for the act on no answer
  … That is a question about procedure only (CLAUDE.md rule 9), and a well-defined one: given
  options of which several dominate the running act and none is ranked by a source, which act
  should the no-answer row take? It goes to the outside researchers (CLAUDE.md rule 2), built by
  the construction note 105 amends".
- **Why the construction stops it.**
  - Note 105 §3 item 2: "among acts none of which is dominated, no criterion meets all the
    natural requirements at once …, so choosing one is a convention, which the project takes only
    from a source". The members of D(S) are such acts (note 109 §2 item 3).
  - The answer turns on which criterion is used. Over review 18's 12,200 tables, two of Milnor's
    four criteria each pick a single, different member of D(S) in 1,028 (check item 3).
  - So by note 105 §3 item 1 the question fails the clarity test. A clairvoyant who "knows every
    fact … but has no judgment" must ask which criterion. The researchers' answer is predictable:
    a convention is needed and no fact selects one. That is note 102's "not determined" again.
  - At A2, the ask needs "the objective, which is the binding one". No row ranks criteria for
    choosing among undominated acts. A2's exit says such a row "is itself a pending decision", to
    be settled by an open-question note or "by constructing an ask for it from A1", which meets the
    same missing row.
  - Under R6's own reasoning, the choice is also what round 10 sends to the first exit: what is
    open is how to weigh what the facts already fix, not a fact.
- **What follows.** When narrowing fails, the held decision keeps a dominated or excluded act
  running with no step that ends it. That is the state reviews 10 F2 ("no route to an act") and
  18 B2 ("'The rule is widened' is not a route") named. Note 109 records it but does not route it.
- **For a pass:** state in note 109 where the construction actually takes this question. That is
  A2's exit, with no sourced objective. Then say what can supply the source a convention needs
  under CLAUDE.md rules 1 and 2, or that none can, in which case the held state can be permanent:
  say so, and restate note 105 §3 item 2 and case 5 to match. Do not call the question
  well-defined while note 105 §3 says it is not.

**B4. "Frontier" is defined as "anything else", which includes families that do not have "two or
more members undominated". A4 also records no comparison between a family and an option outside
it. So the tool can count classes wrongly and cannot compute the unbounded-family drop. No live
instance.**

- **What the round says** (check item 4). A frontier is "(anything else: two or more members
  undominated within the family): it enters as at least two undominated classes". The mechanism
  lists "every pair of remaining options with its kind … and each infinite family's kind and
  argument", and "counts classes (a frontier as at least two)".
- **A family that is neither kind.** Over t in [0, 1], let G_t = (t, 0) on readings r1 and r2 for
  t < 1, and G_1 = (0, 1) (check item 4).
  - Each G_t with t < 1 is dominated by a later member. G_1 is undominated, but it is not at least
    as good as G_0.5, so it is not a best member. The family is not unbounded, because G_1 is
    undominated.
  - So it is a "frontier", although exactly one member is undominated. The rest is an unbounded
    chain that G_1 does not dominate, which is case 1's "an unbounded family remains".
  - The tool counts at least two classes. With an undominated status quo unseparated from both
    parts, that makes three or more classes, which is case 5, held. The chain's unattained
    supremum calls for the first exit.
- **A frontier with finitely many undominated members.** Counted as "at least two", it can never
  meet case 3's "Exactly two undominated classes", even when its undominated members are two.
- **Family against an outside option.** An unbounded family "is not dropped unless an option
  outside it dominates every member". Cases 4 and 5 count the classes that dominate S, and a
  frontier's classes are among them. Neither can be computed from A4's artefact as the mechanism
  lists it: a pair has two options, and a family has only its own kind and argument. Review 16 B3
  ("The tool cannot compute the first exit for an infinite family …") is answered only for the
  family's internal kind.
- **For a pass:**
  - Define the kinds by the family's undominated set U and the members no element of U dominates.
    U is one class: best member. U is empty: unbounded. U is finite: enter it as its members.
    U is infinite: frontier. Any member that no element of U dominates is an unbounded part,
    which takes case 1.
  - Let A4 record, for each family and each outside option, which dominates the other (every
    member, some, or none), and say how the tool reads that for the drop and for cases 4 and 5.

## Earlier rounds' findings

- **Review 17 (round 9, reader A).**
  - B1 is resolved. "At least as good on every coordinate", with a sourced order as an
    alternative, is Pareto. Under it, `pick-fixed-ports` takes the second exit, deciding (H), and
    `pick-star-ports` takes the first.
  - B2 is resolved by the "traded off" kind. See E2 for the "Why"'s reason.
  - B3 is resolved. An excluded status quo is "compared with nothing", case 4 is for a feasible
    status quo only, and case 5 names an excluded one. Case 1's silence on it is B2 here.
  - B4 is resolved for best-member and unbounded families. The definition of a frontier, and
    families against outside options, are B4 here.
  - E1 is resolved by the side commit. §6's R6 row and "Mechanically" now stop 102 at A2's exit,
    and say the restart's pair is A2's exit again. E2 is resolved: "conventions for that act (…)".
- **Review 18 (round 9, reader B).**
  - B1 is resolved (as 17 B1).
  - B2: the statement half is resolved for case 5. The route half is B3 here, and the first exit
    is B2 here.
  - B3 is resolved in rule. Instances are coordinates unless an input row aggregates them, and
    brief 5 checks it. Its premise, three operating-point instances in `regime-l-terminal-value`,
    was wrong, and round 10 repeats it (E1).
  - B4: as 17 B4.
  - E1 to E3, E5 and E6 are resolved. `pick-reading`'s reason is now the tie. Brief 5 names each
    row's form and the combination. Case 4 says "the only undominated class". The first exit's
    gloss says "no option is best under every criterion". Case 4 records its derivation and saves
    its draft, and R7 lists the switch and held cases. E4 is resolved for two or more classes; the
    single-class case is B1 here.
- **Reviews 15 and 16** stay resolved as reviews 17 and 18 recorded, except as follows:
  - 15 B3 and 16 B1 (keeping a dominated status quo) are reopened through case 1 (B1, B2).
  - 16 B3's tool computation is B4 here.
- **Reviews 3 S5 and 5 S5** (the first exit's restart keeps a beaten status quo; which status quo
  the restart carries) are open through every round since. They are B2 here.
- **Reviews 5 F2, 6 F1 and 10 F2** are closed for case 4 with two or more classes. They stay open
  through case 1 (B1, B2) and through case 5's route (B3).
- **Review 12 F1** (no ask waits on a note in flight) holds. Case 5 builds no ask, and note 109
  §2 item 5 says so.
- **Reviews 7 S3 and 13 B1** (strict against weak dominance, and how "better" reads across
  contexts) are resolved by "At one reading" and the weak "dominates".
- **Reviews 9 F2, 10 F3, 11 B1 and 12 F3** (more than two classes) hold: case 5 builds no ask.
- **Reviews 1 to 14 otherwise** stay resolved, as reviews 15 to 18 recorded. Round 10 touched none
  of R1 to R5 or §§1 to 4. R7 and R8 changed only in their references to R6's cases.

## Checked (holds)

- **102 under round 10.** R3 stops it at A2's exit ("act" has two readings). On the author's A4
  alone: options 3 and 4 are out, and S is dominated by option 2 alone. Options 1 and 2 are
  unseparated through the two readings, which is A2's exit, not a coordinate trade-off, so case 1
  does not fire. Case 4 lands option 2, and the restart's pair is A2's exit again. §6's row and
  "Mechanically" say the same. D4 cannot occur.
- **The stored drafts under round 10.**
  - `pick-set-or-ordered`: the second exit.
  - `pick-fixed-ports`: the second exit, (H). It is above each ordered option on `menus` and equal
    on `fidelity`.
  - `pick-star-ports`: the first exit, (O_L) unbounded.
  - `pick-reading`: the first exit by the tied class (but see B1).
  - `carrier-per-act`: the first exit, by a tie. `regime-l-terminal-value`: the first exit, infinite.
  - `lesson-refusal-cap`: status quo excluded, the rest tied, the first exit (see B2).
- **Pair kinds.** At each reading, X is ahead, Y is ahead, they are equal, or they are traded off.
  "Traded off at some reading" and "at every reading one is at least as good" partition what is
  left after dominance and ties, so the four kinds are exclusive and exhaustive.
- **Case 4's switch** (for a single-member class) picks nothing among undominated options, as
  review 17 showed for round 9. The argument is unchanged under coordinates: any criterion that is
  monotone in the coordinates and in the readings ranks the dominator at least as high.
- **Note 109 §2 items 1 to 5** follow from note 105 §3 item 2 and review 18's count. Its index row
  was written with the note.
- **Method.** Note 103 R2's alternation holds: round 9 used (a) and round 10 uses (b).

## Editorial (no change to an act on a stored case)

- **E1. R6's example of several operating-point instances is false.** "each operating-point
  instance A3 names (`regime-l-terminal-value`'s L1, L2 and L3)". That draft's A3 marks L1 as the
  simplest instance, L2 as the operating point, and L3 as neither (check item 5). No stored draft
  has more than one operating-point instance. The rule stands, since A3 allows several. Drop the
  example or say that no stored draft has the case.
- **E2. The "Why" overstates what an answer cannot do for a traded-off pair.** "a traded-off pair
  stays traded off at the readings where it is, so no answer decides it". A pair traded off at
  one reading and ranked at the others is decided by an answer that excludes that reading. The
  first exit is still right, because the cell where that reading holds would select no option
  (A6). Give that as the reason.
- **E3. A sourced order with a per-context row.** "rows are compared in that order instead, each
  tie passing to the next row". It does not say what happens when a row stated per context is
  traded off across its contexts: pass to the next row, or the pair is traded off. No stored draft
  has a sourced order over a per-context row (`pick-reading`'s `evidence` is an aggregate).
- **E4. Note 103 R3's two commits.** The side commit says "Review 17 E2 and review 18 E1-E6 are
  carried in R6's rederivation", so seven side items are in the defect commit. R3 separates them
  "to keep M14's counts of children per defect fix free of side fixes' children". Under method (b),
  rederiving a step rewrites the text those items sit in. Either say in the defect commit that
  M14 should not count those children, or carry the items as a separate commit after the
  rederivation.

## Handed on

None. Every finding is on the text of note 105 or note 109.
