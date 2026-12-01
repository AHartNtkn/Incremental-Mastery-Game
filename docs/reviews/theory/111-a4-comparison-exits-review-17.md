# Theory review 17 of note 111: A4's comparison of options and its exits (round 9, reader A)

- **Reviewer:** thread "Review note 111 round 9 (reviewer A)", reader A of round 9 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 17: reader A of a round takes the first number of the pair.
- **Not read:** reader B's review of this round (review 18).
- **Reviewed:** [note 111](../../theory/111-a4-comparison-exits-resolution.md) and
  [note 109](../../theory/109-held-status-quo-resolution.md) at `448f944a`: round 9's defect commit
  `30e37e22` (method (b) of note 103 R2, rederived from one principle) and its side commit
  `448f944a` (note 103 R3).
- **Checked against:**
  - notes 103 (R2, R3), 107 (R1), 105 (adopted: §3 items 1 to 3, R3, R4 rule, mechanism and
    residual, R5 (c), R6, R7, R8 brief 5), 104 (adopted: §5), and the decision adopting note 105
    ("Research asks meet note 105's usability rules (R1-R5, R7, R8)");
  - `docs/research-asks.md` A4 to A8 and their 2026-11-30 banners; `procedure/ask.py` (docstring,
    A4 to A6, `render`, `next`), `procedure/check_ask.py`, `procedure/tests/test_ask.py`;
  - CLAUDE.md rules 2, 9, 11 to 14 and "Repo conventions";
  - reviews 15 (`b3ef10b`) and 16 (`59a47e1`) in full, finding by finding, and every table of
    reviews 5 to 16.
- **Method.** [`111-a4-comparison-exits-review-17-check.py`](111-a4-comparison-exits-review-17-check.py)
  (same directory; reads git objects only for the quotes; about 30 s) is my own implementation of
  round 9's leaves, plans and cases on finite tables; only the table data were copied from reviews
  15 and 16's scripts. Readings are (region, value of a measured input); exclusions are per region;
  admissibility is per reading ("meets every row or no option does"); asks are every bipartition
  of a set's regions, measurements one branch per input value; every tree of asks and measurements
  over leaves is a plan; acts are compared at a reading feasibility first, then Pareto; equal
  outcomes are merged; "landing X everywhere" is added at the root as the Cases paragraph says.
  Where the fewest-step plans of the one class give different cases, the script reports every case
  they give rather than choosing. It reruns every table of reviews 5 to 16, searches four spaces
  (A: S, B, D on one coordinate, values 0 to 2, three regions, S feasible or excluded: 39,366
  positions; B: S, A, B on one coordinate, two regions, every per-region feasibility pattern:
  46,656; C: 20,000 random tables of three or four options on two coordinates, three regions,
  per-region exclusions; D: 20,000 random tables of S, A, B on two coordinates, two regions by two
  values of a measured input, measurable or not), works each finding's example, and prints every
  quote below. No infinite family is modelled.

## Questions from the brief, answered

- **Is the plan rule well-defined and finite?** The set of plans is infinite (an ask may repeat a
  split), but on finite readings the set of outcomes is finite and "fewest steps" has a minimum,
  so the best class and its plans exist. The rule is not well-defined where plans tie at the
  minimum: holding and landing S (or a member tied with S) are both plans with no step and the
  same outcome, and they give different cases (B1); equal fewest-step asks are not ordered (E2).
  The process is not finite in two places: case 5's not-determined row with S out re-asks the same
  fact from the same position without bound (B3), and under the landing reading of B1 a class of
  members tied with S restarts case 3 from one member to the next.
- **Is the plan comparison derived from brief 5?** At a reading, acts are compared by brief 5's
  test, and comparing strategies state by state is note 105 §3 items 2 and 3's frame, so taking
  dominance over plans is a derivation, not a choice. Two parts are not from brief 5: "two that
  fail are equal" (E4), and the premise the comparison needs to rank asking above not asking,
  that knowing more never lowers the act. Round 9's leaves violate that premise, so the comparison
  prefers ignorance (B4).
- **Is it consistent with R4's one-unknown ask?** Each ask carries one unknown, a proposition or a
  cut, as R4 requires; follow-ups are separate asks, which rule 2 allows. But the fewest-steps rule
  chooses first asks whose two rows are both follow-ups, which A5's "single quantity whose value
  would separate the options", R5 (c) as §3 rewrites it, A6's exit and `ask.py`'s A6 exit do not
  fit, and §3 does not amend the last two (B5).
- **Is case 6's "several best plans" right where those plans are tied?** Plans with equal outcomes
  are merged into one class, so tied plans never reach that branch; tied plans of the one class
  that send different asks are a tie the rule leaves open (E2). Plans in different classes do
  occur (1,900 of 20,000 in space C, 881 of 20,000 in D, 68 of those in D with no exclusion) and the
  branch's reason (a weighting of readings prefers each) is true of them, but every one arises from
  B4: with leaves that never get worse when more is known, the plan that separates every reading
  would be at least as good as every plan, and one class would always remain.

## Verdict

**Fail.** Five blocking findings, none changing an act on a stored draft (every stored A4 lists no
open fact and no measured input that ranges); B1 changes the case stated for `carrier-per-act`
(case 6) to one of two cases. Four editorial items. Round 9 resolves what reviews 15 and 16 asked
(table at the end): holding is one plan among them, follow-ups carry what round 8 held, regions
come from breakpoints, measurements are plan steps over intervals, admissibility replaces "holds
against", and §3 lists the R4, R5 (c), R8, research-asks, CLAUDE.md and tool pieces with the
rule-14 route. Every table of reviews 5 to 16 whose case the note states reruns to that case
(28 of 33), except where B1's tie or B2's missing kind leaves the case open (V1, review 12's B1
S-in table, note 105 review 20's restart, N1 unmeasured) and review 16's B3 table (case 2 by the
leaf definition, E1). Under the reading the author appears to intend (holding taken where landing
S ties it, and a held leaf over several values of an unmeasured input read as the input kind),
every stated case agrees except review 16's B3 table.

## Blocking findings

**B1. Holding and landing S tie as plans with no step, and the rule does not say which is taken;
case 3 comes first, so it can "keep" S as a decision wherever round 9 says case 6 or 7, including
a dominated S, and a tied class restarts without end. Zero-step landing exists only at the root, so
a case-5 row can be a follow-up whose answer changes nothing. No live act changes; the stated case
of `carrier-per-act` (case 6) becomes case 3 or 6.**

- **What round 9 says** (check item 6). "Where one class remains, a plan of it with the fewest steps
  is taken (landing an option everywhere counts as a plan with no step when its outcome is the
  class's, as when every branch of a plan of the class ends with that option)"; case 3: "its plan
  lands an option X with no step … When X is S, S is kept, as the second exit records"; "Cases 1 to
  7 are taken in order; the first whose condition holds applies"; What runs: "A4 never chooses S
  when S is out".
- **The tie.** Wherever the best class is holding everywhere (case 6's one-class branch, case 7),
  its outcome is S at every reading, and "landing S everywhere" has that outcome with no step. So
  does landing any option tied with S at every reading. Both are fewest-step plans of the class; the
  text gives no order between a held leaf and a landing (the Why's "A landing needs nothing" ranks
  landing before a measurement, not before holding). If the landing is taken, case 3 applies before
  case 6 or 7.
- **On the note's own tables** (check item 0): V1, review 12's B1 S-in table and note 105 review
  20's restart, each "case 6" in the note, have holding and landing S as fewest-step plans; so does
  N1 with m unmeasured (stated case 7), where S is dominated by A and B over all readings, so case 3
  would "keep" a dominated S as a decision, which "A4 never chooses S when S is out" forbids.
  `carrier-per-act` (tied options with S among them) is the same: case 3 (S kept, recorded as the
  second exit) or case 6's tied branch.
- **Counts** (check items 1 to 4). Every position in which holding is a best plan and S is
  admissible over all readings is ambiguous this way: space A 405 (no unambiguous case 6 is left
  there), B 2,323, C 1,359, D 4,969; with S dominated over all readings, B 480, C 2, D 4.
- **A cycle.** S = X = (1, 1) on one reading (check item 5): the plans "hold", "land S" and "land X"
  tie. If case 3 lands X, the restart with X as S has the same three plans, and case 3 can land the
  old S; nothing in the rule stops the alternation.
- **Rows.** Zero-step landing is defined for the whole set only. On S = (0, 2), (0, 0), (1, 1) (S
  meeting the rows at f2 only), A = (0, 0), (2, 1), (1, 1), B = (1, 2), (1, 1), (2, 0), case 5 asks
  f0 (B) against {f1, f2}, whose row is a follow-up, f1 (A) against f2 (hold). Run on {f1, f2}
  alone, the rule lands A with no step (A at f2 equals S there). "Each row is exactly what the rule
  gives with that answer known in advance" is false there, and the follow-up's answer changes no
  act (note 105 §3 item 2: such information is worth nothing). 37 of 20,000 in space C, each a
  row that the rule on its cell alone lands with no step.
- **For a pass:** say which of the tied zero-step plans is taken and why (for example, landing
  counts only for an X other than S that every branch of a plan of the class ends with, and holding
  is taken over landing a member tied with S), so that case 3 never keeps a dominated S and a tied
  class cannot cycle; apply the same zero-step landing on each branch, so that a row is the rule's
  own on its cell; then rerun V1, review 12's B1, note 105 review 20's restart and N1.

**B2. A held leaf need not be of any of the three kinds, so on some positions no case applies, and
some case-5 rows hold with no route to name. The leaf definition says "A held leaf is of one of
three kinds"; cases 6 and 7 read the kind. No live instance.**

- **What round 9 says** (check item 6). Objective: "with S in, an unbounded part remains, two
  undominated classes are traded off at a reading, or S is in one class with tied members; with S
  out, two candidates are traded off at a reading, or a member of an unbounded part is a
  candidate"; Input: "the remaining classes (or candidates), no two traded off at a reading, are
  unseparated across readings that differ only in a measured input"; Infeasible: "no option meets
  the rows at any reading of the set". Case 5's held row names "case 6's for an objective leaf …
  case 7's for an input leaf; case 1's for an infeasible one".
- **Example** (check item 5; three regions, two coordinates; A meets the rows at f0 and f1 only).
  S = (2, 2), (0, 0), (2, 2); A = (1, 1), (1, 1), (0, 2); B = (0, 0), (2, 0), (0, 1). Over all
  readings A is not admissible (it fails at f2 where S meets the rows); S and B are unseparated
  across an open fact; nothing is traded off and S is not tied: a held leaf of no kind. Every plan
  has outcome S everywhere (f0 and f2 give S by case 2's leaf; f1 holds, A and B traded off with S
  dominated), so the root leaf, with no step, is the plan taken, and no case 1 to 7 applies. Add a
  region f3 where B is best and the plan is case 5 with the row "{f0, f1, f2}: hold", whose kind,
  and so whose route, is none of the three.
- **Counts** (check items 1 to 4). Root held leaves of no kind: space B 466, C 74, D 654 (8 when a
  held leaf over several values of an unmeasured m is read as the input kind); case-5 rows of no
  kind: C 73. The sources are a set on which a candidate or class is not admissible but is on a
  part, and S out with no candidate (an option feasible only on part of the readings while S fails
  everywhere).
- **The note's own N1.** With m unmeasured, the readings over which A and B flip differ in f as
  well as m, so "differ only in a measured input" does not hold at the root that the plan takes
  (asking f changes no outcome); round 9 states case 7, which needs a reading of "only" the text
  does not give.
- **For a pass:** define the held kinds so they cover every held leaf (or route the uncovered ones,
  with their reason), and state the input kind for readings that differ in a measured input within
  cells that no answer separates; rerun the example and N1.

**B3. Case 5's not-determined row with S out re-asks the same fact from the same position, without
bound; the plan comparison, which gives every row its value, has no value for that row. No live
instance.**

- **What round 9 says** (check item 6). Case 5: "The not-determined row maps to S (A6) when S is
  undominated and admissible over all readings; otherwise it lands nothing and leads to a follow-up
  ask on the same fact, with S running"; "Each row is exactly what the rule gives with that answer
  known in advance"; `research-asks.md` A6: "The last cell covers a bound that straddles the cut and
  a partial answer".
- **The loop.** After "not determined" nothing more is known, so the rule run "with that answer
  known" is the same position and gives the same case 5 and the same ask (check item 5: S = 0, 0;
  A = 2, 1; B = 1, 2: case 5, A at f0, B at f1, before and after). A second partial answer gives
  the same row again. Nothing bounds the repetitions, and nothing says when the readings that
  "not determined" leaves unseparated are treated as an input no ask separates (case 7) or the
  position goes to note 109 or case 6.
- **The comparison.** A plan's outcome is "the act it ends with at each reading", which assumes each
  ask's answer lands in a determined cell. With S in, the not-determined row keeps S, so a plan is
  still at least as good as holding; with S out it is credited with acts that a partial answer
  does not reach.
- **For a pass:** derive the not-determined row from the principle (the position with nothing more
  known, minus the ask just answered), with a bound on re-asking, and say how a plan is compared
  when a row lands nothing.

**B4. Knowing more can lower the act, so the best plan declines asks and measurements whose answers
would change it. This contradicts the premise the plan comparison borrows (note 105 §3 item 2),
case 4's own reason and CLAUDE.md rule 2's "measure the inputs", and it is the only source of case
6's several classes. No live instance.**

- **What the texts say** (check item 6). Note 105 §3 item 2: "Information is worth something only
  if some outcome changes the act … The act on no information is the best act on current
  information." Note 111 case 4: "A measurement is taken only where it is in the chosen plan, so an
  input that changes no outcome is not measured"; CLAUDE.md rule 2: "measure the inputs, derive what
  can be derived (A4), send the rest as asks".
- **Why it happens.** A leaf's act depends on the set known, not only on the reading: C(S) holds
  only the classes that dominate S over the whole set, and admissibility is taken over the whole
  set. On a coarse set one candidate can dominate S while, at one of its readings, a second option
  is also a candidate and traded off with it; there the finer leaf holds.
- **Asks** (check item 5; two regions, no exclusion). S = (1, 1), (1, 1); A = (0, 0), (1, 2);
  B = (1, 1), (2, 1). Over both readings B alone dominates S: case 3 lands B. With f known, f0
  holds (S tied with B) and f1 holds (A and B traded off, S out). The answer to f would turn B at f1
  into S; the rule lands B because it does not ask.
- **Measurements** (check item 5; two regions by two values of a measurable m, no exclusion).
  S = (2, 2), (0, 1), (1, 0), (1, 1); A = (2, 1), (0, 2), (1, 2), (1, 2); B = (0, 2), (2, 1), (2, 0),
  (1, 0) at (f1, m1), (f1, m2), (f2, m1), (f2, m2). Asking f lands A at f2 (both m); measuring m
  lands A at m2 (both f); each holds elsewhere. The two are unseparated, so case 6 restarts on
  "the choice among the plans"; doing both (every reading known) lands only (f2, m2) and is
  dominated by each. The ask-first plan leaves m unmeasured although measuring it changes the act
  at (f2, m1).
- **Counts** (check items 1 to 4). Several classes: C 1,900, D 881 (482 with m measurable, 68 with no
  exclusion). One class whose plan measures nothing where measuring everything does worse
  somewhere: D 248. With leaves that never get worse on a subset, the plan that separates every
  reading would be at least as good as every plan, and one class would always remain; so every
  several-class position is an instance of this finding, and the branch's reason ("a weighting of
  the readings prefers each and none is sourced") describes a choice among degrees of not knowing,
  not among weightings of what is known.
- **For a pass:** either derive leaves under which knowing more never lowers the act (and then
  restate case 6's last branch, which would be empty), or derive from a source why the project may
  decline an ask or a measurement whose answer changes the act, and amend case 4's sentence and
  rule 2's reading accordingly; rerun both examples.

**B5. The fewest-steps rule picks first asks whose two rows are both follow-ups. Such an ask
"separates" no options, and the texts §3 leaves standing refuse it: A6's exit, `ask.py`'s A6 exits
and A5's definition of the unknown. §3's rewrite of R5 (c) does not apply to it. No live
instance.**

- **What the texts say** (check item 6). Note 111: "A plan's **steps** are the asks and
  measurements on its longest branch"; "a plan of it with the fewest steps is taken"; §3 for R5
  (c): "The two cells' rows differ on exactly those components". `research-asks.md` A5: "It is the
  single quantity whose value would separate the options"; A6: "if A4's derivations make it likely
  that every answer lands in a no-decision row, do not send the ask". `ask.py` A6: "both cells of U1
  select {…}, so the unknown decides nothing. Do not send the ask".
- **Example** (check item 5). Four regions; S = 1 everywhere; A, B, C, D each 3 at one region and 0
  elsewhere. The fewest-step plans have two steps, and each begins with an ask that pairs two
  regions against two (for example {f0, f1} against {f2, f3}), whose rows are both follow-ups: no
  answer to it lands anything, it decides no component, and both rows are "S runs until it is
  answered". The chain that lands at the first answer has three steps and is not taken.
- **The gap.** §3 amends A5's first bullet, A6's mapping sentence and R5 (c), but not A6's exit, the
  A5 sentence that the unknown "would separate the options", or `ask.py`'s two A6 exits ("both cells
  select" and `likely_no_decision`). Adopted as written, case 5 builds an ask the amended A6 then
  refuses (two live versions).
- **For a pass:** either count steps so that a first ask lands something where a plan can (or say
  why a balanced tree is preferred), or list in §3 A6's exit, A5's "would separate the options" and
  `ask.py`'s A6 exits with what each becomes for a row that is a follow-up, and say what R5 (c)
  requires of an ask whose rows decide no component.

## Earlier findings (reviews 15 and 16), one by one

| Finding | Status in round 9 | Live? |
|---|---|---|
| r15 B1, r16 B2: holding where an ask with a held cell, or a follow-up, beats it | Resolved: plans include held leaves and follow-ups; r15's B1 example is case 5 (E at f1, f0 holds), its case-7 example and r6 B2 case 5 with one follow-up, r13's "asks traded off" case 5 (D, then B and A). B1 here is on the tie between holding and landing S | no |
| r15 B1, second branch example | Case 5 (A at f0 and f2, f1 holds); not stated in the note | no |
| r15 B2, r16 B1 (regions, quantities) | Resolved: regions are the common refinement of stated conditions; a cut is a breakpoint; r15's S = 1.5, A = q and r16's X = q, Y = 1 are case 5 | no |
| r15 B3, r16 B1 (case 4 and families) | Resolved in text: measurements are plan steps over intervals; family records on every reachable set (not modelled here) | no |
| r16 B3 (no feasible option at one region) | Resolved: admissibility; the table lands X, by case 2 (E1) | no |
| r16 B4 (note 109 and traded-off asks) | Resolved by narrowing note 109's scope; choosing among best plans is case 6's restart | no |
| r15 B4, r16 B5 (§3, tools, rule 14) | Resolved for R4's rule, mechanism and residual, R5 (c), R6, R7, R8 brief 5's tail, research-asks A4 to A6 and A8, CLAUDE.md rule 11, `ask.py` A4/A5/A6/`render`/`next`, `check_ask.py`, `test_ask.py`, the Licenses line, blessing and tool review. A6's exits and `ask.py`'s A6 exits are not listed (B5) | no |
| r15 E1, r16 E1 (commit id) | Recorded in `30e37e22`'s body: `99b2931e` exists, `0950a072` does not | — |
| r15 E2, r16 E5 (`real-box-certificates-6`) | Resolved in `448f944a` (5 to 8) | — |
| r15 E3, r16 E3 (fragments) | Resolved: brief 5's tail, R4's mechanism clause and residual sentence, A8, rule 11's A4 bullet are in §3 | — |
| r15 E4 (family record sets) | Resolved ("every set of regions a plan can reach") | — |
| r15 E5 (note 109's body) | Resolved by the scope change; see E3 for two citations | — |
| r15 E6, r16 E2 (case 4's self-reference) | Resolved: "matters" is gone | — |
| r16 E4 (case 5's same-act branch) | Resolved: landing everywhere is case 3 | — |

## Checked (holds)

- **Tables of reviews 5 to 16 under round 9** (check item 0). As the note states: r5 2a case 5 (D,
  B); r6 B2 case 5 with a follow-up; r7 T2 case 5 (f0 holds, B at f1); r8 2b case 5 (D, B); N1
  measurable case 4; N2 dominated case 5 (A, B), excluded case 6; U1, U2 case 5 (S, B); review 10's
  correlated table case 4 (B at x0, A at x1); note 105 review 20's table case 3 (D); X1 case 5 (f0
  holds, B at f1); W1 case 5 (S, then {B, D} at f2); review 12's W1, W2, W3 case 5; review 13's B1
  example case 5 (D, then S); review 13's "asks traded off" case 5 (D, then B, A); review 13's B3
  examples and B6, review 14's Q1 (A, then B) and B4 case 5; review 15's B1 example case 5 (f0
  holds, E at f1), its case-7 example case 5 (D, B, S), its quantity case 5 at the cut 1.5. Not
  stated: r5 2b, r7 T1, r8 2a case 5; review 10's correlated table unmeasured case 5; review 11's B2
  case 5; review 13's E2 case 5 (Z, W) and its restart case 5; r6 B3 case 1.
- **Case 5's worth** (check items 1 to 4): every case-5 plan is ahead of holding at some reading and
  behind it at none (0 exceptions in the four spaces).
- **Case 5 rows**, apart from B1's root-only landing: each row is the rule's own on its cell (0
  further exceptions).
- **§3's quotes** (check item 6 and by hand): R4's rule paragraph from "Where A4 leaves more than one
  comparison unseparated" to "Meanwhile the status quo runs.", the mechanism trigger and its A5
  clause, the residual sentence, R5 (c)'s sentence, R6's sentence, R7's entry, brief 5's tail, the
  adopting decision's R4 sentence, CLAUDE.md rule 11's two bullets, research-asks A4's banner, A5's
  "two options it compares" sentence and A6's "Each of the first two" sentence each exist as quoted
  at `448f944a`.
- **Stored drafts.** No stored A4 lists an open fact, a measured input that ranges or an
  unseparated pair, so every stored draft's case is its root leaf's: as round 9 states for note 102,
  `pick-set-or-ordered`, `pick-fixed-ports`, `pick-star-ports` (case 6, S out on a part, note 109),
  `pick-reading` (form refusal), `lesson-refusal-cap`, `regime-l-terminal-value` (case 2) and
  `real-box-certificates-3` to `-8`; `carrier-per-act` is B1's tie.
- **Note 103.** Round 8 was (a), round 9 is (b) (R2). The defect commit carries the defect fixes and
  the editorial items on lines it rewrote; the side commit carries one citation item (R3).

## Editorial (no change to an act on a stored case)

- **E1. Review 16's B3 table is case 2, not case 3.** X is the only admissible option over both
  readings, which is the leaf's first kind of act ("one undominated admissible class with one
  member"), so case 2 applies first. More generally every case-2 position also has "landing X
  everywhere" as a plan with no step, which case 3 reads; say that case 2 takes it (1,351 positions
  in spaces B and C give both).
- **E2. Equal fewest-step plans that send different asks.** "A plan of it with the fewest steps is
  taken": in space A, 9,666 of the 20,820 case-5 positions (C: 1,586) have several such plans with
  different first asks, whose rows differ in where they hold and so in the routes they name (review
  12's W3 has three: f0, f1 or f2 against the rest). The tool computes "the plan taken" (Mechanism;
  CLAUDE.md rule 12); state the order it uses, or that any is taken and why the rows' routes do not
  matter.
- **E3. Note 109's citations of note 111.** §2 item 3 cites "note 111 §2, Why" for "no answer can be
  relied on to", which round 9's Why no longer says; §2 item 5's "the restart switches nothing (note
  111 case 3 needs S out)" is false in round 9, whose case 3 lands an X that every branch ends with,
  with S in (and, under B1's reading, S or a member tied with it).
- **E4. "Two that fail are equal."** "Exclusions" derives "one that meets every row is ahead of one
  that fails a row there" from "What runs" and note 109 §2 item 2; neither gives the equality of two
  acts that fail (possibly different rows). Give its source, or say that no act turns on it.

## Handed on

None. B1 to B5 change no act on a stored draft; B1 changes the case stated for `carrier-per-act`
from case 6 to one of cases 3 and 6. Note 104's adopted interim stands.
