# 78. The time a gesture takes, in choosing drag or entry

**Status:** research (Claude, 2026-11-26); the proposed rule in §4 awaits an independent review before it is adopted (CLAUDE.md rule 3). Governs: which step types may take a drag template (note 15 §7.18 rules 6, 9, 11); the instrument's commit-time model. Update this line and the index row when it becomes a rule (CLAUDE.md, "How to settle an open question" step 4).

2026-11-26. Claude's research. Procedure only.

**The question.** §7.18 rule 11 (resolution of problem 38, §5) selects
each step type's template by, in order: feasibility; fewest auxiliary
families; **most types assigned a drag**; fewest types needing fields;
largest least evidence e; fewest medium commits; fewest visible
sentences; cheapest certification. Nothing in it, or in note 38's
criteria C1–C5, prices the time a commit takes. Does it need to?

Measured on main, 2026-11-26 (`content/grade4/procedure/translation.json`):
of 214 grade 4 step types, 47 take the `number-board` drag, a 29 × 15 grid
of the numbers 0 to 434 (TRANSLATE.md §1). Single-digit sums
(`add.fact`), counts and angle readings are answered by finding the result
among 435 targets. Each would otherwise take a `number-field`, which has
larger e (its language is every whole number of at most 7 digits).

## 1. What the texts already fix

- **§7.18 rule 6** lets the instrument declare bounds ε, N, d; grade 4
  declares none. **Rule 9**: a bounded drag exists only if m ≤ N.
- **§7.18 rule 8**: e = 1 − s − g under the declared laws.
- **Resolution of 38, §5**: the later priorities (medium commits,
  sentences, certification cost) "are declared design conventions"; the
  drag count and e "determine optimal assignments under C2–C4".
- **The cost unit of learning is study time.** §7.6 Proposition 8 prices
  lessons in minutes; the game plans each day for the player's study
  minutes (`game/README.md`, "Today"); note 44 sets standard durations.

So time is already the currency the course is planned in, but the
template selection never sees it.

## 2. Commit time is computable from declared conventions

The keystroke-level model (Card, Moran & Newell 1980, *CACM* 23(7); 1983,
*The Psychology of Human-Computer Interaction*) predicts expert task time
as a sum of operators: K (a keystroke, 0.08 to 1.20 s by typing skill,
0.28 s for an average non-secretary typist), P (pointing with a mouse,
1.10 s), B (a button press or release, 0.10 s) and M (mental preparation,
1.35 s). Choosing one of n ordered alternatives adds a term growing with
log₂ n (Hick 1952; Hyman 1953; for ordered numeric menus, Landauer &
Nachbar 1985, CHI '85). These are published conventions, computable
without learner data (C1).

Under KLM, with the field focused at the commit and b the declared
seconds per bit of the locate term:

- a drag: M + P + B + P + B + b·log₂ m = 3.75 s + b·log₂ m;
- a field of c characters: M + (c + 1)·K.

For a two-digit result on the board (m = 435, log₂ m ≈ 8.8) with b = 0.15
s: the drag is about 5.1 s; the field is 1.35 + 3K, from 2.2 s (K = 0.28)
to 5.0 s (K = 1.20). The field is faster across KLM's whole range of K.
For a two-option chip against typing a five-letter word: the drag is
about 3.9 s; the field is 1.35 + 6K, faster only when K < 0.43 s.

## 3. The board is dominated

At every two-digit board commit the field has larger e and smaller time.
The board wins rule 11 only because "most types assigned a drag" is
ranked before e and time is not ranked at that point. That criterion stands
for "hands-on by default" (C2–C4). A drag that costs the learner more of
the study budget than typing and separates less is dominated on both
quantities the course is built on, so preferring it does not serve the
default it encodes.

## 4. Rule (proposed)

1. **The instrument declares a commit-time model** (§7.18 rule 6): the
   KLM operators K, P, B, M and the locate coefficient b, each sourced for
   the instrument's user population, or KLM's published values with the
   source named. No per-type list.
2. **A drag is admissible at a step type only if,** at every required
   commit of every instance, its predicted time is at most that of the
   type's entry template under the same model, or its e is larger.
   Equivalently, rule 9's N is computed per type from the model instead of
   left undeclared.
3. Rule 11's ordering is otherwise unchanged and runs on the admissible
   templates.

## 5. What this decides and what it leaves

It decides the board question for grade 4 from declared numbers: with any
K in KLM's range, two-digit board results go to fields. Whether two-option
chips stay drags depends on K for 9- to 10-year-olds, which the grade 4
instrument must source (no value is invented here). The rule can be
applied by the record stage (`tools/translate.py`), which already counts m
at every commit, so it is a grade4-tools change through
`docs/workflow-correction.md` once this note is reviewed.

Residual: KLM predicts error-free expert time, not a learner's first
encounter with a layout; it ranks templates, it does not set durations
(note 44 does). It also says nothing about whether a layout shows the
structure a method works on (columns for column addition); that is §7.18
rule 10's initial layout, left to the translation review.
