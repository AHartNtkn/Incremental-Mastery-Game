# 135. A step whose answer is the same on every problem

**Status:** resolution (Claude, 2026-12-02), built. Settles the case
note 131 §2 and note 128 §4 left open ("whether such a step is posed
alone at all"), from note 42's verdict rule. Governs: G4's copy and
recognition tests for steps whose answer never varies
(interfaces/src/engine/gates.ts); the constant steps
(interfaces/scripts/compile_items.ts). Update this line and the index row
when it becomes a rule (CLAUDE.md, "How to settle an open question" step 4).

**The question.** G4 holds the share c of posed problems on which the
worked example's answers are right to c ≤ MAX_GUESS = 0.05, because
copying the example is a way to pass with no skill (note 131 §1). It also
fails a recognition item whose right recognitions are the same on every
posed problem. On grade 4, 49 of 191 step types give the same result at
every occurrence in every stored worked solution (bank and pools): every
method choice (`meth.*`, `rnd.meth_*`, `frac.meth_*`, ...), a number less
itself (`sub.self`, 0), a number over itself (`div.self`, 1), a straight
angle (180), a full turn (360), and others. Their single-step items have
c = 1, and so do their recognitions. No pool and no group can lower c for
them: every problem of the step has the one answer. Is such a step tested
at all, and what does G4 require of it?

## 1. What the copy bound protects

Note 42's lesson (its §"pass rules", step 1) shows a worked example, then
scores whole items unaided at the same timestamp. A unit is either absent
or encoded at S₀, and "an encoding during the example or during practice
... initializes the unit at S₀". The verdict is certified for a vote that
an absent unit passes with probability g ≤ 0.10 and an encoded unit fails
with probability s ≤ 0.10. Copying is bounded because a player can carry
the example's *answers* to the scored item without carrying the *unit*:
for a step f whose result depends on its inputs, holding f(x₀) is not
holding f, so that player is in the absent class and passes with
probability c, which must then be within the guess bound.

## 2. When the answers are the unit

Let f give one result k on every input the domain D poses (P §7.2: the
stored worked solutions are the build's estimate of D, so "every
occurrence in every stored worked solution" is the computable test). Then
for every problem the step is posed on, f(x) = k, and a player who
retrieves k unaided at the scored item executes f correctly on all of D.
Retrieving k unaided after the example is, in note 42's own terms, an
encoding during the example: the player is in the encoded class, not the
absent one. There is no third class "holds the example's answer but not
the unit", because on D the two are the same function. So:

- the copy strategy on such a step is not a skill-free strategy, and its
  pass rate is not a guess rate. The skill-free strategies left are the
  ones of an absent unit: random play, bounded by G14 (MAX_GUESS), and
  recall of a problem seen before, bounded by note 129 §3;
- a recognition whose right answer is the same on every problem is the
  same case: the pattern the example shows is the unit.

The step is posed alone like any other: its lesson's scored votes have
g = the absent player's random-play rate (G14) and s as for any unit, and
note 42's certificate holds unchanged. Its reviews test unaided retrieval
of k after a delay, which is exactly the unit's target (note 42, target
(b)). Nothing about such a step needs a pool of more than one problem to
be measured; note 129's pool still governs how often one problem repeats,
and a pool of one is the whole domain (note 128 §3's argument).

## 3. The rule

A step type is **constant** when every occurrence of it in the subject's
stored worked solutions (the bank and every stored pool) has the same
result. In G4:

- the copy test counts only scripts with a scored move of a non-constant
  type: a script whose judged moves are all base steps (already exempt)
  or constant types is the skill, not a copy;
- the recognition test compares only the recognitions of non-constant
  types; where an item's recognitions are all of constant types, there is
  no pattern apart from the unit.

Everything else G4 checks is unchanged, and a step type that varies
anywhere in the subject is held to the bound however uniform its item's
own pool is (`pv.count_places` gives 3 to 6 across the subject, so an
item whose pool always counts 4 places still fails until its pool varies).

What this does not settle: a step whose answer is k on all but a small
share of D (1 − s ≤ c < 1). None occurs on grade 4 today; such a step is
held to the bound, as before.

## 4. Built

`interfaces/scripts/compile_items.ts` computes the constant step types
from the bank and the stored pools and records them in the subject's
`items.json`; `src/<subject>/index.ts` exports them as `CONSTANT`;
`scripts/run_gates.ts` passes them to G4 (`g4Solvable`).
