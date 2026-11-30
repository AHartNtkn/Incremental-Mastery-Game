# Theory review: note 85, coin parameters from the balance objective (review 4)

**Verdict: fail, two findings and two corrections.**

RR2, SS2 and SS3 are resolved. RR1's forcing argument is resolved: Prop. 7
states it and names the alternatives' costs. SS1 is resolved in its
statement, with one correction about where its fix lies.

Rule M, which carries the rest of RR1, has two problems.

- **TT1. It contradicts O3, and the note applies O3 two ways.** Rule M
  prices open monuments above the richest member's surplus at every L,
  completion included. So every member, the richest too, ends the content
  with a monument it cannot yet afford, and then saves for it with
  nothing left to learn. Prop. 7 rejects lines past ℓ_max for exactly
  that reason, while Rule M's monuments are waved through ("saved for,
  not worked through").
- **TT2. It conflicts with note 76 on monuments.** Note 76 Prop. 9 and
  §4 item 6 say monuments hold puzzles and open by the units those
  puzzles use. Rule M gives them gates on L and prices them for the
  richest member. The poorer members, the fastest non-puzzler among them,
  then reach those puzzles late or never. The note does not say whether
  those puzzles count in rule B's budget.

Reviewer: the thread that wrote reviews 1 to 3, not note 85 (CLAUDE.md
rule 3, workflow-correction.md W8). Reviewed at `0a5fb1b`
([note 85](../../theory/85-coin-parameters-from-the-balance-objective-resolution.md)).
No tool records reviews of theory notes, so this file is the record.

## What was checked against what

- The revision against review 3, note 76 (D3, D4, Prop. 9 and §4 item 6
  on monuments, §3 on L), note 11 §1.4, and Anthony's 22:20 words as the
  note quotes them ("exactly at the point that you're finished with all
  of the content", no "busy work to do when the game is essentially
  over").
- Rule M's inequality, by hand, along a member's path.

## Review 3's findings

| Finding | Status | Where |
|---|---|---|
| RR1 incentive at the ceiling | Resolved in form | Prop. 7 gives the forcing argument: L per content spreads by about κ, D4 rules out content gates, and gates on a slower L or lines past ℓ_max cost O1 or O3. The Prop. 1 attribution is withdrawn. O1 "read on levels" is said to fail on 53–69% of the slowest member's returns. Property I part 2 now rests on Rule M (TT1, TT2) |
| RR2 the budget | Resolved | F_max = κ is "a choice, not a derivation", the wrong argument is withdrawn, and the corner's cost is sized at 69% against 53%. The cost saturates, which is the right reason it is tolerable |
| SS1 k* conditional | Resolved, with TT4 | Conditional on the equal-step split. The early-opening case gives k* ≈ 1.06 to 1.09, and the construction reports it |
| SS2 the late coin side | Resolved | Rule M's paragraph says the late build-up is puzzles and saving toward monuments |
| SS3 the gates' L | Resolved | The class minimum of L at each content state, which is the fastest member's, on the fastest member's clock |

## What holds

- **Prop. 7.** The spread of L per content is about κ (node-days), D4
  excludes content-only gates, and each listed alternative breaks O1 for
  the fastest member or O3. That is the argument review 3 asked for, and
  it is correct as far as it goes. TT1 is about how it is applied.
- **Rule M as an inequality.** Read with "saved" as cumulative surplus
  beyond levels, the rule is path-independent. Σ(open monuments) −
  (bought) > (surplus) − (bought) is the same as Σ(open monuments) >
  cumulative surplus at L. So it guarantees that at least one open
  monument is unaffordable at every L, for every member, and with it
  property I part 2's real wait (TT3 asks for that wording).
- **The budget's statement.** "A strong puzzler at the fastest pace earns
  per lesson what the slowest non-puzzler earns", with the cost of the
  corner, is now an honest choice.

## Findings

**TT1 (Rule M forces a post-content wait for everyone, and the note
applies O3 two ways). Must fix.** Rule M holds "at every knowledge L",
including the L at completion. So when each member's content is
complete, its open unbought monuments cost more than the richest
member's cumulative surplus. That is strictly more than any member,
including the richest, has. So every member finishes the content with at
least one monument it cannot yet afford. Poorer members, whose surplus
can be several times smaller (κ² is the corner Rule M is sized for), are
far from it.

The note's answer is that such a monument "is saved for, not worked
through, so O3 is unaffected". But:

- Anthony's 22:20 aim is that buying should finish "exactly at the point
  that you're finished with all of the content", with no "busy work …
  when the game is essentially over". Saving for a goal after the
  content is complete is that tail, whatever the goal is called.
- Prop. 7 rejects lines past ℓ_max because they "leave levels to buy
  after the content ends, which breaks O3". Levels past ℓ_max gated on L
  would also be "saved for, not worked through". The note cannot reject
  one on O3 and accept the other. If the post-content wait is acceptable
  for monuments, it is acceptable for those lines too. They would then
  serve slower members better than monuments, because they are
  investments, and because reviews move L, so D4 holds for them. If it
  is not acceptable, Rule M breaks O3.

The note needs one standard for O3 and both cases judged by it. One way:
make Rule M bind only below each member's completion L and require the
last monuments to fall due near completion. That meets the same spread
problem as the levels, and it would have to be shown. Or argue from
Anthony's words that monuments fall outside his "upgrades" and that a
post-content monument wait is not "busy work". Then say the same of
lines past ℓ_max and redo Prop. 7's comparison. Either way, size the
tail: how long each member, and the fastest non-puzzler especially,
saves after its content is complete.

**TT2 (Rule M and note 76's monuments). Must fix.** Note 76 Prop. 9 and
§4 item 6 make a monument a puzzle site, "open only when the units their
problems use are learned". Rule M says monuments "keep their own gates on
L", which is not what note 76 gives them. Rule M also prices them above
the richest member's surplus. Two consequences the note does not state:

- **The gates.** Either Rule M supersedes note 76 §4 item 6 for
  monuments, with the banner and the D3 argument, or monuments keep unit
  gates. Then Rule M's "at every L" must be restated in content terms,
  and Prop. 7's spread argument applies to it as it does to levels.
- **The puzzles inside.** Monuments priced for the slowest strong
  puzzler's surplus can be out of reach for most of the course for
  poorer members, including the fastest non-puzzler. The puzzles they
  hold are, by §1, the best upgrades in the game. Say whether monument
  puzzles count in rule B's P_total. If they do, the budget is shared
  with puzzles that most members reach late. Say how late each member
  reaches them under Rule M, as a simulator output beside the ceiling
  table.

## Corrections

**TT3 (Rule M's wording).** Write "cumulative surplus beyond levels" for
"saved", so the path-independence above is the rule's reading. Say also
what Rule M does not give: a bound on how far the open monument is. A
monument hundreds of days off keeps Prop. 2's real wait, but only
formally. O1 has no monument analogue here, and the note should say so.

**TT4 (where the early-opening fix lies).** "The fix belongs to where
puzzles open, not to k." Where puzzles open is not free. A puzzle opens
when the units its moves use are learned (note 76 Prop. 8), and the DAG
is fixed from content (CLAUDE.md rule 7). The free input is rule B's
split, which SS1 already names. Say that the construction can give early
puzzles a larger step, within the budget, when the earliest opening
would push k* toward 1.

## Common-sense look

- **The slow learner.** Better than review 3. On a day with every level
  bought, there is a monument to save toward, and improving a puzzle
  brings it closer. Saving for a big thing in a quiet stretch is what
  idle players expect, and it works here.
- **The end of the course.** Worse. Every player finishes the content
  with a monument still out of reach. The fastest player, who never had
  spare coins, may face the longest wait. That is the "busy work … when
  the game is essentially over" Anthony asked to remove.
- **The fastest player and the puzzler.** Unchanged and good, except
  that the puzzles inside monuments may sit behind prices sized for
  someone else's savings (TT2).

## What a passing version needs

One standard for O3, applied to both Rule M and Prop. 7's lines past
ℓ_max, with the post-content tail sized per member (TT1). Monument gates
reconciled with note 76 §4 item 6, and the monument puzzles placed in or
out of rule B's budget, with when each member reaches them (TT2).
"Cumulative surplus", and a statement that the monument's distance is
unbounded (TT3). The early-opening fix placed in the split (TT4).
