# 78. The time a gesture takes, in choosing drag or entry

**Status:** research (Claude, 2026-11-26); revised after [review 1](../reviews/theory/78-gesture-time-review-1.md) (F1–F7), [review 2](../reviews/theory/78-gesture-time-review-2.md) (M1–M5), [review 3](../reviews/theory/78-gesture-time-review-3.md) (Q1–Q4) and [review 4](../reviews/theory/78-gesture-time-review-4.md) (R1). The proposed rules in §5 and §7 awaits re-review before it is adopted (CLAUDE.md rule 3). Governs: which step types may take a drag template, and what a number board's destinations are (note 15 §7.18 rules 8, 9 and 11; resolution of problem 38 §5); the locate term of the declared commit-time model. Update this line and the index row when it becomes a rule (CLAUDE.md, "How to settle an open question" step 4).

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

**The outcome, plainly (review 4 R1).** The current rules produce an
interface no careful designer would ship. A child adding 7 + 8 in the
ones column drags two digits onto a wall of 435 numbered cells and finds
15. Measured on the certificates (`largest_result`): 17 of the 47 board
types never give a result above 9, 5 give only 0 or 1, 31 never exceed
20, 40 never exceed 99, and only 7 go past 99. §§2–4 show that a time
criterion alone (rule 2) cannot remove the board. §6 traces the board to
four missing or undeclared criteria, and §7 settles the two this note can
derive, which changes the grade 4 boards.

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

Rule 2 is sound but, on its own, changes nothing a player sees. §7 is
the part that does.

## 6. Why the board is selected: four missing criteria

1. **No bound on destinations.** §7.18 rules 6 and 9 provide N, a
   declared cap on a drag's reachable destinations, and rule 9's
   parametrized drag asks only that the image cover the type's required
   outputs. Grade 4 declares no N, "because the selection maximizes the
   least e anyway" (TRANSLATE.md §1), so one board serves every type.
2. **e rewards padding.** Under the blind law (uniform over the
   template's distinct responses), e = 1 − a/m grows with m, so rule 11's
   "largest least e" prefers 435 cells to the 19 a column sum can give.
   Responses the step can never have as its answer are foils no guesser
   who knows the question would pick.
3. **Slips are zero.** The able law is "always a legal correct
   response", so a mis-drop costs nothing in the selection.
4. **Fit to how the operation is written, and learnability.** Rule 8
   says entry is faithful when the assessed act is producing the written
   string. A column digit is written by hand in its column; the board
   neither looks like that nor teaches it. Time before practice, which
   KLM does not model, is one part of this.

## 7. What can be derived: criteria 1 and 2

**Functional foils (criterion 2).** In multiple-choice research, options
that examinees almost never choose do not function: they add nothing to
an item's discrimination, and most items have no more than two functioning
distractors (Haladyna & Downing 1993, "How many options is enough for a
multiple-choice test item?", *Educational and Psychological Measurement*
53(4); Rodriguez 2005, "Three options are optimal for multiple-choice
items: a meta-analysis of 80 years of research", *Educational
Measurement: Issues and Practice* 24(2)). A response the step type can
never have as its answer is distinguishable by format alone, so it is
such a non-functioning foil. Counting it in g overstates separation (C4).

Let R_T be the step type's certified result set: the union over every
family certificate of the results the type takes (rule 7(d) makes the
template one per type, so the union is over families). For **ranking**
in rule 11 ("largest least e"), compute g with the blind responder
uniform over the template's responses that lie in R_T. Rule 8's
feasibility test keeps its declared law, so no assignment that is
feasible today becomes infeasible through this.

Under that measure, a board's ranking e is the same whether it shows
R_T's span or 435 cells, and equals the field's.

**Destinations sized to the type (criterion 1).** With ranking e
unchanged by cells outside R_T's span, extra cells only add locate time:
the row-start search of §4 inspects more row starts and longer rows as m
grows, and every serial-search slope in §4 is positive. So the padded
board is dominated, in the sense rule 2 uses, by the board of R_T's span.
The derived destination set is the contiguous range min R_T … max R_T.
It is contiguous so that its order stays searchable.

**Layout and the cap N.** Within that range, rows of ten whose starts
are multiples of ten let the tens digit name the row and the ones digit
the cell. That is the place-value decomposition the bank's traces already
use (`pv.split`), so the board performs no unit's step: the player still
computes the result and then places it. It replaces §4's comparison with
15 row starts by a digit read. On grade 4's declared canvas (1,280 × 720
px, 44 px targets, one row reserved: 15 rows), rows of ten hold 150
detents. So **N = 150** for the number board, derived from the canvas
and the layout. A type whose range exceeds it cannot take the board.

### Proposed rule (with §5)

4. **Ranking evidence counts only functional foils.** Rule 11's "largest
   least e" uses g under the blind law uniform over the template's
   responses in R_T. Rule 8's feasibility is unchanged.
5. **A number board shows its type's range.** A number-board template
   for type T has detents min R_T … max R_T, in rows of ten starting at
   multiples of ten. It is infeasible for T when that range has more than
   N detents (N = 150 on grade 4's canvas), or when it has one detent
   (rule 8: e = 0).

**What changes for grade 4**, computed from `largest_result` over the
certificates (all minima are 0):

| Types | Range | Board after |
|---|---|---|
| 3 (`pv.all_zero`, `pv.zero_out`, `sub.self`) | {0} | infeasible (one detent); next template under rule 11 |
| 2 (`div.self`, `frac.as_whole`) | 0–1 | 2 detents |
| 29 | up to 19 | at most 20 detents, two rows |
| 9 | 22–100 | 23 to 101 detents, at most 11 rows |
| 4 (`ang.read`, `ang.count_degrees`, `ang.straight`, `ang.full_turn`) | up to 170–360 | infeasible (over N); next template under rule 11 |

So 40 types keep a board, each sized to what the step can give, and 7
move to their next template. That three types always answer 0 is note
77's question about constant outcomes, not this note's.

## 8. What stays open

- **Slips (criterion 3).** Every board keeps 44 px cells, so the slip
  rate per drop is the same across boards and does not change §7. It does
  bear on drag against field. No source in the repo gives slip rates for
  9- to 10-year-olds with a mouse or a keyboard, so this is open.
- **Fit and learnability (criterion 4).** Whether a column digit should
  be placed in its column rather than chosen on a board, and how to price
  time before practice, are open. Neither KLM, the durations box nor rule
  11 prices them. A research note, or an ask under `docs/research-asks.md`,
  is the next step; this note does not settle them.

Residual: R_T is computed from the certificates, so a family added later
can widen a type's range. The board is then recomputed with the record,
like every other derived value.
