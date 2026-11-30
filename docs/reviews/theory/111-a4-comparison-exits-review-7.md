# Theory review 7 of note 111: A4's comparison of options and its exits (round 4, reader A)

- **Reviewer:** thread "Review note 111 round 4 (reviewer A)", reader A of round 4 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 7: reader A of a round takes the first number of the pair.
- **Not read:** reader B's review of this round (review 8).
- **Reviewed:** [note 111](../../theory/111-a4-comparison-exits-resolution.md) and
  [note 109](../../theory/109-held-status-quo-resolution.md) at `18a3d8d9`: round 4's defect
  commit `e7c4eecb` (method (a) of note 103 R2) followed by its side commit `18a3d8d9` (R3).
- **Checked against:**
  - `docs/research-asks.md` A1, A4 (its three exits, as written) to A6; every draft under
    `docs/ask-drafts/`;
  - CLAUDE.md rules 1, 2, 9 and 11 to 14; decisions 2026-11-30 "Grade 4's ports pick is ordered,
    with (H) on unmixed signatures (note 104)" and "Two independent reviewers read each review
    round of a theory note";
  - notes 46 (§7), 75, 103 (R2, R3), 104 (adopted: status line, §§5, 6), 105 (§3 items 1 and 2,
    R4, R6 to R8, brief 5's round-15 per-point test) and 107 (R1);
  - reviews 5 and 6 of note 111, finding by finding, and note 105 reviews 27 and 28's handoffs.
- **Method.** [`111-a4-comparison-exits-review-7-check.py`](111-a4-comparison-exits-review-7-check.py)
  (same directory; reads git objects only) prints every quote below, implements §2's cases 1 to 7
  on finite tables, reruns reviews 5 and 6's tables under round 4, and runs this review's tables
  T1 and T2. I reran §2 by hand on note 102's A4 and on each stored draft with an A4.

## Question

Are B1 to B3 of reviews 5 and 6 and their editorial items resolved as the governing texts
require? Read fresh, does round 4 give the right case on the stored drafts and on the inputs its
rules reach, and does each position with S out and nothing landed reach a route whose derivation
holds there?

## Verdict

**Fail.** Three blocking findings, none with a live act change. Three editorial items. Every
finding of reviews 5 and 6 is resolved in what it asked; B1 and B2 here are on the new text that
resolves r5/r6 B1 and B2, at positions those reviews' tables did not reach.

## Blocking findings

**B1. Note 109 §2 item 5 bounds the setting placed when S is removed by dominance only. An option
that fails a constraint row is "compared with nothing" (note 111, "Exclusions"), so no option
dominates it, and the all-dominated exception ("every placement is dominated … the choice is
stated as a convention") lets the removing decision place an excluded option while feasible
options exist. Note 109 §2 item 2 makes the same argument against keeping an excluded S that item
5 omits for a placement. No live instance.**

- **What round 4 says** (check item 1).
  - Item 5: "it may not be an option that another option of the held decision dominates, when an
    undominated option could run there instead … Where no option is undominated (an unbounded part
    with no undominated member dominating every other option), every placement is dominated, no
    landing can meet item 2, and the choice is stated as a convention with its cost."
  - Item 2: "Keeping an excluded S breaks a sourced constraint that every candidate meets."
  - Note 111 "Exclusions": "An option that fails one is out, with the row named, and is compared
    with nothing."
- **The position T3** (check item 1). S dominated; an unbounded part (P_L), each member below the
  next, every member feasible and dominating S; an option X that fails a constraint row. No option
  is undominated. Another decision removes S. Item 5's first sentence bars only a setting another
  option dominates, which X is not; its second applies only where undominated options exist; the
  exception says every placement is dominated, which X is not, and lets the choice be "a
  convention with its cost". Placing X breaks a sourced row that every P_L meets: the act item 2
  rules out for S.
- **The all-excluded removal.** The exception's parenthetical names only an unbounded part, but a
  removal in case 1's position (every option fails a row) also has no undominated option; every
  placement then fails a row, which item 5 neither states nor routes (case 1 says "This is not
  note 109's question", yet item 5 is where a removal's placement is bounded).
- **On `pick-star-ports`.** The stored A4 records no option failing any of its constraint rows
  (`evidence`, `functional-foils`, `offers`, `player-commits` and the others), and its derivation
  compares the ordered options with one another; the interim (H) is one of them. No act changes.
- **For a pass:** item 5 bars a placement that fails a constraint row some placeable option meets
  (item 2's argument), the exception reads "every feasible placement is dominated", and a removal
  where no option is feasible says that every placement fails a row, names it, and keeps case 1's
  route (restart at A1 or A2).

**B2. Case 6 fires on any traded-off pair of undominated classes, so with S out it also takes
positions where C(S) is two classes unseparated on an open fact and the traded-off pair involves a
class outside C(S). The routing paragraph and note 109's scope describe case 6 with S out as
"candidates traded off, tied, or an unbounded part", and send it to note 109, whose §2 item 3
("a choice among undominated options that no fact separates") and §3 ("Its answer turns on which
criterion is used") do not hold there. In T1 an ask is safe at every answer by case 5's own Why
and is not built; in T2 holding is right but the reason is case 7's, not note 109's. No live
instance.**

- **What round 4 says** (check item 2).
  - Case 5 (S out): "C(S) is exactly two classes, and every other undominated class is traded off
    with each of them at every reading". Its Why: "no other undominated class is ahead of it at the
    readings the answer leaves (each is traded off with it there), so the ask is at least as good
    as holding at every answer".
  - Case 6: "some pair of undominated classes is traded off, however many classes there are".
  - Routing: "Only the positions where the objective does not choose among the candidates go to
    note 109: case 6 with S out (candidates traded off, tied, or an unbounded part)". Note 109's
    scope sentence says the same.
- **T1** (two coordinates, readings r1 and r2 of an open fact). S = (0, 0) at both; A = (3, 3),
  (1, 1); B = (1, 1), (3, 3); D = (2, 2), (4, −1). A and B dominate S and are unseparated on the
  fact; D does not dominate S; D is behind A at r1 and traded off with it at r2, ahead of B at r1
  and traded off with it at r2. Classes A, B, D; C(S) = {A, B}. Case 5 needs D traded off with
  each at every reading, which fails at r1; case 6 fires (A–D traded off), and the position goes
  to note 109. But the answer r1 selects A, and no option is ahead of A at r1; r2 selects B, and
  no option is ahead of B at r2. By case 5's own Why the ask is at least as good as holding at
  every answer, and every determined answer lands an option that dominates S. The condition
  "traded off … at every reading" is stricter than the Why it implements ("no other undominated
  class is ahead of it at the readings the answer leaves"), which is review 5 B2b's defect at a
  new position.
- **T2.** As T1 with D = (4, 4), (−1, −1) and E = (5, 0), (−1, −1). D and E do not dominate S;
  D is unseparated with A and B; D and E are traded off. Case 6 fires on the D–E pair and the
  position goes to note 109. Holding is right (at r1, D is ahead of A, which the answer would
  land), but that is case 7's stated reason ("an undominated class outside C(S) … could be ahead
  of the class an answer selects"), and case 7 is not reached because case 6 comes first. Note
  109's premises fail: the candidates A and B are separated by a fact, and the objective chooses
  between them at each reading.
- **For a pass:** with S out, case 6 keys on C(S) (a traded-off pair within C(S), a tied
  candidate class, or a candidate in an unbounded part), and a traded-off pair outside C(S) is
  sorted by cases 4, 5 and 7; and case 5's S-out condition states the Why's test (at each reading,
  no undominated class is ahead of the class the cut selects there), or the note derives why the
  stricter test is needed.

**B3. For a tied class, the reasons given for holding are false. Case 6's "no option is best under
every criterion of note 105 §3 item 2" fails for its own tied-class branch: tied members are equal
at every reading, so every member is a best act under every criterion. Note 109 takes "the choice
within a tied class its case 3 narrows to" and "tied" case-6 positions, but its §2 item 3 (two
criteria "pick single, different candidates") and §3 ("Its answer turns on which criterion is
used, so it fails the clarity test") cannot hold where every criterion ranks the candidates equal.
No live instance (`lesson-refusal-cap`, the one stored tied narrowing, is superseded).**

- **What round 4 says** (check item 2).
  - Case 6: "or one undominated class remains with several tied members … This is the exit's
    reason: no option is best under every criterion of note 105 §3 item 2".
  - Case 3: "With tied members, the decision is narrowed to the class … the choice among its
    members is the first exit's (the objective does not rank them); nothing is landed, and S
    runs." The routing sends it to note 109.
  - Note 109 §3's permanent hold "keeps the one act that no criterion … prefers to any candidate
    … for want of a sourced rule to pick a candidate".
- **Why it matters.** The governing reason for a tie is `research-asks.md` A4's first exit, which
  the note cites for the infinite case: "the objective does not rank this decision … The pending
  decision becomes the objective itself". That is a reason for restarting on the objective, not a
  disagreement among criteria. With S out and a tied candidate class, every criterion ranks each
  member at least as high as every option and S below it, so note 109's derivation, which rests on
  criteria disagreeing, does not reach the position, and its cost statement names the wrong
  missing thing (a criterion rather than the objective's refinement, as note 68 §5's narrower
  range was for `lesson-refusal-cap`). Whether S should keep running over a tied class that every
  criterion ranks above it is then not derived anywhere.
- **For a pass:** state the tied-class reason from A4's first exit text in case 6 and in note 109,
  and either derive from it that S runs meanwhile (with the cost: every member dominates S) or
  take the tied positions out of note 109's scope with their own route.

## Earlier findings (reviews 5 and 6 of note 111), one by one

| Finding | Status in round 4 | Live? |
|---|---|---|
| r5 B1, r6 B1: placement unbounded when S is removed | Resolved for dominance: item 5 bars a dominated placement while an undominated option could run, places one of the undominated options where any exist (r6 B1's X/Y table: the restart with X as S is case 6 with S feasible, so the placement switches nothing), and derives `pick-star-ports` as the all-dominated exception; note 111's Why says "never chosen" binds the landing. Exclusion is not covered: B1 here | no act change |
| r5 B2, r6 B2: S-out routing with three or more classes | Resolved at the tables raised: r5 2a is case 7 (held), r5 2b is case 5 (ask), r6 B2's three classes with S excluded is case 7; the routing names each case's own route, and note 109's list drops "more than two classes". Case 6 still takes S-out positions with a traded-off pair outside C(S): B2 here | no |
| r5 B3, r6 B3: no feasible option | Resolved: case 1 restarts at A1 (or A2), S runs, excluded, stated; "not note 109's question" | no |
| r5 E1: "a best member" | Resolved: "enters as one undominated class of tied members (a best member when it has one member)" | — |
| r5 E2, r6 E4: regime-l's stale row; O1's other rows | Resolved: the stored row is called stale; O1 is shown against the seven other constraint rows | — |
| r5 E3: case 2's dead clause | Resolved by the rewrite (case 3 no longer carries it) | — |
| r5 E4, r6 E5: note 103 R3 in note 109's commit | Round 4 cites R3 for the defect/side split only and keeps the two commits apart | — |
| r6 E1: `pick-star-ports`' present tense | Resolved in the main clause ("once the translate stage carries out note 104 §6 that clause runs … until then the set pick still runs"); the preceding "is removed" is E3 here | — |
| r6 E2, E3 | Resolved by the rewrite (the clause and the Why sentence are gone) | — |
| note 105 r27/r28 handoff: "At one point" states brief 5's test | Resolved for dominance: the per-point, per-context and ordered-block tests match R8 brief 5's text; the link to pair kinds over readings is E1 | — |
| note 105 handoff: §3 lists the drafts that wait | Resolved: none waits today. Checked: no stored A4 lists an unseparated pair (every `unseparated` field is empty) and no draft reaches A5 | — |

## Checked (holds)

- **Stored drafts under round 4** (by hand): note 102: options 3 and 4 out, C(S) = {option 2},
  case 3 lands it, the restart stops at A2's exit; `pick-set-or-ordered`: case 2;
  `pick-fixed-ports`: (H) dominates, case 2; `pick-star-ports`: an unbounded part, no undominated
  option, case 6, the interim placed under item 5's exception; `pick-reading`: form refusal (S's
  `evidence` value not stored); `lesson-refusal-cap`: case 3 tied, superseded by the case-2
  landing after note 68 §5; `regime-l-terminal-value`: O0 out by `discount`, case 2 decides O1;
  `carrier-per-act`: one tied class with S in it, case 6; review 20's S, D, E: case 3 lands D,
  the restart is case 6 with D running.
- **Case order.** Case 1 precedes everything and needs no class. Case 3 never lands past a part
  member (a member that dominates S is in C(S)). Cases 4 and 5 now come before case 6, so a
  traded-off outside class no longer blocks the ask when it is traded off at every reading
  (r5 2b). Case 4 precedes case 5, so a flip in both a fact and an input is measured first
  (CLAUDE.md rule 9, note 107 R1).
- **"At one point" against brief 5.** Same scope (points, contexts within a row, a sourced order
  as a block). The ordered-block relation is antisymmetric and transitive (a strict row win at
  every context cannot be reversed by an earlier or later row), so the closure under transitivity
  in "Undominated classes" is well defined.
- **Note 103.** Round 3 was method (b); round 4 is (a), as the status line says (R2). The defect
  commit and the side commit are separate, and each body lists what it carries (R3).
- **Note 109 §2 item 5's undominated branch.** A placed undominated option is feasible and not
  dominated, so case 3 cannot fire on the restart and the placement decides nothing between the
  undominated options (r6 B1's table reruns to case 6 with S feasible).

## Editorial (no change to an act on a stored case)

- **E1. Instances: coordinates or points.** "Coordinates" lists each operating-point instance as a
  coordinate "at one reading"; "At one point" makes a point "a reading at an operating-point
  instance" and defines ahead, equal and traded off per point, while "Pair kinds" are stated per
  reading. Dominance comes out the same either way, but with two operating-point instances a pair
  ahead at one instance and behind at the other is traded off as coordinates and undefined per
  reading as points. Say that at a reading X is at least as good when it is at least as good at
  each of its points (which is the Coordinates bullet), so the two bullets read as one test. No
  stored draft has two operating-point instances.
- **E2. Case 4's first branch** reads "exactly two undominated classes are unseparated", which
  also parses as "exactly two of the classes are unseparated". Case 5's "exactly two undominated
  classes remain" is the intended reading; use it.
- **E3. `pick-star-ports`: "S, the set pick, is removed by note 104's landing".** By "What runs",
  removal happens at the commit that changes the landing places, which is §6's translate-stage
  fix, not yet made (the same sentence says "until then the set pick still runs"). Write "will be
  removed when … §6 is carried out".

## Handed on

None. Note 104's adopted interim stands under B1's fix (the stored A4 excludes no `pick-star-ports` option).
