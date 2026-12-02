# 131. Copying the worked example is a guess

**Status:** resolution (Claude, 2026-12-02), built. Governs: the size of
a group posed together (interfaces/scripts/compile_items.ts), G4's copy
test (interfaces/src/engine/gates.ts), distinct pool draws
(content/grade4/procedure/tools/pool.py). Its finite-set case (§2) is
built as groups no copy of the example passes (`compile.ts` `groupAt`),
and its constant case is settled by
[note 135](135-constant-answer-steps.md).

**The question.** G4 replays the worked example's moves (seed 0) on the
item's other posed problems and fails the item when they pass on more
than a quarter of them (`copied > fresh / 4`). The quarter has no source.
After the pool grew to 30 problems (note 129), three items crossed it
(`GEN-between_test-gate` 8 of 29, `anchor-div.decide_divide` 8 of 29,
`anchor-frac.cmp_like` 10 of 29) and 63 others already had. What bound
does copying have to meet, and how is an item built to meet it?

## 1. Copying is a guess, held to the guess bound

A scored item casts one vote on whether the player holds the skill. Note
42's verdict rule is certified for a vote that a player without the skill
passes with probability g ≤ 0.10; P §7.18 rule 9 holds the part of that
which random play takes to MAX_GUESS = 0.05 (gate G14), and note 129 §3
leaves the rest, 0.05, to every way of passing by remembering a problem
shown before. Copying the worked example is such a way, and the one every
player has: the lesson shows the worked example first, so a player who
has not learned the skill can always reproduce its answers on the scored
problem. Its pass rate is the share c of the posed problems on which the
worked example's answers are right. It is a property of the pool, which
is the whole set the item poses (P §7.18 rule 12), so c is computed
exactly, not estimated.

So copying is held to the same bound as random play: c ≤ MAX_GUESS. Both
are bounds on a strategy that needs no skill; a player uses one of them
on an attempt, so the item's rate is the larger of the two, and the
remaining 0.05 of g stays with recall of a problem seen before (note 129
§3). The quarter is replaced by MAX_GUESS in G4.

Two things in the pool made c larger than the skill warrants, and the
first is a defect, not a property:

- **Repeated problems.** `tools/pool.py` drew each seed at its own θ
  without checking the problems already in the pool, so 89 of 389 items'
  pools held the same givens twice, some of them the worked example's
  own. A repeat is a problem posed twice while an unseen one is left
  (decision 2026-12-02 "No problem is posed twice while an unseen one is
  left"), and a copy of the example passes it outright. The pool now
  draws every seed as a problem not yet in it, trying each live θ in
  turn; where none gives a new problem in TRIES draws, the draws'
  support is exhausted and the pool stops there (6 families, from 1 to
  26 seeds).
- **Few outcomes.** A decision has two or three results, and the pool's
  share of the example's result is what copying gets: 21 of 29
  `div.decide_divide` instances answer "divide", like the example.

## 2. The rule: group size from both rates

Where random play passes too often, P §7.18 rule 9's existing remedy
poses n of the family's problems side by side (`together`), n the fewest
with g₁ⁿ ≤ MAX_GUESS, g₁ one problem's guess rate. A copy of a group is
right only when every member's answers are the example group's, so the
same remedy serves copying, with n computed from both rates:

  n = the fewest n ≥ ⌈ln MAX_GUESS / ln g₁⌉ (1 where g₁ ≤ MAX_GUESS)
      with c(n) ≤ MAX_GUESS,

where c(n) is computed on the groups the game actually poses: at seed 0
the worked example (the bank problem first, then the family's distinct
instances in order); at a stored seed k the distinct instances from k on
(`src/grade4/index.ts` `groupOf`). A copy is right on a group when every
member's stored solution has the same results as the example group's
member in the same place. The compiler (`compile_items.ts`) computes it;
G4 replays the moves in a session and checks the same bound.

Where no group of at most the family's distinct problems brings c(n) to
the bound, the set of problems is too small for groups of consecutive
pool problems: they repeat in turn, so a copy is right on at least about
one in d of them, d the distinct problems. What a constant answer
reaches decides these. (A group does not raise the error of a player who
holds the skill: under note 42's channel its members share one item mode,
note 129 §3.) Copying is a constant answer, and its accuracy on
the family's draws is c:

- where **c ≥ 1 − s** (s = 0.10, note 42), a player who gives the
  example's answer every time meets the accuracy the verdict counts as
  holding the skill, so the step posed alone cannot tell the skill from
  that constant. It includes every method choice whose answer is the same
  on every problem (the `meth.*` anchors, c = 1). At c = 1 the constant is
  the unit, so copying it is not a skill-free pass and G4 does not count it
  ([note 135](135-constant-answer-steps.md)); 1 − s ≤ c < 1 stays held to
  the bound.
- where **c < 1 − s**, a group whose members are independent draws from
  the family's problems is copied right with probability exactly cⁿ, so
  n = ⌈ln MAX_GUESS / ln c⌉ meets the bound whatever d is. That needs the
  groups stored as draws of n problems each, not as runs of consecutive
  pool problems. Built as `groupAt` (`interfaces/src/engine/compile.ts`):
  the group at a stored seed is the run from it, except that a group a
  copy of the example passes changes a member, or two members trade
  places, so that it does not.

## 3. Result of the build

The pool, record, check-translate, instances, interfaces and gates stages
rerun (the gates about 12 minutes, the rest about 1.5). 93 items are now
posed as groups, against 64 before; `anchor-div.decide_divide` takes 4
problems and `anchor-frac.cmp_like` 3. Gates against the run before:

- G4 319 pass, 70 fail (was 308, 81). Of the three that crossed the
  quarter, two pass. The copy failures left then were the finite sets of §2 and
  `GEN-between_test-gate`, which writes numbers into its chart's given
  rows. All are now closed: the finite sets by `groupAt` (§2), the
  constant steps by [note 135](135-constant-answer-steps.md), and chart
  families that write given rows are grouped with each member writing on
  its own chart's rows (`compile.ts` `writtenInOf`, `atOf`; G4 passes on
  every grade 4 item, 2026-12-02).
- G10 385 pass, 4 fail (was 321, 68), G12 389, 0 (was 325, 64): the gates
  stage looked up a group's stored worked solution under the group's id,
  which is not in the bank, so every group failed both. It now reads the
  members' stored solutions as one problem, the one `together()` builds
  (`scripts/run_gates.ts`). The 4 left are earlier failures.
- `together()` did not rename a step's `after` references, so a group of
  a family whose steps wait on a decision did not compile (NYSTP-2026-6);
  it now does.
- G14 (387, 2) and G16 (195, 194) unchanged.
