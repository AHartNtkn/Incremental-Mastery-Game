# 78. The time a gesture takes, in choosing drag or entry

**Status:** research (Claude, 2026-11-26); revised after [review 1](../reviews/theory/78-gesture-time-review-1.md) (F1–F7) [review 2](../reviews/theory/78-gesture-time-review-2.md) (M1–M5) and [review 3](../reviews/theory/78-gesture-time-review-3.md) (Q1–Q4). The proposed rule in §4 awaits re-review before it is adopted (CLAUDE.md rule 3). Governs: which step types may take a drag template (note 15 §7.18 rule 11; resolution of problem 38 §5); the locate term of the declared commit-time model. Update this line and the index row when it becomes a rule (CLAUDE.md, "How to settle an open question" step 4).

2026-11-26. Claude's research. Procedure only.

**The question.** §7.18 rule 11 (resolution of problem 38, §5) selects
each step type's template by, in order: feasibility; fewest auxiliary
families; **most types assigned a drag**; fewest types needing fields;
largest least evidence e; fewest medium commits; fewest visible
sentences; cheapest certification. Nothing in it, or in note 38's
criteria C1–C5, prices the time a commit takes. Should time constrain
which templates are feasible?

Measured on main, 2026-11-26 (`content/grade4/procedure/translation.json`,
`TRANSLATE.md` §1): of 214 grade 4 step types, 47 take the `number-board`
drag, the detents 0 to 434 in a 29 × 15 grid of 44 px cells. Each could
instead take a `number-field`, whose language (whole numbers of at most 7
digits) gives e = 1 − 10⁻⁷ against the board's 1 − 1/435 ≈ 0.9977. The
board wins only because the drag count is ranked before e.

## 1. What the texts already fix

- **Resolution of problem 38, §5**: the selection's priorities "are
  declared design conventions". That is the text a new criterion amends
  (review 2 M5), carried into §7.18 rule 11 on adoption.
- **Decision 2026-11-24, "Skill tests use declarative dragging by
  default"**, and note 38 H1: drag is the default; its own wording kept
  typing "where the answer is a number".
- **The declared commit-time model.** The durations stage (note 44,
  `content/grade4/procedure/durations.json`) declares, from Card, Moran &
  Newell (1980, 1983) and Kieras (1993), `commit:drag` = M + P + B + P + B
  and `commit:entry` from M + K + K up to M + P + BB + (n+1)K, with M
  0.6–1.35 s, P 0.8–1.5 s, B 0.1 s, K 0.12–1.2 s, and `extra_options`
  from 0 up to one M per option considered. This note uses that model and
  no other.
- **The course is planned in study minutes** (§7.6 Proposition 8, note
  44, the game's day plan).

## 2. Dominance with the player's operators shared

A commit's time depends on the player's operators θ = (M, K, P values).
The same player meets both templates, so M and K are shared, and only the
pointing distances differ by target (review 2 M2). The field is better in
every case the model admits when, for every θ in the box,

  t_entry(θ) < t_drag(θ) and e_entry ≥ e_drag.

For a response of n characters, with the field focused by pointing,
t_entry = M + P_f + BB + (n+1)K and t_drag = M + P₁ + B + P₂ + B + L,
where L is the time to locate the destination. M cancels. Taking the
worst case over the box (P_f and K high, P₁ and P₂ low, L at its least),
the field dominates only if

  L_min > P_f,hi + BB + (n+1)K_hi − P₁,lo − P₂,lo − 2B
        = 1.5 + 0.2 + 1.2(n+1) − 1.6 − 0.2 = 1.2(n+1) − 0.1 s,

which is 2.3 s for one character, **3.5 s for two digits** and 4.7 s for
three.

## 3. Under the declared box, rule 2 keeps every drag

The box sets the low end of `extra_options` (its only search term) to 0,
so L_min = 0 and no drag is dominated (review 2 M1). Declaring a
fourth-grader's K cannot change this, since a child's slowest K will not
be below KLM's adult worst; nor can on-screen keys, which only raise the
field's time. **The rule's content under KLM is entirely a locate-term
rule.**

The box's claim that "player variation is already in the box" means it
declares K for this instrument's players from an adult source. That claim
is unsourced for 9- to 10-year-olds (review 2 M4). It does not affect
rule 2. The gap has been passed to the grade 4 thread, which writes and
owns `durations.json` (the durations tool only reads it); until that file
carries a population source, this note is the record (review 3 Q4).

## 4. The board's locate time, bounded

Rule 2 quantifies over every operator vector of the box, so L_min is the
locate time of the fastest player the box admits. That is the rule's own
definition, not an assumption about who plays; with no declared
distribution over players, dominance is the only comparison the model
supports (review 3).

That player need not be practised. Each of the board's 15 rows starts at
a number shown on the board (0, 29, 58, …, 406). A player compares the
target with the row starts, then scans at most 29 cells of one row,
comparing whole numbers below 435, which is grade 4 content these items
use (4.NBT.2). That inspects at most 44 items, about 22 on average
(review 3 Q2). At the serial-search slopes of 20 to 30 ms per item for a
present target (Wolfe 1998, "What can 1 million trials tell us about
visual search?", *Psychological Science* 9(1)), that is about 0.5 to
0.7 s. At about 100 ms per item, the slope Hornof & Kieras (1997, CHI '97)
observed for mouse selection in menus of three to nine items, it is
about 2.2 s; 22 items is within about a factor of three of their data.
For one-character responses the targets 0 to 9 are the first ten cells
of the first row. Every figure is below the thresholds of §2 (2.3, 3.5
and 4.7 s).

These slopes were measured on other displays, so this is a bound
argued from them, not a measurement of the board. It is enough for the
verdict: **under rule 2 the board stays feasible.** (TRANSLATE.md should
declare that the detents show their numbers, which this argument and
review 3 assume.)

**Open question (CLAUDE.md rule 2).** What costs remain is a learner's
time before practice, and any search that does not use the row starts.
KLM, the durations box and rule 11 do not price time before practice.
Whether something should, and whether it would enter rule 11 or the
durations box, is a research question this note does not settle. A
board aligned to place value (ten per row) is not a free choice under
the current rules. With 44 px targets and one row reserved, the canvas
holds 15 rows, so ten per row reaches only 149. That changes which
types can take a board at all, and rule 11 would prefer the 29-wide board
on drag count and on e (review 3 Q3).

## 5. Rule (proposed)

1. The commit-time model is the durations stage's box. Its locate term
   L for a template whose destinations outnumber the options a
   choice-time source covers is declared from a source, as a lower and an
   upper bound.
2. **New feasibility criterion in rule 11** (amending the resolution of
   problem 38 §5): a drag template is infeasible at a step type when, at
   every required commit of every instance, the entry template has e at
   least the drag's and is faster for every operator vector of the box,
   with the player's operators shared (§2).
3. Rule 11's ordering is otherwise unchanged and runs on the feasible
   templates.

For grade 4 today, rule 2 removes no drag, the board included (§3–§4).
It would remove a drag only where a sourced L_min exceeds the §2
threshold.

Residual: KLM predicts practised, error-free time. Rule 2 says nothing
about a learner's first meeting with a layout; that is the open question
at the end of §4.
