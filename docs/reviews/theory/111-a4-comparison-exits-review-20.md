# Theory review 20 of note 111: A4's comparison of options and its exits (round 10, reader B)

- **Reviewer:** thread "Review note 111 round 10 (reviewer B)", reader B of round 10 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 20: reader A of a round takes the first number of the pair, reader B the second.
- **Not read:** reader A's review of this round (review 19).
- **Reviewed:** [note 111](../../theory/111-a4-comparison-exits-resolution.md) and
  [note 109](../../theory/109-held-status-quo-resolution.md) at `0d04d129`: round 10's defect commit
  `f19d1c86` (method (a) of note 103 R2: round 9's plan principle kept and scoped) and its side
  commit `0d04d129` (note 103 R3).
- **Checked against:**
  - notes 103 (R2, R3), 107 (R1), 105 (adopted: §3 items 1 to 3, R3, R4 with its rule, mechanism
    and residual, R5 (c), (d), R6, R7, R8 brief 5), 104 (adopted: §5), and the decision adopting
    note 105 ("Research asks meet note 105's usability rules (R1-R5, R7, R8)");
  - `docs/research-asks.md` A4 to A8 and their 2026-11-30 banners; `procedure/ask.py`,
    `procedure/check_ask.py`, `procedure/tests/test_ask.py`; every draft under `docs/ask-drafts/` at
    `0d04d129`;
  - CLAUDE.md rules 2, 9, 11 to 14; `docs/workflow-correction.md` W1;
  - reviews 17 (`68aba606`) and 18 (`e11c30ee`) in full, finding by finding.
- **Method.** [`111-a4-comparison-exits-review-20-check.py`](111-a4-comparison-exits-review-20-check.py)
  (same directory; reads git objects only for its quotes; about 25 s) is my own implementation of
  round 10's in-scope rule from its text: leaves, the two plans (landing or holding over both
  regions, and the one ask whose cells are the regions), cases 1, 2, 3, 5 and 6, an excluded S
  behind every feasible act. It reruns every table the note states inside the scope, searches every
  position of S, A, B, C on one coordinate with values 0 to 2 at two regions and every fixed
  exclusion pattern (104,976), and 200,000 random positions of three to five options on two
  coordinates, and models `real-box-certificates-3` on one family. No infinite family is modelled;
  the stored drafts I read by hand.

## Questions from the brief, answered

1. **Is the scope lawful?** In form, yes. Case 7 is an exit: the draft is saved (§3 adds case 7 to
   R7's list), S runs and the holding note says so, and the rule for the position is Claude's
   research note, which is what CLAUDE.md "How to settle an open question" step 3 asks of an
   unsettled question. Deferring the rule for positions no draft reaches is what W1 allows ("A
   review fails, and a change starts, only on a defect shown on the stored work …"). But W1 cuts
   the other way where a stored draft is outside the scope, and two are: `real-box-certificates-3`
   and `-4` (B1). The note also gives two orders for case 7 against cases 1 to 3 (B1, E4).
2. **Does every stored A4 and every built ask fall inside it?** No. Every stored A4 but the two
   real-box drafts (and the unnumbered `real-box-certificates`, a record with no exit) has one
   region, no ranging input and fixed exclusions: note 102's own A4 (two readings of one
   indicator, so two regions), `pick-set-or-ordered`, `pick-fixed-ports`, `pick-star-ports`,
   `pick-reading`, `lesson-refusal-cap`, `regime-l-terminal-value` (its gain intervals are the same
   for both options and no comparison reads them; O0 is out on `discount`), `carrier-per-act`,
   `undo-guide` and `undo-lessons-tests` (the encoding class is a learner range, aggregated by
   minimax regret, so one region). The real-box drafts state open facts per family, s₁(f) and
   s₂(f) (and s₃(f), r(f) in `-4`), and their pairs' comparisons change across them (B1). The only
   ask the construction has built is note 102's, inside the scope, but not for the reason the note
   gives (E3).
3. **Is the in-scope rule correct and complete?** Complete: in both searches every position takes
   exactly one of cases 1, 2, 3, 5 and 6, and every table the note states inside the scope reruns
   to its stated case (13 of 13). Correct except where S is out and the leaf over both regions is
   one candidate X while the ask beats landing X or is not ordered with it. There the rule keeps S
   running although X dominates S over both regions: under case 5's not-determined row (B2; 1,188
   of 104,976 exhaustive, 11,583 of 200,000 random) and in case 6's last branch (B3; 229 random).
   In every such position, landing X and restarting with X as S, which is case 3's own route, ends
   at least as well as the round-10 outcome at every reading, strictly better in all 229 of B3's.
4. **Is "every held leaf is of the objective kind" derived?** It is true inside the scope (0 held
   one-region leaves of another kind in either search), and the step the Why gives ("two
   undominated classes at one reading that are not one class cannot be unseparated") is right. The
   rest of the derivation is not written: with S out, that C(S) is never empty and its classes are
   traded off at the reading; that fixed exclusions remove the review-18 gap A position ("no
   admissible option, something feasible at each reading"); and, over two regions, that holding
   survives the ask only where each region's own leaf holds (E5).

## Verdict

**Fail.** Three blocking findings and six editorial items.
- B1 has stored instances: `real-box-certificates-3` and `-4` are outside the scope, against the
  note's "Every stored A4 is inside it" and "No stored draft is in this position", and the note
  routes them both to case 2 (the case order) and to case 7 (Scope and Mechanism).
- B2 and B3 have no stored instance (no stored draft has two regions).
- E1 has a live instance: `undo-lessons-tests` computes to case 3, not the case 2 the note states.

Round 10 resolves every blocking finding of reviews 17 and 18 inside its scope (table at the end).

## Blocking findings

**B1. Two stored A4s are outside the scope, and the note sends them to two different cases.
`real-box-certificates-3` and `-4` state open facts per family whose values change their pairs'
comparisons, so their regions are more than two. The note says every stored A4 has one region and
that no stored draft is in case 7's position, and it states case 2 for both. The case list ("taken in
order") gives case 2, while Scope and Mechanism give case 7. Case 7 holds the dominated O0 running
where both drafts' stored exits decide.**

- **What round 10 says** (check item 5). Regions: "A4's artefact states each comparison the cases
  read (each pair's comparison at each point, each exclusion, each family's records) as a condition
  on the open facts … The tool takes the common refinement of every stated condition". Scope:
  "Every stored A4 is inside it (one region, no measured input that ranges, exclusions that do not
  vary …)" and "A position outside it is case 7". Mechanism: "The tool computes the regions and
  checks the scope; outside it, it takes case 7's exit." Cases: "Cases 1 to 7 are taken in order;
  the first whose condition holds applies"; case 2 needs "the ask, if there is one, does not beat
  landing X". Case 7: "No stored draft is in this position." On the cases: for
  `real-box-certificates-3` and `-4`, "that is case 2, as their stored exits ("the derivation
  decides") say".
- **The drafts.** `real-box-certificates-3`'s derivation: "A **point** is a state A4 leaves open,
  per family: s₁(f) … s₂(f) … Neither is evaluated here"; O1′ certifies "the families where s1
  holds", O2 "the families where s2 holds", O12 "where s1 or s2 holds". `-4` adds s₃(f) and r(f).
  The comparisons of O1′ with O2, O12 with O1′ and O12 with O0 each change with these facts. On a
  single family (check item 4) the four points (s₁, s₂) give four regions: all equal at (0, 0),
  O1′ and O12 ahead at (1, 0), O2 and O12 ahead at (0, 1), all but O0 tied at (1, 1). Over 29
  families there are more. The leaves differ by region: holding (S in a tied class) at (0, 0), a
  landing elsewhere. Over all points O12 is the one undominated option.
- **The two orders.** Outside the scope "the ask" is not defined, so case 2's condition holds
  vacuously and the case list decides O12, as stored. Scope and Mechanism check the scope first and
  take case 7: "The draft is saved …, S runs", so O0, which O12 dominates, runs while a research
  note extends the rule. The note's "On the cases" states case 2, its Scope paragraph and case 7
  state that no stored draft is outside. Note 106's live draft (`-8`) stops at A2; a later round
  that reaches A4 with per-family facts takes this shape.
- **Why it blocks.** The scope's licence is W1: defer positions "no draft reaches". These drafts
  reach it. The deferral then lands on the shape of A4 that the one stored decision with open
  facts has, and it holds a dominated S there.
- **For a pass.** Case 2 is sound at any number of regions, with fixed exclusions. If X is the one
  undominated option over all readings, it is at least as good as every option at every reading.
  So on every subset of readings, each undominated class is tied with X there, and every plan's
  outcome equals landing X at every reading. Take case 1 and case 2 before the scope check (or
  derive that), rerun the two drafts, and restate "Every stored A4 is inside it" and case 7's last
  sentence. A position whose regions come only from comparisons among options that the leaf over
  all readings drops then never reaches case 7.

**B2. With S out and the leaf over both regions one candidate X, case 5's not-determined row keeps
S running, although X dominates S, or S is excluded and X is feasible. A second not-determined
answer then "stops the construction at case 6's route over both regions", where no case-6 route
applies. This contradicts the note's own "Each row is exactly what the rule gives with that answer
known in advance". With nothing learned, that rule is the leaf over both: land X. 1,188 of 104,976
exhaustive positions, 11,583 of 200,000 random. No stored instance.**

- **What round 10 says** (check item 5). Case 5: "Each row is exactly what the rule gives with that
  answer known in advance. The not-determined row maps to S (A6) when S is undominated and feasible
  over both regions. When S is out, it lands nothing and S runs; the ask may be sent once more …,
  and a second not-determined answer stops the construction at case 6's route over both regions".
  Why: "a dominated plan is never chosen (note 105 §3 item 2)".
- **Example** (check item 3; one coordinate, A excluded). S = 0, 1; B = 0, 2; C = 1, 0.
  - Over both regions B dominates S, B and C are unseparated, and C(S) = {B}, so the leaf over
    both lands B.
  - At f0, C is best; at f1, B is best. The ask (C at f0, B at f1) beats landing B, so the case is
    5.
  - A not-determined answer leaves both regions open, so the position is the leaf over both: land
    B. The row instead keeps S, which B dominates. After a second such answer, case 6's condition
    fails over both regions: the leaf is an act, and the ask has been spent. Note 109's question
    (S out on traded-off candidates) does not apply either: there is one candidate.
- **The landing loses nothing** (check items 1 and 2). In every one of these positions, landing X
  first and restarting with X as S (case 3's route) reaches case 5 from X, with the same outcome at
  every reading as round 10's ask when the answer is determined (1,188 and 11,583 of each, equal).
  Where the answer is not determined, A6 then keeps X, which is undominated and feasible.
- **For a pass.** Derive the not-determined row from the principle the note states, with the
  position as it is with nothing more known. Where S is out and the leaf over both is X, that row
  is X. The simplest form is to let case 3 land X whatever the ask and restart, so that the ask is
  built from X as S and A6's row applies unchanged. Then strike "lands nothing and S runs" and the
  second-answer stop for that position.

**B3. Case 6's last branch holds S running where both of its plans beat holding, and the rule's
own case-3 restart orders them. With S out and the leaf over both regions one candidate X, landing X
and the ask can be unordered. Case 6 then restarts "with the objective for that choice as the
decision; S runs", but X dominates S over both regions and the ask is at least as good as holding
everywhere. Landing X and restarting with X as S reaches case 5. That ends at least as well as both
plans at every reading, so no weighting of the regions is needed. 229 of 200,000 random positions,
all with this outcome. No stored instance.**

- **What round 10 says** (check item 5). Case 6: "or the ask and the leaf over all readings are
  traded off or unseparated … Restart at A1 with the objective for that choice as the decision; S
  runs. … Which of the two plans to take weighs the regions, which no source does." Why: "Case 6 is
  the position the one ask does not improve: … or landing now and asking are not ordered …, and
  choosing weighs the regions, which no source does." Plans: "a dominated plan is never chosen".
- **Example** (check item 3; two coordinates).
  - The options are S = (1, 0), (0, 1); A = (2, 1), (2, 1); B = (0, 1), (0, 2); C = (2, 2), (0, 0).
  - Over both regions A dominates S and C(S) = {A}, so the leaf over both lands A.
  - At f0, C is best. At f1, A and B are traded-off candidates, so f1 holds.
  - The ask gives C (2, 2) at f0 and S (0, 1) at f1. Landing A gives (2, 1) at both. They are
    unseparated, so the case is 6's last branch and S, which A dominates, runs.
  - Land A instead and restart with A as S. At f0, C dominates A; at f1, A is in a traded-off pair
    with S in, so f1 holds A. That is case 5, with outcome (2, 2), (2, 1), which is at least as good
    as both plans at every reading.
- **Counts** (check item 2). In all 229 positions of this branch, holding is behind landing X and no
  better than the ask anywhere, and landing X then restarting is at least as good as both. The
  branch is therefore not a choice the objective leaves open. It comes from fixing S during the
  ask, the same source as B2, and the same fix removes it.
- **For a pass.** Let case 3 land the one candidate X whatever the ask, and restart. Then strike
  case 6's last branch and the Why's sentence on it, and note 109's mention of it (its question
  paragraph and §2 item 5's list of routes). Alternatively, derive why holding a dominated S is
  taken over two plans that both beat it.

## Earlier findings (reviews 17 and 18), one by one

| Finding | Status in round 10 | Live? |
|---|---|---|
| r17 B1, r18 B1: holding and landing S tie; case 3 keeps an excluded S; tied classes cycle | Resolved. Leaves land only a one-member class or, with S out, C(S)'s one class; landing S is case 2's alone; case 3 needs S out; a tied class with S in holds (case 6's tied branch); `carrier-per-act` is case 6, review 17 B4's table case 3 (check item 0) | no |
| r17 B1, rows: a follow-up row the rule on its cell lands | Resolved: no follow-ups inside the scope; each row is its region's leaf | no |
| r17 B2, r18 B2 (a): held leaves of no kind (gap A, gap B) | Resolved inside the scope: fixed exclusions and no ranging input remove both gaps, which are case 7; 0 held one-region leaves outside the objective kind in both searches (derivation incomplete, E5) | no |
| r18 B2 (b): case 7 with a measurable input | Resolved: case 4 measures every measurable ranging input; case 7 takes only an unmeasurable one or one a measurement leaves in range | no |
| r18 B2 (c): plan classes across an unmeasurable input sent to case 6 | Resolved: such positions are case 7 | no |
| r17 B3: not-determined re-asked without bound | Resolved in bound (one re-ask, then stop), but the row it keeps is wrong where S is out and the leaf over both lands X (B2) | no |
| r17 B4: knowing more lowers the act; the plan declines an ask that changes it | Resolved for measurement (case 4 measures all) and for the B4 table (case 3, check item 0). The unordered residue is B3 | no |
| r17 B5, r18 B4: first ask among equal plans; follow-up rows for R5 (c), (d), A6's exits | Resolved: one ask, the regions' split; rows are acts or holds (R5 (c) reads a held row as S); A6's exit stands, since case 5 never builds an ask whose rows both hold | no |
| r18 B3: plans and options compare failing acts differently | Resolved: exclusions are fixed, so only an excluded S fails and two failing acts are the same act | no |
| r17 E1, r18 E3: review 16's B3 table | Resolved: an exclusion that varies, case 7 | — |
| r17 E2: equal fewest-step plans | Resolved: two plans only | — |
| r17 E3: note 109's citations | Resolved in `0d04d129` ("note 111 case 6"); item 5's "case 3 needs S out" holds again | — |
| r17 E4: "two that fail are equal" | Resolved (struck) | — |
| r18 E1, E2: trivial asks; loops | Resolved (one ask; case 4's "left in range" is case 7) | — |
| r18 E4: undo drafts | Not resolved: `undo-lessons-tests` changed in `59ac1301`, an ancestor of `f19d1c86`, and the note's case is stale (E1) | yes |
| r18 E5: fragments | Resolved: A8's tail, `ask.py`'s docstring, R5's mechanism sentence and A5's whole first bullet are in §3 | — |

## Checked (holds)

- **Tables inside the scope** (check item 0). Review 5's 2a, review 9's N2 (S dominated), review
  10's U1 and U2, review 11's X1, review 12's W1 and W2 and review 15's B1 example are case 5;
  review 9's N2 (S excluded), review 11's V1 and review 12's B1 table (S in) are case 6; review 17's
  B4 table and note 105 review 20's table are case 3. Each as the note states.
- **Coverage and disjointness.** Every searched position takes exactly one case. Case 2's landing
  is never beaten by the ask (shown above for any number of regions). The ask is never behind
  holding at a reading, so case 6's first branch is reached only where each region's leaf holds.
- **Case 5's worth.** Every case-5 ask is at least as good as the leaf over both at every reading
  and ahead at one, by its condition, and with S in it is at least as good as holding.
- **§3's quotes.** Every span §3 quotes as standing text exists at `0d04d129`: research-asks.md
  A4's banner (across a line break), A5's first bullet, "The unknown names … differ on exactly
  those", A6's "Each of the first two maps …" and its exit, A8's "records that it waits on note 111
  while the status quo runs"; note 105 R4's rule span, mechanism trigger and residual sentence,
  R5 (c) and its mechanism clause, R6's sentence, R7's entry, R8 brief 5's tail; the adopting
  decision's R4 sentence; CLAUDE.md rule 11's two bullets; `ask.py`'s docstring sentence, "A4's
  unseparated pair", "U1's compared options", "both cells of U1 select …, so the unknown decides
  nothing" and "Left unseparated"; `test_ask.py`'s test name.
- **Note 103.** Round 9 was (b), round 10 is (a) (R2). The defect commit carries the defect fixes
  and editorial items on lines it rewrote; the side commit carries one citation item (R3).
- **Note 109.** Its scope agrees with round 10's cases 6 and 7, and its §1 instances with "On the
  cases". §2 item 5's "the restart switches nothing (note 111 case 3 needs S out)" holds.

## Editorial

- **E1. `undo-lessons-tests` (live).** At `f19d1c86` the stored draft is already `59ac1301`'s. U0,
  U1, U2 and U8 fail rows, and U3 ties with U5, U6, U7, U9 and their primed forms ("largest regret
  one node (L+ or L-), tying with U3"). Its exit is the first exit. Under round 10, S = U0 is out
  and C(S) is one tied class, so the case is 3: land one member, stated as one of the class, then
  case 6's tied branch on the restart. The note says "case 2 decides U3, as their stored exits
  ("the derivation decides") say", and the defect commit's body says "E4 (undo drafts: case 2, as
  stored)". `undo-guide` is case 2, U3, as stated. Handed on to the note 110 thread: the stored first
  exit leaves the excluded U0 running where round 10 lands a member.
- **E2. Note 102 "On the cases".** "C(S) is option 2: case 3 lands it" omits case 3's new condition.
  On 102's own A4, U1 = 1 selects option 2 and U1 = 0 option 1. If option 1 is the region's one
  best at U1 = 0, the ask (option 1 there, option 2 at U1 = 1) beats landing option 2, and the case
  is 5, the ask 102 sent. No act changes, since A2's exit comes first.
- **E3. "every ask the construction has built: one proposition or one cut, two cells (note 105
  R4)".** R4's cell form bounds an ask's cells, not the regions of the A4 position it came from (a
  three-region position can still send one indicator). Cite 102's A4 instead: one indicator, two
  readings, two regions.
- **E4. The order of case 1, case 4, the scope check and cases 2 and 3.** The case list runs 1 to 7
  in order, with case 4 fourth. The Scope paragraph checks its conditions "after any measurable
  input is measured (case 4)". Mechanism checks the scope first. A position with a measurable input
  that ranges is then case 7 by Mechanism before case 4 measures it. Case 1's "every option fails a
  constraint row" has no fixed meaning where exclusions vary. State one order, for example 1
  (fixed exclusions), 4, 2, the scope, then 3, 5, 6, with B1's change. Also give `ask.py`'s `next`
  message for case 7 in §3, which is the guiding half W2 asks of the exit.
- **E5. The derivation of "every held leaf … is of the objective kind".** The Why gives only the
  two-class step. Add the rest:
  - with S out, C(S) is nonempty (a dominated S is dominated by an undominated class or a part
    member, and an excluded S has every class) and its classes are traded off at the reading;
  - fixed exclusions remove the "no admissible option" position of review 18's gap A;
  - over two regions the ask is never behind holding, so holding survives it only where each
    region's own leaf holds, which is the objective kind there.
- **E6. Note 109's "case 5's ask and follow-ups"** (question paragraph and §2 item 5). Round 10's
  case 5 has one ask and one re-ask after "not determined", and no follow-up asks. §2 item 5's list
  of routes also omits case 6's unordered branch (B3).

## Handed on

- **E1** to the note 110 thread. Under note 111 round 10, `undo-lessons-tests` is case 3: land one
  member of {U3, U5, U6, U7, U9 and primes}, then case 6's tied branch. Its stored first exit keeps
  the excluded U0 running. Note 111 is not adopted, so nothing is binding yet.
- **B1** to the note 106 thread, for when its draft returns to an A4 with per-family open facts.
  Under round 10 as written that A4 is case 7 by Scope and Mechanism, with O0 running, and case 2
  by the case order. Under B1's fix it is case 2.
