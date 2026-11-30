# Theory review: note 95, what ranks a course's number of puzzles (review 1)

**Verdict: fail, one finding and three corrections.** The declared
question: does each claim follow from the cited sources, and is the
A2/A4 reasoning sound under `docs/research-asks.md`?

- Most citations hold.
- Treating an unsourced objective as a pending decision to settle first
  is A2 as written.
- The central step does not follow from the note's own source. Note 76
  Prop. 8 makes a puzzle exhaustible, so "the purpose is met from the
  first puzzle on" fails, and the tie above one puzzle is not shown
  (AI1).

Reviewer: the thread that built note 88, independent of note 95's
author (CLAUDE.md rule 3, workflow-correction.md W8). Reviewed at
`4f617214`
([note 95](../../theory/95-puzzle-set-objective-resolution.md)). No
tool records reviews of theory notes, so this file is the record.

## What was checked against what

- §1 against note 76's question and its account of 19:26 (lines 8–29),
  Prop. 8 (conditions 1–5), and the decision of 2026-11-26 on the second
  currency.
- §2 against Prop. 8 condition 3 and research-asks.md A2 and A4.
- §§3–4 against the 2026-11-26 coin decision ("trial and error is not a
  calculation"), CLAUDE.md rule 12, and note 88 §§4c–4e.

## What holds

- **The purpose.** Note 76 opens on "long stretches with nothing to do"
  and Anthony's request for interactions "available more often, that
  give the player something to think about and to spend on". His 19:26
  words make puzzles "the main side activity". Cited correctly.
- **Admissibility and size.** "Fewer than skills", Prop. 8, rule (b),
  Rule M″, "outsized" and the balance rule are correctly placed as
  constraints or as fixing size, not count.
- **N = 0 below N ≥ 1.** This follows: with no puzzle, the main side
  activity the purpose names is absent.
- **The A2 exit.** No source ranks counts, and settling the objective in
  a note first is what A2 asks.
- **P3.** Nothing can be applied before a DAG produced by P exists, and
  the only reference path is the stub's. That is right.

## Finding

**AI1 (Prop. 8 makes a puzzle exhaustible, so the purpose does not tie
above one). Must fix.** §2 says that with one open puzzle "there is
always something to think about", because it "can still be improved
until its bounded rate is reached". The note's own source, Prop. 8
condition 3, says the opposite about the stretches: "optimising
unlocked puzzles is finite … once they are solved as well as the player
can, only learning opens more."

- A puzzle at its cap, or at the best the player can reach, leaves the
  stretches empty again. That is exactly the state note 76 was opened to
  fix.
- So the purpose, "something to think about in the stretches", is not
  met "from the first puzzle on" across the course. It is met while
  some open puzzle still has room. That depends on how many puzzles
  there are and when they open, spread over the course, not on N ≥ 1
  alone.
- The same argument that gives P1 ("met for more of the course the
  earlier that puzzle opens") ranks sets above one puzzle as well: a
  set whose openings keep an unexhausted puzzle open through more of
  the course meets the purpose for more of it.

So the claim that the sourced objective ties across N ≥ 1 is not
shown, and A4's first exit (a tie) is not reached. Two ways to pass:

- **Derive the ranking the purpose gives.** For example, the share of
  the course in which some open puzzle is below its cap, as a function
  of the set's opening days. Then state what it needs that no source
  gives, such as how long a player takes to exhaust a puzzle. If that
  input is the only gap, and it is player behaviour, then the
  procedure-only rule (decision 2026-11-24) is a sourced reason why
  it is not an ask. Say that, rather than a tie.
- **Or show the tie survives exhaustion.** For example, a source that
  puzzles are never exhausted in practice. Prop. 8's bounded rate makes
  that hard.

## Corrections

**AI2 ("playtest stopgap" needs its basis restated).** P2 calls the
count "a playtest stopgap" and cites the 2026-11-26 clause "cadence,
threshold spacing, production rates and costs are prototype stopgaps,
tuned by playtest".

- Since then, the costs and rates under that clause have been made
  computations (note 85 Rules S and B, note 88), on Anthony's 23:08
  rule as recorded: "a number that comes from a calculation is
  implemented as that calculation, and trial and error is not a
  calculation". So the clause is a weak precedent.
- The count is better described as a chosen content input (CLAUDE.md
  rule 12: "only chosen inputs … are written"), chosen inside the
  feasible set, with the reason no rule determines it.
- State that, and say whether tuning it by playtest is still allowed
  under 23:08, given that no calculation determines it.

**AI3 (§4 overstates what note 88 computes).** "The largest count the
feasible set admits … note 88 §4e already computes that on any given
path." Note 88's calculation passes or refuses a given set. It does not
search over sets, which means which candidates and which opening days.
The largest admissible set is a search over subsets of candidates, so
it is not computed anywhere yet. Say it is computable by such a search,
or drop the claim.

**AI4 (P1's wording).** "Among the candidate puzzles, the set includes
one that opens as early as its units allow" can be read two ways:

- the earliest-opening candidate in the pool; or
- some candidate that opens at its own earliest moment, which every
  puzzle does by Prop. 8 condition 1.

The first is the one the argument supports. Say it. After AI1, P1 may
become part of the coverage ranking anyway.

## What a passing version needs

The tie above one puzzle derived with exhaustion taken into account,
or replaced by the coverage ranking with its missing input named
(AI1). The count's status stated as a chosen input, with 23:08
addressed (AI2). §4's claim corrected (AI3). P1 made unambiguous (AI4).
