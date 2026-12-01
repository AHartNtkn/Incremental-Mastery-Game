# Theory review 18 of note 111: A4's comparison of options and its exits (round 9, reader B)

- **Reviewer:** thread "Review note 111 round 9 (reviewer B)", reader B of round 9 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 18: reader A of a round takes the first number of the pair, reader B the second.
- **Not read:** reader A's review of this round (review 17).
- **Reviewed:** [note 111](../../theory/111-a4-comparison-exits-resolution.md) and
  [note 109](../../theory/109-held-status-quo-resolution.md) at `448f944a`: round 9's defect commit
  `30e37e22` (method (b) of note 103 R2) and its side commit `448f944a` (note 103 R3).
- **Checked against:**
  - `docs/research-asks.md` A4 to A8 and their 2026-11-30 banners; `procedure/ask.py` (docstring,
    A4 to A7, `render`, `next`), `procedure/check_ask.py`, `procedure/tests/test_ask.py`; every
    draft under `docs/ask-drafts/` at `448f944a`;
  - CLAUDE.md rules 2, 9, 11 to 14; `docs/workflow-correction.md`'s procedure;
  - notes 103 (R2, R3), 104 (adopted: §5), 105 (adopted: §3 items 1 to 3, R3, R4 with its rule,
    mechanism and residual, R5 (c), (d) and its mechanism, R6, R7, R8 brief 5), 107 (R1), 110 (its
    drafts) and the decision adopting note 105 ("Research asks meet note 105's usability rules
    (R1-R5, R7, R8)");
  - reviews 15 (`b3ef10b`) and 16 (`59a47e1`) in full, finding by finding, and every table of
    reviews 5 to 16.
- **Method.** [`111-a4-comparison-exits-review-18-check.py`](111-a4-comparison-exits-review-18-check.py)
  (same directory; reads git objects only for its quotes; about 30 seconds) implements round 9
  from its text alone, not from an earlier reviewer's or the author's code: readings (f, m) with
  per-reading feasibility; the leaf (admissible options, undominated classes, S's status, C(S), and
  the three held kinds as written, reporting a held leaf that fits none); plans as trees of the
  leaf, every ask that splits the fact values into two nonempty cells, and a measurement into every
  interval; outcomes compared reading by reading with round 9's "one that meets every row is ahead
  of one that fails a row there, and two that fail are equal"; dominated outcomes dropped set by
  set, equal ones merged, fewest steps kept; cases 1 to 7 in order. It reruns every table of
  reviews 5 to 16, searches five random spaces (70,000 positions: two or three fact values, one or
  two input values measurable or not, three to five options, one or two coordinates, values 0 to 2,
  with and without per-reading exclusions), checks every node of each chosen case-4 or case-5 plan
  against the rule run on that node's set, and runs a variant that compares failing acts by value.
  No infinite family is modelled; the family examples and the stored drafts I worked by hand.

## Question

Does round 9 resolve reviews 15 and 16? Is the plan rule well-defined and finite (plans with
follow-ups could recurse without end)? Is the plan comparison derived from brief 5 rather than
chosen? Is it consistent with R4's one-unknown ask? Is case 6's "several best plans" right where
those plans are tied? Rerun every table of reviews 5 to 16, search for counterexamples, and read
both notes fresh.

## Verdict

**Fail.** Four blocking findings and five editorial items. One editorial item has a live instance
(E4: the stored draft `undo-lessons-tests`, which "On the cases" omits, computes to case 3 rather
than its stored first exit); no blocking finding changes an act on a stored draft.

Round 9 resolves what reviews 15 and 16 asked. Holding is one plan among others, and follow-ups
carry what earlier rounds held. Regions are computed from breakpoints, and measurements are steps.
Admissibility replaces "holds against", and §3 lists the text and tool pieces and the rule-14
route. Every table of reviews 5 to 16 that the note names reruns to the case it states, except
review 16's B3 table (E3, same act). The principle holds where it applies: every node of every
chosen plan has the outcome the rule gives on that node's set run alone (0 of 10,820 nodes differ).

The four blocking findings are new:
- **B1.** Case 3's no-step landing takes in holding, so every held position reads as case 3 with
  X = S, landing an excluded S where S is out.
- **B2.** The three held kinds do not cover every held leaf, and where they apply they can route by
  the coarse set rather than by what is missing.
- **B3.** Plans and options are compared differently at a reading where nothing is feasible.
- **B4.** Case 5's plan does not determine A5's artefact: neither which ask is sent first when
  equal plans differ, nor what R5 (c) and (d) read when a cell's row is a follow-up.

## Answers to the brief's four questions

1. **Well-defined and finite?** Finite, once an ask is required to split its set (E1). Every
   nontrivial ask or measurement narrows the set, so a branch has at most (fact values − 1) asks
   and one measurement, and the reachable sets are finite. Round 9's pruning claim, that a
   dominated sub-plan is never part of an undominated plan, is valid, because substituting the
   dominating sub-plan dominates the parent. Well-defined: no. Holding and landing S tie as zero-step plans of
   one class with different cases (B1). Some held positions fit no case (B2 (a)). The first ask is
   not fixed among equal plans (B4 (a)). The construction around the plans has two unbounded loops
   (E2).
2. **Derived from brief 5?** The dominance over plans is. A plan is an act whose consequence at
   each reading is the option it ends with, so note 105 §3 item 2's "never chosen" applies to plans
   as to options (a value-of-information tree, §3's own framing). The order among equal outcomes
   (no step, then fewest steps, then a measurement first) changes no act, and CLAUDE.md rule 2
   sources the measurement's place. One clause is not derived: "two that fail are equal". Brief 5
   compares at points by objective values and has no such clause, and the option comparison it
   sits beside compares the same acts by value (B3).
3. **Consistent with R4's one unknown?** Yes for R4 itself. Each ask has one unknown, a
   proposition or a cut with R4's generated cells and "not determined", and a follow-up is a
   separate ask. The cut at a breakpoint whose equality point is its own region leaves "which side
   holds the cut" to the author, as R4 does. "Any proposition" is wider than R4's example ("several
   facts about one setting … conjoins them") but R4 does not restrict P. Not consistent: R5 (c) and
   (d), which read from an ask the components its cells decide, have no value when a cell's row is
   a follow-up or a measurement (B4 (b)).
4. **Case 6's "several best plans" where tied?** Right as far as it goes. Equal outcomes are merged
   into one class before classes are counted, so case 6's last branch never holds tied plans. But
   two things follow from the merge, and the note says neither. Within the one class, equal
   fewest-step plans can begin with different asks, and the rule does not choose among them (B4
   (a)). And plan classes that differ only across an input the project cannot measure go to case
   6's objective restart, where the same position among options is case 7's (B2 (c)).

## Blocking findings

**B1. Case 3's no-step landing takes in holding, so the cases give two exits on every held
position, and with S out case 3 lands an excluded or dominated S. A plan's outcome is "S where it
holds", and "landing an option everywhere counts as a plan with no step when its outcome is the
class's". Landing S everywhere then has the outcome of every held class and no step, as the held
leaf does; nothing breaks that tie, and case 3 comes before cases 6 and 7. No live instance (no
stored A4 has an open fact or a ranging input).**

- **What round 9 says** (check item 5).
  - Plans: "A plan's **outcome** is the act it ends with at each reading, S where it holds."
  - "Where one class remains, a plan of it with the fewest steps is taken (landing an option
    everywhere counts as a plan with no step when its outcome is the class's, as when every branch
    of a plan of the class ends with that option), and among those, one that begins with a
    measurement before one that begins with an ask".
  - Case 3: "its plan lands an option X with no step: … or every branch of a plan of the class ends
    with X, so that landing X everywhere has the class's outcome (X is then admissible over all
    readings, being so on each branch). … When X is S, S is kept, as the second exit records."
- **The tie.** When the one class is held everywhere (case 6's first branch, case 7), landing S has
  that outcome with no step. Holding and landing S are then two zero-step plans of the class, and
  the measurement-first rule does not separate them. Taking the landing gives case 3. With S in,
  "S is kept, as the second exit records", where case 6 restarts on the objective and case 7 holds
  with a research note. With S out, case 3 lands an excluded or dominated S. That contradicts its
  own "X is then admissible over all readings", "What runs" ("A4 never chooses S when S is out"),
  and note 109's scope.
- **"When X is S" has no other source.** If each branch's leaf is the act S, S is best on each
  branch. Every other option is then dominated by S on each branch, or out there, so S is the
  root's one undominated admissible class with one member, and the root is case 2, not case 3. Case
  3's X = S therefore arises only from the tie with holding.
- **Counts** (check item 1). Every held root in the five spaces has this tie (296; 1,530; 1,581;
  515; 2,522 positions), and in 1,459 of them S is not admissible, so the literal case 3 lands an
  excluded S. Named tables: review 11's V1, review 12's B1 table, note 105 review 20's restart,
  review 9's N2 with S excluded (S excluded) and N1 unmeasured.
- **For a pass:** let a no-step landing count only where every branch of a plan of the class ends
  with a landed act X, never with holding, and strike "When X is S, S is kept".

**B2. The held kinds are not exhaustive, and where they apply they can name the wrong route. A held
leaf is objective, input or infeasible, and cases 6 and 7 (and the routes of case 5's held rows)
are read from that kind at the set's own grain, or, for several plan classes, sent to case 6
whatever separates them. (a) Some held leaves fit no kind, and the root then fits no case. (b) Case
7 applies with an input the project can measure, while what a measurement would show is an
objective trade-off. (c) Plan classes that differ only across an unmeasurable input go to case 6's
objective restart. No live instance.**

- **What round 9 says** (check item 5).
  - Leaves: "**Input**: the remaining classes (or candidates), no two traded off at a reading, are
    unseparated across readings that differ only in a measured input. **Infeasible**: no option
    meets the rows at any reading of the set."
  - Case 7: "the remaining options differ only across a measured input that the project cannot
    measure, or that a measurement left in range"; Why: "**Case 7** holds only an input the project
    cannot measure".
  - Case 6: "For several classes of plans, each class is ahead of another at some reading … so a
    weighting of the readings prefers each and none is sourced; the choice among the plans is the
    decision restarted"; "Cases 1 to 7 are taken in order; the first whose condition holds
    applies."
- **(a) No kind, no case** (check item 4).
  - *Gap A.* One fact value, an unmeasurable input m0, m1. S = 0, 0 and X = 1, 1 on one
    coordinate. S fails a row at m0 and X fails one at m1. No option is admissible (each fails
    where the other meets), so there are no remaining classes or candidates. Something is feasible
    at each reading, so the leaf is not infeasible, and it is not objective. Holding is the only
    plan. Cases 1 to 5 do not apply, case 6 needs the objective kind, and case 7 the input kind.
    With m measurable the same table is case 4 (X at m0, S at m1).
  - *Gap B.* Fact values f0, f1, m0 and m1 unmeasurable, one coordinate, readings in the order
    (f0, m0), (f0, m1), (f1, m0), (f1, m1): S = 2, 0, 0, 0; A = 0, 1, 1, 1; B = 0, 0, 0, 2. Asking
    f leaves an input hold on each cell, so holding is the one class. At the root, S and B flip only
    between (f0, m0) and (f1, m1), readings that differ in the fact as well as the input. Read as
    written, the leaf is not of the input kind, and no case applies.
  - Searches: 833 roots fit no case (16 + 59; 65 + 158; 2; 533 in spaces 2 to 5), and 26 held rows
    of chosen case-5 plans have no kind, so no route (check item 2).
- **(b) Case 7 with a measurable input** (check item 4). One fact value, m0 and m1 measurable, two
  coordinates: S = (2, 2), (1, 1); A = (1, 1), (3, 2); B = (9, 9), (2, 3), with B failing a row at
  m0. At the root, B is not admissible, and S and A flip across m: input kind, holding. Measuring
  gives S at m0 (case 2) and holding at m1, where A and B both dominate S and are traded off (an
  objective leaf, note 109's position). That outcome equals holding, so the fewest-step plan holds
  and the case is 7, which says the input cannot be measured and sends the research note to look
  for a measurement. Here the measurement exists, and what it would show is case 6 at m1. 12
  positions in space 4.
- **(c) Several classes across an unmeasurable input.** Fact values f0, f1, m0 and m1 unmeasurable,
  one coordinate: S = 1, 1, 0, 1; A = 2, 1, 1, 1; B = 0, 2, 2, 2, with S and A failing a row at
  (f1, m1). Two classes remain: landing B, and asking f to land A at f0 and B at f1. They differ
  only at f0, where A is ahead at m0 and B at m1. The weighting case 6 asks for is over the values
  of an input the project cannot measure, which is case 7's situation for options ("look for a
  measurement, or a source that excludes or separates the options"). The objective is not what is
  missing. In space 3, 593 of the 629 several-class positions flip within one fact value.
- **For a pass:** class a held position by what its plans leave missing, not by the coarse set's
  own kinds. For example, it is input where every held leaf the finest plan reaches is input or
  differs only across an unmeasurable input, and objective where one is objective. State it so the
  kinds cover every held leaf (gap A's "no admissible option, something feasible at each reading"
  included), and send several plan classes that differ only across an unmeasurable input to case 7's
  route. Rerun gap A, gap B and the two examples.

**B3. Plans and options compare the same acts differently where nothing is feasible. Options
admissible on a set are compared by value at every reading, including one where every option fails
a row. Plans are compared with "two that fail are equal". So a leaf can land B over S on a set
because of B's value at such a reading, while a plan that lands B there is equal to one that keeps
S. "Outcomes are compared reading by reading as options are" is then false, and the clause is not
brief 5's. No live instance.**

- **What round 9 says** (check item 5): Exclusions: "an option is **admissible** when at each
  reading it meets every row or no option does"; "When acts are compared at a reading (plans,
  below), one that meets every row is ahead of one that fails a row there, and two that fail are
  equal, by the same bound"; Plans: "Outcomes are compared reading by reading as options are
  ("Pair kinds", "At one point"): this is note 105 R8 brief 5's dominance, taken over plans."
- **Example** (check item 3). Fact values f0, f1, f2, one coordinate: S = 1, 0, 1; A = 1, 2, 0;
  B = 2, 1, 1; D = 1, 2, 1. Nothing is feasible at f0; only S at f1; S, B and D at f2. At the root
  only S is admissible: case 2, S. On {f0, f2} alone, B dominates S and D by its value at f0 (2
  against 1), so the leaf there lands B. The rule run on that set gives case 2, B. The plan that
  asks {f0, f2} against f1 has the outcome B, B at f0 and f2, which the plan comparison scores equal
  to S, S there (equal at f2, "two that fail are equal" at f0). It merges with landing S. The same
  two acts on the same readings are ranked differently by the two comparisons the note says are
  one.
- **Counts.** Comparing failing acts by value, as options are compared, changes the case in 47 of
  20,000 random positions with frequent exclusions (2 to 5 in 19, 5 to 6 in 15, 2 to 6 in 5, others
  in 8).
- **Against brief 5.** Brief 5's test is taken at points by objective values (note 105 R8: "X is at
  least as good at every context of every objective row"). The "meets ahead of fails" half follows
  from "What runs"' bound. Between two acts that both fail at a reading where nothing can be
  feasible, that bound says nothing, so "equal" is a choice.
- **For a pass:** use one comparison for both. Either compare failing acts by value, as admissible
  options already are, or compare admissible options as equal at a reading where every option
  fails, and say which follows from the bound.

**B4. Case 5's plan does not determine A5's artefact, though §3 has the tool generate it. (a) Where
the one class has several fewest-step plans that begin with different asks, nothing says which ask
is sent: in 7,007 of 13,597 case-5 positions in the first space, and in review 6's B2, review 13's
"asks traded off" and review 15's case-7 example (three each). (b) R5 (c) and (d), as §3 amends
them, read the components "the two cells' rows differ on", but a row that is a follow-up ask or a
measurement sets no component. No live instance (no stored draft reaches A5).**

- **What round 9 says** (check item 5).
  - Plans: "a plan of it with the fewest steps is taken"; case 5: "Go on to A5 with that ask's
    unknown, whose cells are its branches. Each cell's row is its branch's root: an act (landed);
    holding …; a measurement (taken, then that cell restarts); or a follow-up ask".
  - Mechanism: "The tool computes … the plan taken and the case." §3: "A5's unknown (its
    proposition or cut, its cells, the cut's derivation from its breakpoint) is generated from case
    5's plan, not written by the author"; "R5 (c)'s 'The two options it compares differ on exactly
    those components' becomes 'The two cells' rows differ on exactly those components'".
  - `ask.py` A5 computes `differ` from the setting of the two compared options and requires
    `decides` to equal it, and `on` to cover the scope of `decides` (R5 (c), (d)). §3 replaces
    the pair but gives `decides` no source for a follow-up row.
- **(a) Which ask.** Review 15's case-7 example (S = 0, 0, 1; B = 0, 1, 0; D = 1, 0, 0): asking f0,
  f1 or f2 first, each followed by one follow-up, gives the same outcome in two steps. They are
  three different unknowns with different rows ("f0: land D; otherwise follow up" against "f2: keep
  S; otherwise follow up"). The note's "this order changes no act" is true. But which question goes
  to the researchers is either a value the procedure determines (CLAUDE.md rule 12, computed by one
  function) or a chosen input. The note says the first and gives no rule. For a cut the R4 side
  choice already leaves this to the author.
- **(b) What it decides.** Review 15's case-7 example asked f0 first has the rows "land D" and
  "follow up" (on f1 against f2, landing B or keeping S); a root ask with a follow-up on each cell
  has no landed act in either row. "The two cells' rows differ on exactly those components" has no value for a
  follow-up row, and `on` (R5 (d)) must cover the scope of what the ask decides.
- **For a pass:** (a) give the tool a stated order among equal fewest-step first asks, or declare
  the choice the author's chosen input and say readers do not check it. (b) Define what an ask
  decides from its plan, for example the components on which the acts reachable under its two
  cells differ, over the whole subtree. Amend R5 (c), (d), the R5 mechanism sentence ("an unknown
  whose pair differs on a component it does not name or agrees on one it names") and `ask.py`'s
  `decides` and `on` checks to match.

## Earlier findings (reviews 15 and 16), one by one

| Finding | Status in round 9 | Live? |
|---|---|---|
| r15 B1, r16 B2: holding where an ask with a held cell, or follow-ups, do better | Resolved: holding is a plan; r15's B1 example is case 5 (hold f0, E f1); r15's case-7 example case 5 (D, B, S); r6 B2 case 5 (A, B, D), also with S feasible; r13's "asks traded off" case 5 (D, B, A); every chosen plan's node equals the rule on its set (0 of 10,820). The routes of what is held are B2 | no |
| r15 B2, r16 B1 (regions for a quantity) | Resolved: regions from conditions and breakpoints; r15's S = 1.5, A = q is case 5 (S below, A above), the equality point on the side the author names (R4) | no |
| r15 B3, r16 B1 (case 4 and families per input value) | Resolved in form: a measurement is a step over the input's intervals and family records are stated on every reachable set. By hand, r15's T2 is case 4 (X at m0, held at m1) and T1 case 6 | no |
| r16 B3 (a region where nothing is feasible blocks a landing) | Resolved by admissibility; the table lands X, by case 2 rather than the case 3 the note states (E3) | no |
| r16 B4 (note 109's body and traded-off asks) | Resolved: note 109's scope is S out again; the choice among plans is case 6's (but see B2 (c)) | no |
| r15 B4, r16 B5 (§3 and the tool) | Resolved: §3 lists R4's mechanism, residual and rule, R5 (c), R6, R7, R8 brief 5's tail, research-asks A4 to A6 and A8, rule 11's bullets, `ask.py` A4/A5/A6/`render`/`next`, `check_ask.py`, `test_ask.py`, the Licenses line, `bless` and a tool review by another thread. B4 (b) and E5 are what remains | no |
| r15 E1, r16 E1 (a commit hash that does not exist) | Round 9's bodies cite no hash; `6d87bb7c`'s body cannot change | — |
| r15 E2, r16 E5 (`real-box-certificates-6`) | Resolved in `448f944a` (5 to 8); but see E4 | — |
| r15 E3, r16 E3 (R8 brief 5's tail and other fragments) | Resolved for note 105 R4 and R8; `research-asks.md` A8's tail remains (E5) | — |
| r15 E4 (family sets) | Resolved: "every set of regions a plan can reach" | — |
| r15 E5 (note 109's body) | Resolved with r16 B4 | — |
| r15 E6, r16 E2 (case 4's self-reference) | Resolved: case 4 now reads the chosen plan | — |
| r16 E4 (case 5's same-act branch) | Resolved: both cells landing X is case 3's "every branch" | — |

## Checked (holds)

- **Tables of reviews 5 to 16 under round 9** (check item 0). As the note states:
  - r5 2a case 5 (D, B); r7 T2 case 5 (hold f0, B f1); r8 2b case 5 (D, B);
  - r9 N1 case 4 measurable, case 7 not; r9 N2 case 5 (A, B), and case 6 with S excluded;
  - r10 U1 and U2 case 5 (S, B); r10's correlated table case 4 (B at x0, A at x1);
  - note 105 r20 case 3 (D), restart case 6;
  - r11 V1 case 6; r11 X1 case 5 (hold f0, B f1); r11 W1 case 5 ({f0, f1} against f2); r11 B2
    case 5; r12 B1 (S in) case 6; r12 W1 to W3 case 5;
  - r13 B1 example case 5 (D, S); r13 "asks traded off" case 5 with a follow-up; r13 B3 (both) and
    B6 case 5; r14 Q1 case 5 (A, B); r14 B4 case 5;
  - r15 B1 example case 5 (hold, E); r15 case-7 example case 5 (D, B, S); r15 B2 case 5;
  - r6 B2 (S excluded) case 5 (A, B, D).

  Not named in the note: r5 2b, r7 T1 and r8 2a case 5 (A, B); r6 B1's restart case 6; r6 B3
  case 1; r13 E2 case 5 (Z, W) directly, since asking beats landing X first; r15's case-7
  second-branch example case 5 (A, held). Differs: r16 B3 (E3).
- **Time consistency** (check item 2). Every node of each chosen case-4 or case-5 plan (10,820 nodes
  over 6,000 positions) has the outcome the rule gives when run on that node's set alone. So
  "Each row is exactly what the rule gives with that answer known in advance" holds. When one class
  remains at the root, each set its plan reaches has one class too: a second, unseparated class on
  a branch would give a second undominated class at the root.
- **Case 5 with S in beats holding**, by construction (holding is a plan of the comparison).
- **Disjointness.** Cases are taken in order, so at most one applies. Coverage fails only as B2 (a)
  says.
- **Stored drafts** (by hand). As round 9 states for note 102, `pick-set-or-ordered`,
  `pick-fixed-ports`, `pick-star-ports` (case 6, S out on a part, note 109), `pick-reading` (form
  refusal), `lesson-refusal-cap`, `regime-l-terminal-value` (case 2, O1), `carrier-per-act` (case 6,
  tied) and `real-box-certificates-3` to `-8`. `undo-guide` (S = U0 excluded; U3 above U1 and every
  U2; U4 excluded) is case 2, U3, as stored. `undo-lessons-tests` is E4.
- **§3 against the texts it amends.** Every quoted span exists at `448f944a`: research-asks A4's
  banner clause, A5's first bullet, "The unknown names … differ on exactly those" and A6's "Each of
  the first two maps …"; note 105 R4's rule span, mechanism trigger and clause, and residual
  sentence; R5 (c); R6's sentence; R7's entry; R8 brief 5's tail; the adopting decision's R4
  sentence; CLAUDE.md rule 11's two bullets; `test_ask.py`'s "more than one unseparated comparison:
  A5's exit, saved".
- **Note 103.** Round 8 was (a), round 9 is (b) (R2). The defect and side fixes are separate
  commits (R3), and the side commit carries only r15 E2 and r16 E5.
- **Note 109.** Its scope, question paragraph and §2 item 5 agree with round 9's case list. Its
  item 5's "the restart switches nothing (note 111 case 3 needs S out)" holds: with S undominated
  and admissible, no branch's leaf can be an act other than S without that act dominating S.

## Editorial

- **E1. Trivial asks and measurements.** "A proposition over the open facts (any proposition …)
  with one branch for each cell" admits a proposition true on every region of the set, and a
  measurement of an input already in one interval. Each has a branch with no readings, and can
  repeat without end, so the plan set is infinite. The fewest-steps rule never takes one, but say
  that an ask's two cells are nonempty unions of the set's regions, and a measurement has more than
  one interval on its set. With that, every plan is finite (answer 1 above).
- **E2. Two loops outside the plan.** Case 5: with S out, "the not-determined row … leads to a
  follow-up ask on the same fact", with no bound when the answer keeps coming back "not
  determined". Case 7's "or that a measurement left in range" is reached only if the artefact then
  marks the input unmeasurable; otherwise case 4 fires again on the same plan. State both.
- **E3. "On the cases": review 16's B3 table is case 2, not case 3.** X is the one undominated
  admissible class with one member (S fails at f0 where X meets), which is case 2's condition. The
  act is the same, but case 2 decides and case 3 lands and restarts.
- **E4. "On the cases" omits `undo-guide` and `undo-lessons-tests`** (committed in `5e2c1447`
  before round 9, each with an A4). `undo-guide` is case 2, U3, as stored. `undo-lessons-tests` has
  S = U0, which "finite executions" excludes, and U4 is excluded too. U1, every finite-u member of
  U2, and U3 tie on the minimax objective: one tied class. With S out and C(S) one class, the leaf
  lands one member: case 3, then case 6's tied branch on the restart. That is not the stored first
  exit, which leaves the excluded U0 running. §3's "No stored draft is in either position today …
  (note 105 reviews 27 and 28 checked the stored drafts)" predates these drafts and should be
  restated over them.
- **E5. Fragments §3 does not list.**
  - `research-asks.md` A8 brief 5's "records that it waits on note 111 while the status quo runs".
  - `ask.py`'s docstring ("More than one unseparated comparison stops the ask at A5's exit (R4;
    note 111)").
  - Note 105 R5's mechanism sentence on "an unknown whose pair differs on a component" (with B4
    (b)).
  - A5's first-bullet body "It is the single quantity whose value would separate the options",
    which §3's replacement of the bullet's lead may or may not include.

## Handed on

- **E4** to the note 110 thread. Under note 111 as written, `undo-lessons-tests` lands one member of
  {U1, U2 (finite u), U3} at case 3 and restarts to case 6's tied branch. It does not keep U0,
  which fails "finite executions", running at the first exit. Note 111 is not adopted, so nothing
  is binding yet.
