# Theory review 8 of note 111: A4's comparison of options and its exits (round 4, reader B)

- **Reviewer:** thread "Review note 111 round 4 (reviewer B)", reader B of round 4 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 8: reader A of a round takes the first number of the pair, reader B the second.
- **Not read:** reader A's review of this round (review 7).
- **Reviewed:** [note 111](../../theory/111-a4-comparison-exits-resolution.md) and
  [note 109](../../theory/109-held-status-quo-resolution.md) at `18a3d8d9`: round 4's defect
  commit `e7c4eecb` (method (a)) and its side commit `18a3d8d9`.
- **Checked against:**
  - `docs/research-asks.md` A1 to A6 and every draft under `docs/ask-drafts/`;
  - CLAUDE.md rules 1, 2, 9 and 11 to 14; decisions 2026-11-30 "Grade 4's ports pick is ordered,
    with (H) on unmixed signatures (note 104)", "A question a well-defined question can settle goes
    to the researchers" and "Two independent reviewers read each review round of a theory note";
  - notes 46 (§7), 75, 103 (R2, R3), 104 (adopted: §5 and its status line), 105 (§3 items 1 and
    2, R4, R7, R8 brief 5 as round 15 states it) and 107 (R1);
  - reviews 5 and 6 of note 111, finding by finding, and note 105 reviews 27 and 28's handoffs.
- **Method.** [`111-a4-comparison-exits-review-8-check.py`](111-a4-comparison-exits-review-8-check.py)
  (same directory; reads git objects only) prints every quote below, implements round 4's cases 1
  to 7 on finite tables with no families, reruns reviews 5 and 6's tables, and runs the tables of
  B2 with the restart after each answer. I reran §2 by hand on note 102's A4 and on each stored
  draft with an A4.

## Question

Do round 4's changes resolve reviews 5 and 6's B1 to B3 and their editorial items, and note 105
reviews 27 and 28's handoffs? Read fresh, does §2 give the right case on the stored drafts and on
the inputs its rules reach, and does every position with S out and nothing landed get a route
that fits it?

## Verdict

**Fail.** Two blocking findings, neither with a live instance. Five editorial items. Reviews 5 and
6's B1 to B3 are resolved on the tables they gave; B1 here is review 5 and 6 B1's bound left open
for exclusion, and B2 here is their B2 left open where a non-candidate class is traded off with a
candidate at some readings only.

## Blocking findings

**B1. Note 109 §2 item 5 bounds a placement that removes S against domination but not against
exclusion. Where no option is undominated, it lets the removing decision place an option that
fails a constraint row while a feasible option could run, and it says "every placement is
dominated", which is false for an excluded option. With every option excluded (note 111 case 1)
it names the wrong failure. No live instance.**

- **What round 4 says** (check item 1).
  - Note 109 §2 item 5: "it may not be an option that another option of the held decision
    dominates, when an undominated option could run there instead (item 1's argument applies to it
    as to S)". Then: "Where no option is undominated (an unbounded part with no undominated member
    dominating every other option), every placement is dominated, no landing can meet item 2, and
    the choice is stated as a convention with its cost."
  - Note 109 §2 item 2: "Keeping an excluded S breaks a sourced constraint that every candidate
    meets."
  - Note 111, "Exclusions": an option that fails a constraint row "is out, with the row named, and
    is compared with nothing". So an excluded option is never dominated, and the domination bound
    never reaches it.
  - Note 111's Why: "'Never chosen' binds every landing, including one that another decision makes
    when it removes S (note 109 §2 item 5)".
- **The position.** Take `pick-star-ports`' shape: an unbounded part dominating every finite
  feasible option, so no option is undominated, and add one option E that fails a constraint row
  (as an ordered option with a larger refusal set would fail rule 8's `evidence`). Another
  decision removes S. Item 5's first branch does not apply (no undominated option). Its second
  branch allows any placement, "stated as a convention with its cost". Placing E breaks a sourced
  row that every feasible placement keeps, which item 2's argument rejects for S itself (CLAUDE.md
  rule 1). The sentence "every placement is dominated" is false for E, so the derivation that the
  placement "breaks no rule another placement would keep" does not hold for every placement it
  allows.
- **Every option excluded.** Note 111 case 1 holds S, excluded. If another decision removes S
  there, item 5's condition "no option is undominated" holds vacuously, but its parenthetical (an
  unbounded part) does not describe the position, and "every placement is dominated, no landing
  can meet item 2" names the wrong failure: every placement fails a constraint row, and the
  placement should be stated with the row it fails, as case 1 states S's.
- **On `pick-star-ports`.** The stored A4 excludes no option, and its `free_guarantee` says
  every ordered option decodes every step and keeps rule 8's least e, so (H)'s clause meets the
  constraint rows and the interim stands. No act changes.
- **For a pass:** item 5 also bars a placement that fails a constraint row when a feasible option
  could run there (item 2's argument), so the all-dominated branch reads "every feasible placement
  is dominated"; it states the case 1 position (every placement fails a row, stated with the row);
  and §1's derivation for `pick-star-ports` adds that (H)'s clause meets every constraint row.

**B2. Case 5 with S out requires every non-candidate class to be traded off with each candidate
"at every reading". A non-candidate class traded off at some readings and behind at the others
fails that test, so case 6 fires first and the routing sends the position to note 109, whose
premises (no fact separates the candidates; "It is not an ask") are false there. In one table an
ask lands a candidate that dominates S at every answer with nothing ahead of it, which is case 5's
own argument; in another the position is case 7's by case 7's own description. No live
instance.**

- **What round 4 says** (check item 2).
  - Case 5: "or S is out, C(S) is exactly two classes, and every other undominated class is traded
    off with each of them at every reading". Its argument: "no other undominated class is ahead of
    it at the readings the answer leaves".
  - Case 6: "some pair of undominated classes is traded off, however many classes there are".
  - Case 7: "S out with candidates that cases 4 and 5 do not take (an undominated class outside
    C(S) that is not traded off with them at every reading could be ahead of the class an answer
    selects)".
  - The routing: "Only the positions where the objective does not choose among the candidates go
    to note 109: case 6 with S out (candidates traded off, tied, or an unbounded part)".
  - Note 109 §2 item 3: "Which candidate is a choice among undominated options that no fact
    separates"; §3: "It is not an ask. Its answer turns on which criterion is used".
- **Table 2a** (two coordinates; readings r1 and r2 of an open fact; check item 2). S = (0, 0)
  at both. A = (2, 2) at r1, (1, 1) at r2; B the reverse. D = (0.5, 0.5) at r1, (3, −1) at r2.
  A and B dominate S and are unseparated on the fact. D is behind both at r1 and traded off with
  both at r2, so it is undominated, and it is traded off with S at r2, so it is not a candidate.
  C(S) = {A, B}. Case 5 fails (D is not traded off at r1); case 6 fires on A–D; the routing sends
  it to note 109 as a criterion question. Yet the restart after a correct answer is case 2 landing
  A (answer r1) and case 3 landing B (answer r2): an ask on the fact lands a candidate that
  dominates S at every answer, and D is never ahead of the selected class. Case 5's argument holds;
  its condition is stricter than the argument. Note 109 holds the position, permanently if no
  criterion is sourced, with S dominated: review 5 B2's Table 2b defect in a variant.
- **Table 2b** (as 2a, with D = (3, 3) at r1). D is ahead of both candidates at r1, so an answer
  "r1" would land A while D beats it there: holding is right, and case 7's parenthetical describes
  exactly this ("not traded off with them at every reading could be ahead"). But D is traded off
  with both at r2, so case 6 fires before case 7, and the routing again sends it to note 109,
  where the fact that separates the candidates is called absent and the ask question that case 7
  holds is lost.
- **The same with an unbounded part.** Case 5 also requires "No unbounded part remains", while
  case 3 lands its candidate beside a part whose members do not dominate S (review 6, checked).
  With S out, C(S) two classes, and a part whose members are traded off with each candidate at
  every reading, case 6 fires on the part and the position goes to note 109 by the same route.
- **For a pass:** with S out, decide cases 5 and 7 before case 6's trade-off clause when the
  trade-off involves a class outside C(S), and state case 5's condition as its argument needs it
  (at each reading, no class outside C(S), and no member of a remaining part, is ahead of the
  candidate that reading selects), with the rest going to case 7; or keep the order and state, in
  the routing and in note 109, that these positions are case 7's (a fact separates the
  candidates) and not a criterion question. Rerun Tables 2a and 2b and reviews 5 and 6's tables.

## Earlier findings (reviews 5 and 6 of note 111, and note 105's handoffs), one by one

| Finding | Status in round 4 | Live? |
|---|---|---|
| r5 B1, r6 B1: unbounded placement when another decision removes S | Resolved for domination. Review 6's Z = (1, 0) is barred (X is undominated and could run); a placement of X or Y makes S undominated, so the restart is case 6 with S in a class and switches nothing, as item 5 says. Review 5's D = (2, 1) in a case 5 position is barred by note 111's Why ("binds every landing"), though the bound is written in note 109, outside its own scope there (E3). `pick-star-ports` derived as the all-dominated exception. Left open for exclusion: B1 here | no act changes |
| r5 B2, r6 B2: S-out routing with three or more classes | Resolved on the tables given: review 5's 2a is case 7, its 2b case 5 (the ask); review 6's three classes with S excluded are case 7, and over a measured input case 7 measures. Note 109's list no longer names more than two classes, and the Why is rewritten. Left open where an outside class is traded off at some readings only: B2 here | no |
| r5 B3, r6 B3: no feasible option | Resolved: case 1, first in order, restarts at A1 (or A2 for a row's source), S runs excluded and stated, and note 109 says it is not its question. Reviews 5 and 6's all-excluded table computes case 1 | no |
| r5 E1: "a best member" | Resolved in "Families"; the `lesson-refusal-cap` line still has the old wording (E2) | — |
| r5 E2, r6 E4: regime-l's stale row; O1 against the other rows | Resolved: the stored row is called stale and O1 is shown against the seven other constraint rows, which the stored draft lists | — |
| r5 E3: case 2's (now 3's) dead clause | Resolved: dropped from case 3. The same clause was also dropped from case 5, where it was not dead (E1) | — |
| r5 E4, r6 E5: note 103 R3 in note 109's commit | Resolved going forward: round 4 splits defect and side fixes into two commits and cites R3 for that | — |
| r6 E1: `pick-star-ports` "so that clause runs" | Resolved: "once the translate stage carries out note 104 §6 … until then the set pick still runs", matching note 104's status line and note 109 §1 | — |
| r6 E2: tied class a fact separates | Resolved: the clause is gone with the routing rewrite | — |
| r6 E3: the Why on case 6 (now 7) | Resolved: case 7's Why names more than two classes and an outside class that could beat a candidate | — |
| Note 105 r27, r28: "At one point" against brief 5 | Resolved: the point, the per-context comparison, the aggregate exception and the ordered block are brief 5's words. I checked that the block's "at least as good" is transitive and that two options at least as good as each other on a block are equal there, so "ahead", "equal" and "traded off" partition each point | — |
| Note 105 r27, r28: drafts that wait on note 111 | Resolved: §3 lists the two conditions and says none holds; every stored draft's A4 has an empty `unseparated` list, and none has an A5 | — |

## Checked (holds)

- **The stored drafts under round 4** (by hand from the stored A1 to A4):
  - note 102: A2's exit under note 105 R1 and R3; on its own A4, options 3 and 4 out, C(S) =
    {option 2}, case 3 lands it, the restart stops at A2's exit;
  - `pick-set-or-ordered`: one undominated option, case 2;
  - `pick-fixed-ports`: (H) dominates every other ordered option, case 2;
  - `pick-star-ports`: (O_L) is an unbounded part, its records drop every finite ordered option,
    S is dominated, C(S) is the part's members: case 6, S out, note 109's scope;
  - `pick-reading`: form refusal (S's `evidence` value is not stored), no case;
  - `lesson-refusal-cap`: S excluded, the finite bounds one tied class: case 3 narrowed;
    superseded by the second-exit landing after note 68 §5;
  - `regime-l-terminal-value`: O0 fails `discount` (note 46 §7's clause struck for regime L),
    O1 meets the other seven rows: case 2, as the regime-L decision landed;
  - `carrier-per-act`: one tied class, S in it: case 6;
  - `pick-mixed-signatures`, `carry-learning-cost`, `pick-star-size-bound`,
    `puzzle-set-standard`: no A4.
- **Case order.** Case 1 before case 2, so an all-excluded set never reaches a comparison. Cases
  4 and 5 now come before case 6, so review 5's Table 2b (D traded off with both candidates at
  every reading) is asked, not held. Case 4 before case 5 keeps a flip in a measured input from
  being asked (CLAUDE.md rule 9, note 107 R1).
- **Case 5 with S out and the outside class traded off at every reading.** The selected class
  dominates S (or, with S excluded, every undominated class is a candidate and there is no
  outside class), and no outside class is ahead of it at any reading, so every determined answer
  improves on holding. The not-determined row's follow-up is CLAUDE.md rule 2's.
- **Note 109 §2 item 5 with undominated options.** The placement is undominated and therefore
  feasible (undominated classes are formed from the options that pass every row), so the restart
  has S undominated and feasible, and no case lands on it (case 3 needs S out).
- **Method and commits.** Round 4 is method (a), alternating with round 3's (b) (note 103 R2).
  The defect commit holds the defect fixes and note 105's handoffs; the side commit holds r5 E1,
  E2, r6 E1, E4, and names the items resolved on rewritten lines (note 103 R3).

## Editorial (no change to an act on a stored case)

- **E1. Case 5 and its Why say an answer lands "a candidate class that dominates S" and "an option
  that dominates S, as case 3 does".** With S excluded, C(S) is every undominated class, and an
  excluded option is "compared with nothing", so no class dominates it. Round 3 read "dominates S
  or meets the constraint S fails"; the defect commit dropped the clause from case 5 along with
  case 3's (review 5 E3), where in case 5 it was reachable, and the commit body does not list it.
  Restore it in case 5 and in the Why's "Cases 4 and 5 with S out".
- **E2. `lesson-refusal-cap`: "(an infinite family whose U is one tied class, so a best
  member)".** "Families" now says such a U "enters as one undominated class of tied members (a best
  member when it has one member)", and the same line goes on to case 3 with a tied class. Write
  "so one class of tied members".
- **E3. Where item 5's bound lives.** A removal can come at any held position (case 1, case 4's
  pending measurement, case 5's pending ask, case 7), and review 5's B1 table was a case 5 position.
  Note 111's rule text ("What runs") states no bound; its Why points to note 109 §2 item 5, whose
  status line limits note 109 to case 6 with S out and case 3's tied class, and whose item 5 says
  "which one is the choice this note holds (§3)", true only in that scope. State the bound in
  "What runs" (with B1's exclusion clause) and keep item 5 as its derivation. Also in item 5,
  "note 111 case 3 needs S dominated" should read "needs S out (dominated or excluded)".
- **E4. Case 4's first branch, "exactly two undominated classes are unseparated"**, can be read as
  allowing further classes; case 5's matching branch says "exactly two undominated classes remain".
  Use case 5's wording.
- **E5. Exclusion of a family's members.** "Exclusions" and the mechanism check each option
  against every constraint row, but a family's members are checked by a condition on its
  parameters (a size bound under rule 9 would exclude (O_L) past it, which is
  `pick-star-size-bound`'s restart). Say that a family's exclusions are recorded as a stated
  condition on its parameters, as its domination records are, and that U is taken over the members
  that pass.

## Handed on

None. B1 and B2 change no act on a stored draft, and note 104's adopted interim stands ((H)'s
clause meets every constraint row of `pick-star-ports`).
