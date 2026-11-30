# Theory review 10 of note 111: A4's comparison of options and its exits (round 5, reader B)

- **Reviewer:** thread "Review note 111 round 5 (reviewer B)", reader B of round 5 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 10: reader A of a round takes the first number of the pair, reader B the second.
- **Not read:** reader A's review of this round (review 9).
- **Reviewed:** [note 111](../../theory/111-a4-comparison-exits-resolution.md) and
  [note 109](../../theory/109-held-status-quo-resolution.md) at `0f565d1f`: round 5's defect
  commit `e7fae9a6` (method (b) of note 103 R2, the cases rederived) followed by its side commit
  `0f565d1f` (R3).
- **Checked against:**
  - `docs/research-asks.md` A4 (its three exits, as written), A5 and A6; every draft under
    `docs/ask-drafts/`;
  - CLAUDE.md rules 1, 2, 9 and 11 to 14;
  - notes 46 (§7), 68 (§5), 75, 103 (R2, R3), 104 (adopted: status line, §5), 105 (§3 items 1 and
    2, R4, R7, R8 brief 5 as round 16 states it; adopted at `b8c177a0` after the reviewed head,
    with no change to its text) and 107 (R1);
  - reviews 7 and 8 of note 111, finding by finding.
- **Method.** [`111-a4-comparison-exits-review-10-check.py`](111-a4-comparison-exits-review-10-check.py)
  (same directory; reads git objects only; about 90 s) prints every quote below, implements round
  5's cases on finite tables (readings over an open fact f and a measured input x; no infinite
  family), reruns the tables of reviews 5 to 8, and runs two exhaustive searches: which of cases
  4, 5 and 6 fire on every table of three options with two coordinates and values 0 to 2 (four
  shapes of reading set), and, with S in, which tables round 5 sends to case 6 or 7 while an ask
  passes the test round 5 gives case 5 with S out. I reran §2 by hand on note 102's A4 and on each
  stored draft with an A4, and checked the unbounded-part clauses of cases 2 to 7 by hand.

## Question

Do round 5's rederived cases resolve reviews 7 and 8 (B1: the placement bound against exclusion;
B2: case routing with S out; B3: the reason for a tied class; the editorial items)? Are cases 4
to 6 disjoint, as round 5 now states, and is every position given a case whose reason holds
there? Read fresh, do both notes give the right act on the stored drafts?

## Verdict

**Fail.** Three blocking findings, none with a live instance (no stored A4 lists an unseparated
pair or a tied candidate class with S out). Two editorial items. Every finding of reviews 7 and 8
is resolved in what it asked except r7 B3's derivation of the act meanwhile (B3 here).

## Blocking findings

**B1. Cases 4 and 5 are not disjoint. A pair whose flipping readings differ in both an open fact
and a measured input meets both conditions, and round 5 dropped the order ("Taking the first that
applies") that sent such a pair to case 4. The note now says "their order does not matter", so the
tool has no case to compute there, and the route that kept a flip in a measured input from being
asked (CLAUDE.md rule 9, note 107 R1) is gone. No live instance.**

- **What round 5 says** (check item 1).
  - "Cases 1 to 3 are taken first, in order. After them, cases 4 to 6 have disjoint conditions, so
    their order does not matter; case 7 takes what is left."
  - Pair kinds: "The derivation names what the readings differ in: an open fact, a measured input,
    or both."
  - Case 4: "The pair is unseparated over a measured input, and either …". Case 5: "The same
    conditions as case 4, with the pair unseparated on an open fact."
  - Round 4 read "Taking the first that applies", and review 8 checked: "Case 4 before case 5
    keeps a flip in a measured input from being asked (CLAUDE.md rule 9, note 107 R1)."
- **The search** (check item 1). Over S, A and B with two coordinates and values 0 to 2:
  - readings that differ in the fact only: cases 4 to 6 never overlap (case 5 on 72,270 tables);
  - in the input only: likewise (case 4 on 72,270);
  - where the fact and the input move together, {(f0, x0), (f1, x1)}: all 72,270 of those
    positions fire both 4 and 5. Example: S = (0, 0) at both; A = (0, 0), (0, 1); B = (0, 1),
    (0, 0). A and B are unseparated, and the flipping readings differ in both;
  - over the product {f0, f1} × {x0, x1} (one coordinate): 176,054 tables fire both, 15,804 fire
    case 4 alone and 15,804 case 5 alone.
  Case 6 never overlaps 4 or 5, with S in or out. 4/5 against 6 is disjoint, and 7 is the rest.
- **Why it matters.** Case 5 on such a pair builds an ask whose answer about the fact does not
  separate the pair (the flip also runs along the input), or asks about a pair that the project's
  own data would separate, which rule 9 and note 107 R1 keep out of an ask. Round 4's order gave
  the right route; round 5's disjointness claim removes it without a replacement.
- **For a pass:** state case 5's condition as a pair unseparated on an open fact alone (the
  flipping readings differ in no measured input), with "both" going to case 4 (measure first, then
  restart); or restore case 4 before case 5 and drop "their order does not matter" for that pair.
  Either way, keep the disjointness sentence true.

**B2. With S in, cases 4 and 5 still require "exactly two undominated classes remain", while
round 5 rederived the S-out branch from the test its argument needs (at each reading nothing
remaining is ahead of the class that reading selects). With S in and a third class that is never
ahead of the selected class, an ask on the fact between S's class and one other class lands an
option that dominates S on the readings the answer leaves, or keeps S, at every answer; yet round
5 sends the position to case 6 (if any pair is traded off) or case 7 (if none), and neither
case's stated reason holds there. No live instance.**

- **What round 5 says** (check item 2).
  - Case 4 (and 5 by reference): "either (S in) exactly two undominated classes remain, S feasible
    and in one of them, and no unbounded part remains; or (S out) C(S) is exactly two classes …
    and at each reading no remaining option or part member is ahead of the selected candidate."
  - Its Why: "Cases 4 and 5 with S out extend the same argument to two candidates, by the test the
    argument needs: at each reading nothing remaining is ahead of the selected candidate, so the
    answer lands an option that improves on S and that nothing beats at the readings it leaves".
  - Case 6 with S in: "some pair of undominated classes is traded off"; reason: "no option is
    best under every criterion of note 105 §3 item 2".
  - Case 7: "more than two undominated classes (S in) … with no traded-off pair among them";
    reason: "one cut among more than two classes, which can return rows that disagree (note 105
    D4)".
- **Table U1** (review 8's Table 2a with S given A's values, so S is in). Readings f0, f1 of an
  open fact. S = (2, 2), (1, 1); B = (1, 1), (2, 2); D = (0.5, 0.5), (3, −1). S and B are
  unseparated on the fact; D is traded off with both at f1 and behind both at f0, so all three are
  undominated. Round 5: case 6 (S–D traded off), the first exit. An ask on the fact: answer f0
  keeps S (case 2 on the restart: S is ahead of B and D); answer f1 lands B (case 3: B dominates S
  there and D, traded off with S, is not a candidate); not determined keeps S (A6). At no answer
  is an option ahead of the one kept or landed. The choice the ask makes (S or B) needs no
  criterion between traded-off options, which is case 6's reason; D's trade-off is with options
  the ask never has to rank against D.
- **Table U2** (three classes pairwise unseparated, S in). S = (2, 2), (1, 1); B = (1, 1), (3, 3);
  D = (1.5, 1.5), (2, 2). Round 5: case 7. The ask on the fact keeps S at f0 (S ahead of both) and
  lands B at f1 (case 2 on the restart: B ahead of both). One cut, two selected classes, and no
  row returns an option another beats, so case 7's reason (D4) does not hold.
- **The search.** Over S, B and D with two coordinates, values 0 to 2 and two readings of a fact:
  76,148 tables have S in, three classes, and an ask between S and one class that passes case
  5's S-out test; round 5 sends 70,672 to case 6 and 5,476 to case 7.
- **Why it matters.** With S in, holding S is A6's act and S is undominated, so nothing is
  stranded; but the position is one an ask can improve at some answer and worsen at none, which
  is the ground round 5 gives for asking with S out, and refusing it needs a reason (CLAUDE.md
  rule 2: a decision a well-defined question can clear up goes to the researchers). The case 6
  route for U1 can end in a permanent first exit with S running where the fact, if f1, makes B
  better than S under every criterion.
- **For a pass:** state the S-in branch by the same test (S's class and one other class
  unseparated on the fact, and at each reading no remaining class or part member ahead of the class
  that reading selects), with the trade-off and more-than-two-classes clauses of cases 6 and 7
  taking only what that test leaves; or derive why S in needs the stricter condition and state it
  in the Why. Rerun U1, U2 and the tables of reviews 5 to 8.

**B3. With S out and a tied candidate class (case 3's narrowing, case 5's tied side), the note
keeps S running while the objective is refined, and states the cost, but derives no reason to
keep S. Note 109 §2 items 1 and 2 say keeping a dominated or excluded S is worse than landing any
candidate; the reason note 109 gives for not landing one (item 3: two criteria pick different
candidates) cannot hold for tied members, which every criterion ranks equal and above S. Review 7
B3's "For a pass" asked to "derive … that S runs meanwhile"; round 5 moved the tied positions out
of note 109 and gave them their own route, but the act on that route is stated, not derived. No
live instance (`lesson-refusal-cap`, the one stored tied narrowing, is superseded).**

- **What round 5 says** (check item 3).
  - Case 3: "With tied members, the decision is narrowed to the class, recorded the same way, and
    the choice among its members goes to case 6's tied branch."
  - Case 6: "For tied members, every criterion ranks them equal: in A4's words, 'the objective
    does not rank this decision where the game runs', so what is missing is a refinement of the
    objective … not a criterion."
  - Routing: "case 6's tied branch restarts on a refinement of the objective, with the stated cost
    that every tied member dominates S, or meets the constraint S fails".
  - Note 109 §2 item 1: "Keeping a dominated S is never better than landing a member of C(S)";
    item 2: "Keeping an excluded S breaks a sourced constraint that every candidate meets"; item
    3: "Which candidate is a choice among undominated options that no fact separates. With no
    sourced criterion it is not determined: two of Milnor's criteria pick single, different
    candidates".
  - Note 109 §2 item 5 lets a removing decision place a tied member "meanwhile … without a source
    and stated as such".
- **The gap.** A4's first-exit text says the objective does not rank the members and that the
  objective becomes the pending decision; it says nothing about S, which in A4's own first exit is
  feasible and undominated. That every member ties is a reason not to call one of them decided,
  not a reason to keep an option that every member beats under every criterion (and, with S
  excluded, that breaks a sourced row every member meets). The note's general reason for keeping
  a dominated S, that choosing among undominated options needs a source (note 105 §3 item 2, note
  109 item 3), rests on criteria disagreeing, and among tied members none does. Item 5 already
  accepts an unsourced placement of a tied member when S is removed, so the note does not hold
  such a placement to be barred.
- **For a pass:** either derive from a governing text why S, dominated or excluded, keeps running
  over a tied candidate class while the objective is refined (and say why item 5's unsourced
  placement is allowed only on removal), or state the act that replaces S there (for example,
  any member, recorded as case 3's switch with the choice among members still open on the
  refinement) and carry it into note 109 §2 item 5's tied clause and the routing paragraph.

## Earlier findings (reviews 7 and 8 of note 111), one by one

| Finding | Status in round 5 | Live? |
|---|---|---|
| r7 B1, r8 B1: placement bound against exclusion; the all-excluded removal | Resolved. "What runs" states the bound (no excluded placement while a feasible option could run; no dominated one while an undominated one could), the all-dominated branch reads "every feasible option is dominated", and the all-infeasible removal is stated with the row it fails and keeps case 1's route. Note 109 §2 item 5 derives it from items 1 and 2. Review 7's T3 (part plus an excluded X) now bars X. `pick-star-ports`: (H)'s clause meets the draft's rows by its free guarantee, which I read in the stored A4 | no |
| r7 B2, r8 B2: case 6 fired on a traded-off pair outside C(S) | Resolved. Case 6 with S out keys on C(S). Reruns: r7 T1 case 5, r7 T2 case 7, r8 2a case 5, r8 2b case 7; r5 2a case 7, r5 2b case 5; r6 B2 case 7; r6 B1 case 6 (S in), all-excluded case 1. Note 109's scope and question now take only case 6 with S out on traded-off candidates or a part member. The S-in branch was not rederived by the same test: B2 here | no |
| r7 B3: the reason given for a tied class | The reason is now A4's first-exit text, and tied positions leave note 109's scope with their own route. The act on that route (S runs) is stated with its cost, not derived: B3 here | no |
| r7 E1: instances as coordinates or points | Resolved: "At a reading, X is at least as good as Y when it is at least as good at each of the reading's points" | — |
| r7 E2, r8 E4: case 4's "exactly two … are unseparated" | Resolved: "exactly two undominated classes remain" | — |
| r7 E3: `pick-star-ports` "is removed" | Resolved: "will be removed when note 104 §6 is carried out" | — |
| r8 E1: "or meets the constraint S fails" | Resolved in cases 3 and 5 and in the routing paragraph | — |
| r8 E2: `lesson-refusal-cap` "a best member" | Resolved: "one class of tied members" | — |
| r8 E3: where the bound lives; "case 3 needs S dominated" | Resolved: the bound is in "What runs"; item 5 reads "needs S out" and names each held position's own route | — |
| r8 E5: exclusions of a family's members | Resolved: "A family's members are checked by a stated condition on its parameters …, and U is taken over the members that pass" | — |

## Checked (holds)

- **Stored drafts under round 5** (by hand): note 102: options 3 and 4 out, C(S) = {option 2},
  case 3 lands it, the restart stops at A2's exit; `pick-set-or-ordered`: case 2;
  `pick-fixed-ports`: (H) dominates, case 2; `pick-star-ports`: (O_L) an unbounded part whose
  members are candidates, case 6 with S out, note 109's scope; the interim is item 5's
  all-dominated branch and is feasible; `pick-reading`: form refusal (S's `evidence` value is not
  stored); `lesson-refusal-cap`: S excluded, one tied class, case 3 narrowed, superseded by the
  case 2 landing after note 68 §5; `regime-l-terminal-value`: O0 fails `discount`, case 2 decides
  O1; `carrier-per-act`: one tied class with S in it, case 6 with S in; review 20's S, D, E: case
  3 lands D, the restart is case 6 with S in. No stored A4 lists an unseparated pair and none has
  an A5 or A6, so §3's "no stored draft is in either position today" holds, and brief 5 fails none
  of them for D4 or an excluded status quo.
- **Cases 4 and 5 against 6, and case 7** (check item 1, and by hand for parts). With S in, 4 and
  5 need exactly two classes and no part, which excludes each of case 6's S-in clauses; with S
  out, they need C(S) two unseparated classes with no part member, which excludes case 6's S-out
  clauses. Case 7's text lists every remaining position: S in with three or more classes and no
  traded-off pair; S out with three or more candidate classes and no traded-off pair among them,
  or two candidates that something is ahead of at some reading. C(S) is never empty after case 1
  (a dominated S is dominated, by the closure, by an undominated class or a remaining part member;
  an excluded S has every class and part member as candidates). Only the 4/5 overlap of B1 breaks
  disjointness.
- **Case 5's S-out safety.** On all 8,192 tables of S, A and B (fact-only readings) where case 5
  fires with S out, the restart after each correct answer is case 2 or 3 on the selected
  candidate (check item 1). With an outside class, r7 T1 and r8 2a restart at case 2 or 3 on the
  selected candidate at each answer (by hand; review 8's script prints 2a's), and nothing is
  ahead of it there. Equal readings cause no
  ambiguity in "the selected candidate": where the two candidates are equal, an option is ahead
  of one exactly when it is ahead of the other.
- **"At one point" against note 105 R8 brief 5 (round 16).** The point, the per-context test, the
  ordered block and the class of aggregates (never lower when a context rises, higher when every
  context rises, weightings down to a single context, the least, mean and greatest as examples)
  carry brief 5's words; the two cannot disagree on a D4 verdict.
- **Note 103.** Round 4 was method (a), round 5 is (b), as the status line says (R2). The defect
  commit and the side commit are separate and each body lists what it carries; the items fixed on
  rewritten lines in the defect commit are named there (R3).

## Editorial (no change to an act on a stored case)

- **E1. "An undominated option" in "What runs".** The bound reads "not one that another option
  dominates while an undominated option could run there". An excluded option is "compared with
  nothing", so it is dominated by no option, and the phrase can be read to include it; item 5
  says "undominated feasible options". Write "an undominated feasible option" in "What runs".
- **E2. Note 109 §2 item 3, "a choice among undominated options that no fact separates".** Case 6
  takes a pair traded off "at some reading", which a fact may order at other readings (A ahead of
  B at f0, traded off at f1). The note's own Why gives the reason that holds there: "an answer
  that rules those readings out would decide the pair, but no answer can be relied on to". Say
  that in item 3 instead of "no fact separates".

## Handed on

None. B1 to B3 change no act on a stored draft, and note 104's adopted interim stands ((H)'s
clause is feasible and placed under item 5's all-dominated branch).
