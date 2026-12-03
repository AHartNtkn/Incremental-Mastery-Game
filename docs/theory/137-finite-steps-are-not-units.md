# 137. A step whose whole input is a few symbols

**Status:** resolution (Claude, 2026-12-03), built. Found when 26 grade 4
single-step items failed G4 (note 136 §6) and the project lead asked what skill has
only 2 or 3 problems (12-03 00:19). Governs: whether a step with a
declared finite input domain is a unit (`procedure/construct.py`
`finite_units`, `anchor_order`'s `local`; `procedure/dag.py`), and how a
finite step that is a unit is posed (`interfaces/src/engine/skillfree.ts`
`wholeRate`, `game/src/core/problems.ts` `scoredSeeds`). Limits P §7.3
step 3 and §7.14 item 3; generalizes note 77 rule 3 step 3. Open: §6.

**The question.** P's split makes every step type its own atom, because
each has a single-step problem in 𝒬 that contains it and nothing else
(§7.3 step 3, §7.15 item 9). On grade 4 that made units of steps whose
whole input is a symbol made by the step before them: a relation sign
(three values), a truth value or a pair of them (two or four), a side of
a picture (two), a digit (ten). Example: after comparing a new number with
the best so far, one step decides from the sign alone whether to keep the
best or take the new one. Its single-step item has two problems, "<" and
">". No pool is short of problems: the domain has two. Is such a step a
unit, and if it is, how is it posed?

## 1. The objective

A unit's lesson and reviews are scored votes, and note 42 certifies the
verdict only if a player whose unit is absent passes a vote with
probability at most g = 0.10. Every posing is held to MAX_GUESS = 0.05
(note 136 §3). So a step is a unit only if *some* posing of its problems
holds every player without it to MAX_GUESS. Its problem is a gate that
"certifies its claim" (P §7.14 item 1). Whether a single-step problem
merely *exists* in 𝒬 (§7.3 step 3) is not enough.

## 2. The best skill-free rate of a finite step

Let a step's production compute its result c(v) from its inputs v, and
let its inputs range over a finite set V, the step's whole domain on D
(declared, note 77's `domain`; a sign, truth value, side or digit takes
only its carrier's values).

**Recall is the skill.** A player who holds the answer c(v) for every v
in V executes the step correctly on all of D. As in note 135 §2, there is
no class "holds the answers but not the unit": the two are the same
function on D. So recalling problems met before is not a skill-free
strategy here (note 128 §3 said the same). The skill-free player is one
who does not hold the table.

**The best guess.** Pose a set S ⊆ V. A player who knows how many members
of S have each result, n_o(S), but not which, can do no better than to
pick one of the |S|! / Π_o n_o(S)! assignments of results to members
consistent with those counts. Any answer the player gives is one
assignment, and over a uniform choice of S's order each consistent
assignment is equally likely. So the posing is passed with

  g(S) = Π_o n_o(S)! / |S|!.

Random play on every member does no better, |O|^-|S| ≤ g(S). Adding a
tuple of result o to S multiplies the count of ways by
(|S| + 1) / (n_o + 1) ≥ 1. So g(S) is least at S = V, and the step's best
posing is its whole domain:

  g* = Π_o n_o(V)! / |V|!.

**The test.** No posing certifies the step if g* > MAX_GUESS. A host
problem that adds the steps feeding it does not help: a player who reaches
the step's lesson holds those steps (they are earlier nodes), sees v on
every member, and is back to guessing the table.

On grade 4 (|V|, the result counts, g*):

| Input | Steps | g* |
|---|---|---|
| a side (2) | 1 | 1/2 |
| a sign, 2 or 3 admitted | 16 | 1/2 to 1/6 |
| a truth value (2) or a pair (4) | 3 | 1/2, 1/4 |
| a digit (10), one special | 2 | 1/10 |
| a leftover 0 to 8, zero special (§5) | 1 | 1/9 |
| a digit (10), two special (0 or 5) | 1 | 1/45 |
| two signs (9), true on 3 | 1 | 1/84 |
| one or two signs (12), keep on 2 | 1 | 1/66 |

Twenty-three steps have g* > 0.05 and three have g* ≤ 0.05.

## 3. The rule (built)

1. **A finite step no posing certifies is not a unit.** Where a step's
   production declares its whole input domain V and g* > MAX_GUESS, the
   step is *local*. It stays on every trace and the player commits it
   (P §7.16 rules 1, 3, 4). It is taught by the worked examples of the
   problems that use it, and graded as part of each gate where it occurs
   (P §7.14 item 3, "local work of the gate where it occurs"). It has no
   node, no anchor, no lesson and no call edge. This is note 77 rule 3
   step 3's constant decision (g* = 1) taken to every g* above the bound.
   It also answers the project lead's question: such a "skill" is a rule over a few
   symbols, cut off from the steps that make them. It is part of the
   method that uses it, not a skill of its own.
2. **A finite step a posing certifies is posed whole.** Where
   g* ≤ MAX_GUESS, the step's single-step item is every tuple of V
   together, every time (the worked example, practice, the scored items
   and reviews). Its skill-free rate is g*. G4's copy replay passes such a
   posing only where the example's moves pass every class.
3. **Where V comes from.** A domain is declared as data and holds every
   input tuple the step takes. `construct.finite_units` refuses a tuple
   outside the production's bounds, and one the bank shows but the domain
   omits. Grade 4 declares the domains of the 25 steps whose inputs are a
   carrier's symbols, as the tuples the production's bounds admit, and
   `test.zero`'s (§5) (`productions.py`).

## 4. Built

- `procedure/construct.py`: `finite_units` (g*, `local`); `anchor_order`
  leaves local atoms unordered and unanchored, returns `local`, and gives a
  certified finite step's written anchor its domain as Θ; `guess_bound`
  reads MAX_GUESS from its one definition. A domain may now be declared on
  any production with a `run`, not only a decision. `check.py` reproduces
  `local`.
- `content/grade4/procedure/tools/split_anchor.py` writes no single-step
  problem for a local atom; `instances.py` marks a finite anchor whose
  seeds hold its whole domain as `whole`.
- `procedure/dag.py` treats local steps as committed and not units. It
  publishes them as the DAG's `local`, which the puzzles stage and the
  game's monuments read beside the base.
- `skillfree.ts` `wholeRate`, `freshWorst` for a whole draw;
  `compile_items.ts` passes `whole`; `gates.ts` G4's copy replay;
  `problems.ts` `scoredSeeds` and `groupSize` pose every problem.

**Result on grade 4.** 23 steps are local and 3 are posed whole. The DAG
goes from 301 to 276 nodes, and the compiled items from 574 to 551. G4 has
551 pass and 0 fail (was 548, 26). G14 has 551 pass and 0 fail (was 564,
10). Every other gate is unchanged.

## 5. A numeric step with one special input

`test.zero` ("is it zero?") accepts any whole number, so its bounds give
no finite domain, and its true class is the one input 0 in every domain:
a posing of k distinct inputs that holds 0 is guessed with 1/k. What
matters is its domain on D (§2), not what its production accepts. On
grade 4 it is asked of one thing only: what is left over when a number is
shared into groups of a trial divisor (a subtraction's difference, the
units left in division place by place, or a number less itself). Every
trial divisor is a digit (`fac.decide_try` tries partners under 10, and
division place by place divides by a digit), and what is left is less
than the divisor. So its domain on D is 0 to 8, which every stored and
drawn input fits (0, 1, 2, 3, 7). That is declared, g* = 1/9, and the
step is local by §3 rule 1. Were a subject to ask it of inputs from a
domain of 20 or more, it would be posed whole instead.

## 6. Open

- **The make-up the player knows.** §2 assumes the player knows how many
  members have each result, as note 136 does. A player who also uses the
  meaning of the symbols (a "<" makes "take the smaller" likely) has a
  better prior than the uniform one. No model here bounds that.
