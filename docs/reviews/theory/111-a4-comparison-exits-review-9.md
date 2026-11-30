# Theory review 9 of note 111: A4's comparison of options and its exits (round 5, reader A)

- **Reviewer:** thread "Review note 111 round 5 (reviewer A)", reader A of round 5 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 9: reader A of a round takes the first number of the pair.
- **Not read:** reader B's review of this round (review 10).
- **Reviewed:** [note 111](../../theory/111-a4-comparison-exits-resolution.md) and
  [note 109](../../theory/109-held-status-quo-resolution.md) at `0f565d1f`: round 5's defect
  commit `e7fae9a6` (method (b) of note 103 R2) followed by its side commit `0f565d1f` (R3).
- **Checked against:**
  - `docs/research-asks.md` A4 (its three exits as written, the first exit's text quoted by case 6)
    to A6; every draft under `docs/ask-drafts/` with an A4;
  - CLAUDE.md rules 1, 2, 9 and 11 to 14; decisions 2026-11-30 "Grade 4's ports pick is ordered,
    with (H) on unmixed signatures (note 104)" and "Two independent reviewers read each review
    round of a theory note";
  - notes 46 (§7), 68 (§5), 75, 103 (R2, R3), 104 (adopted: status line, §§5, 6), 105 (§3 items 1
    and 2, R4, R7, R8 brief 5 as round 16 states it, which passed review 32) and 107 (R1);
  - reviews 7 and 8 of note 111, finding by finding.
- **Method.** [`111-a4-comparison-exits-review-9-check.py`](111-a4-comparison-exits-review-9-check.py)
  (same directory; reads git objects only) prints every quote below, implements round 5's cases on
  finite tables whose readings are pairs (fact value, measured-input value), reports for each
  table every case among 4 to 6 whose condition holds (not only the first), reruns the tables of
  reviews 5 to 8, runs this review's tables N1 and N2, and searches 60,000 random tables for
  overlaps among cases 4 to 6. I reran §2 by hand on note 102's A4 and on each stored draft with
  an A4, and worked the family case (B3) by hand.

## Question

Are reviews 7 and 8's B1 to B3 and their editorial items resolved as the governing texts require?
Are cases 4 to 6 disjoint and, with case 7, exhaustive, as round 5 now states ("cases 4 to 6 have
disjoint conditions, so their order does not matter")? Read fresh, does each position reach a
route whose derivation holds there?

## Verdict

**Fail.** Three blocking findings, none with a live act change. Three editorial items. Every
finding of reviews 7 and 8 is resolved in what it asked, and every earlier table reruns to the
case those reviews required. B1 is new in round 5 (the case order that settled it was removed);
B2 is reviews 7 and 8's B2 at the excluded-S variant; B3 is in the family records, unchanged
since earlier rounds, found by the exhaustiveness search.

## Blocking findings

**B1. Cases 4 and 5 are not disjoint. "Pair kinds" lets the flipping readings differ in "an open
fact, a measured input, or both"; case 4's condition ("unseparated over a measured input") and
case 5's ("the same conditions as case 4, with the pair unseparated on an open fact") both hold
for "both". Round 4 took case 4 first, so such a pair was measured; round 5 states that the order
"does not matter", so the rule no longer says whether to measure or to ask, and case 5's ask on
the fact alone selects no class there. No live instance.**

- **What round 5 says** (check items 0 and 1).
  - "Cases 1 to 3 are taken first, in order. After them, cases 4 to 6 have disjoint conditions, so
    their order does not matter; case 7 takes what is left."
  - Pair kinds: "The derivation names what the readings differ in: an open fact, a measured input,
    or both."
  - Case 5: "Each side of the cut selects a class".
- **Table N1** (one coordinate; readings (f, m) with f an open fact, m a measured input; S = 0
  everywhere). A = 2, 1, 1, 2 and B = 1, 2, 2, 1 at (f1, m1), (f1, m2), (f2, m1), (f2, m2). A and B
  dominate S and are unseparated; the flipping readings differ in both. Both case 4's and case 5's
  conditions hold (check: "case [4, 5]", with S out and, taking S = A, with S in). Under case 5, an
  answer f = f1 leaves A ahead at m1 and B at m2, so neither side of a cut on the fact selects a
  class, which is the cell A6 has no act for; measuring m first (round 4's order, and CLAUDE.md
  rule 9 with note 107 R1) separates the flip into a fact-only pair that case 5 then asks.
- **Search** (check item 4): of 48,659 random tables past cases 1 to 3, the only overlaps among
  cases 4 to 6 are (4, 5), in 3,565 tables; case 6 overlaps neither. Of the case-5 positions, 2,139
  have an answer on the fact that selects no single class, and every one of them is in the (4, 5)
  overlap.
- **For a pass:** make case 4 take a pair whose flipping readings differ in a measured input
  (alone or with a fact) and case 5 one whose flip is in an open fact alone, or restore case 4
  before case 5 and drop "their order does not matter" for that pair; rerun N1.

**B2. With S excluded, C(S) is every undominated class, so case 6's S-out clause ("two candidates
in C(S) are traded off") fires on a third class traded off with both members of an unseparated
pair, while the same options with S dominated (the third class not a candidate) go to case 5's
ask. Case 5's own Why holds verbatim in the excluded variant; case 6's stated reason holds equally
in the dominated one. Nothing in either reason separates the two, and the routes differ: an ask
against note 109's hold, permanent if no criterion is sourced, running an S that breaks a
constraint row. This is reviews 7 and 8's B2 (a traded-off pair the ask's argument survives)
at the position their fix did not reach. No live instance.**

- **What round 5 says** (check item 2).
  - C(S): "if S is excluded, every undominated class and every member of a remaining unbounded
    part".
  - Case 5 (S out): "each determined answer lands, or narrows the decision to, the selected
    candidate, which dominates S or meets the constraint S fails, and nothing remaining is ahead
    of it at the readings the answer leaves; so the ask is at least as good as holding at every
    answer … and other options stay options for the restart."
  - Case 6 (S out): "two candidates in C(S) are traded off … no option is best under every
    criterion of note 105 §3 item 2 and the project has no sourced criterion".
- **Table N2** (two coordinates; readings r1, r2 of an open fact). A = (3, 3), (1, 1); B = (1, 1),
  (3, 3); D = (4, 0) at both. D is traded off with A and with B at both readings.
  - S = (0.5, 0.5), feasible: S is dominated by A and B only, C(S) = {A, B}, nothing is ahead of
    the selected candidate at either reading: case 5, ask.
  - The same S failing a constraint row: C(S) = {A, B, D}, A–D traded off: case 6, note 109.
  - In the second, an answer r1 lands A (feasible; nothing ahead of it at r1) and r2 lands B; D
    stays an option for the restart, which is case 6 with S in and A running. Every word of case
    5's Why holds; and case 6's reason ("no option is best") holds just as much in the first,
    where A and D are traded off too. In random 4-option tables (2 coordinates, values 0 to 3),
    851 of the 2,482 case-5 positions with S dominated go to case 6 when S is excluded instead.
- **For a pass:** derive why a candidate traded off with both members of the pair should block
  the ask when S is excluded but not when S is dominated, or route both alike (for instance,
  case 5 with S out taking any two candidate classes unseparated on the fact with nothing
  remaining ahead of the selected one at each reading, whatever else is traded off with them,
  and case 6 the positions where no such pair exists); rerun N2 and reviews 5 to 8's tables.

**B3. The family records can drop every option. With two infinite families whose members
interleave, each family's members are "outside options" for the other, so each family's records
drop the other's whole part: nothing remains though feasible options exist, C(S) is empty, no
case of 1 to 6 holds, and case 7 takes the position by "Otherwise" with reasons that do not
describe it. The position is an unbounded part, case 6's. No live instance.**

- **What round 5 says** (check item 3).
  - Families: "An outside option that some member of the family dominates is dropped; a member of
    the unbounded part that the option dominates is dropped".
  - Undominated classes: "Members of an unbounded part are dropped only as the family records say,
    never for being dominated within the part."
  - Case 7: "more than two undominated classes … or S out with two candidates that an outside
    class or part member is ahead of"; "Where S is undominated and feasible, it runs".
- **Table N3** (by hand). F_n = 2n and G_n = 2n + 1 on one coordinate (n ≥ 1), equal elsewhere, all
  feasible; S = 0. Each family has U empty, so each is an unbounded part. F_n is dominated by
  G_n, an option outside F, so every F_n is dropped; G_n is dominated by F_{n+1}, a member of F,
  so every G_n is dropped. No undominated class and no part member remain; S is dominated; C(S)
  is empty. Two ordered-pick families indexed by length (one with a clause, one without) are the
  shape this would take, beside `pick-star-ports`' (O_L). A finite set of outside options cannot
  do this (a cover of a part by options each dominated by a part member closes into a domination
  cycle), so it needs two infinite families.
- **For a pass:** drop a part member only for an option that is itself not dropped by that part
  (or treat interleaving families as one part), and have the tool refuse or route to case 6 a
  table where no undominated option and no part member remains while a feasible option exists.

## Earlier findings (reviews 7 and 8 of note 111), one by one

| Finding | Status in round 5 | Live? |
|---|---|---|
| r7 B1, r8 B1: placement bound by dominance only | Resolved. "What runs" states the bound with both clauses (no excluded option while a feasible one could run; no dominated one while an undominated one could), the all-dominated exception reads over feasible options, and the all-excluded removal is stated with its row and keeps case 1's route; note 109 §2 item 5 derives it from items 1 and 2. r7's T3 (part plus an excluded X): X is barred. `pick-star-ports`: the free guarantee shows every ordered option meets the draft's rows, so (H)'s clause is feasible | no |
| r7 B2, r8 B2: S-out trade-off outside C(S) | Resolved where S is dominated: case 6 keys on C(S), case 4/5's S-out test is the Why's ("at each reading no remaining option or part member is ahead of the selected candidate"). T1 and r8 2a compute case 5, T2 and r8 2b case 7. A remaining part that is not ahead is allowed in case 5's S-out branch (r8's part variant). With S excluded the same defect remains: B2 here | no |
| r7 B3: reason for a tied class | Resolved. Case 6's tied branch quotes A4's first exit ("the objective does not rank this decision where the game runs") and routes to a refinement of the objective, citing note 68 §5; the tied positions leave note 109 (its question and status line), and the S-out routing states the cost (every tied member dominates S or meets the constraint it fails) | no |
| r7 E1: instances as points | Resolved: "At a reading, X is at least as good as Y when it is at least as good at each of the reading's points" | — |
| r7 E2, r8 E4: case 4's "exactly two" | Resolved: "exactly two undominated classes remain" | — |
| r7 E3: `pick-star-ports` "is removed" | Resolved: "will be removed when note 104 §6 is carried out" | — |
| r8 E1: case 5's "or meets the constraint S fails" | Resolved in case 5; the Why now says "improves on S", which covers both | — |
| r8 E2: `lesson-refusal-cap` "a best member" | Resolved: "one class of tied members" | — |
| r8 E3: bound stated in "What runs"; item 5's "needs S out" | Resolved | — |
| r8 E5: exclusion of a family's members | Resolved: a stated condition on its parameters, U over the members that pass | — |
| Note 105 round 16 class wording | Carried: "At one point" names the monotone class, single-context weightings in it, and least, mean and greatest as examples, matching brief 5's text | — |

## Checked (holds)

- **Earlier tables under round 5** (check item 0): r5 2a case 7, r5 2b case 5; r6 B1's placement
  restart case 6 with S in; r6 B2 (S excluded, three pairwise-unseparated classes) case 7; r6 B3
  case 1; r7 T1 case 5, T2 case 7; r8 2a case 5, 2b case 7; review 20's S, D, E case 3 landing D,
  the restart case 6 with D running. Each is what reviews 5 to 8 required.
- **Disjointness of 4 to 6 apart from B1, and exhaustiveness.** By the conditions: with S in, case
  4/5 needs exactly two classes unseparated and no part, case 6 a part, a traded-off pair or one
  tied class; with S out, case 4/5 needs C(S) two unseparated classes with no part member, case 6
  a traded-off pair in C(S) or a part-member candidate. Two undominated classes are either traded
  off or unseparated (dominance and ties are excluded by forming the classes). The random search
  finds no overlap of case 6 with 4 or 5. Every finite position past cases 1 to 3 falls in one of
  4 to 7; case 7's residual is: more than two classes (or candidate classes) with no traded-off
  pair and no part, or two candidates with something ahead of the selected one at some reading.
- **Stored drafts under round 5** (by hand): note 102: options 3 and 4 out, C(S) = {option 2},
  case 3 lands it, the restart stops at A2's exit; `pick-set-or-ordered`: case 2;
  `pick-fixed-ports`: case 2; `pick-star-ports`: S dominated, C(S) the part's members, case 6 with
  S out, note 109, the interim placed under "What runs"' all-dominated clause and feasible;
  `pick-reading`: form refusal; `lesson-refusal-cap`: case 3 tied, then case 6's tied branch (a
  refinement of the objective, which note 68 §5's narrower range supplied), superseded by the
  case-2 landing; `regime-l-terminal-value`: O0 out by `discount`, case 2 decides O1;
  `carrier-per-act`: one tied class with S in it, case 6's tied branch, S runs. None lists an
  unseparated pair, so B1 and B2 reach none.
- **Case 5 with S out, outside B1 and B2.** Where the flip is in the fact alone, every answer
  selects one class (search: 0 failures outside the (4, 5) overlap), the selected candidate
  dominates S or meets its failed row, and nothing remaining is ahead of it at the answered
  readings; the restart has it as S, feasible and undominated.
- **Note 103.** Round 4 was method (a); round 5 is (b), as the status line says (R2). The defect
  commit carries the case rederivation, the bound and the tied-class route, with r8 E1, r7 E2 and
  r8 E4 on the rewritten lines; the side commit carries the rest, each listed (R3).

## Editorial (no change to an act on a stored case)

- **E1. Case 7's second branch** reads "S out with two candidates that an outside class or part
  member is ahead of at some reading". Case 4/5's test is against the selected candidate; an
  option ahead only of the unselected candidate at a reading is case 5's, not case 7's. Case 7
  takes only what is left, so no act changes, but the description is wider than the residual:
  write "ahead of the selected candidate at some reading".
- **E2. Note 109 §2 item 3** gives the not-determined derivation only for the traded-off branch
  ("a choice among undominated options that no fact separates", with note 105 review 18's
  counts). In the unbounded-part branch, its only stored instance (`pick-star-ports`), the
  candidates are part members, each dominated by another, so they are not undominated options.
  State that branch's reason as case 6 does (no member is best under a criterion that respects
  domination; maximin can tie them), and say which of §3's routes it takes (`pick-star-size-bound`
  is a source that excludes members).
- **E3. Note 109 §2 item 5's parenthetical** ("which one is the choice the held position's own
  route settles (this note's §3 …; a refinement of the objective for a tied class)") lists two of
  the held positions. A removal can come at case 4's pending measurement, case 5's pending ask or
  case 7's research note (review 8 E3's list), whose routes are those cases' own. Add them, or say
  "the held case's own route".

## Handed on

None. B1 to B3 change no act on a stored draft, and note 104's adopted interim stands ((H)'s
clause meets every constraint row of `pick-star-ports`).
