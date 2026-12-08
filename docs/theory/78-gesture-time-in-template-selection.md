# 78. The time a gesture takes, in choosing drag or entry

**Status:** withdrawn (2026-12-08). Its rules prescribe how numbers are presented (boards, chart cells, digit trays), and no rule may prescribe how any subject matter is presented (the project lead, 2026-12-08); a component is designed by its maker and judged by the general tests of note 163. The grade 4 code built from it (`content/grade4/procedure/tools/translate.py`) stands until each component is remade. Its earlier status: adopted rule (P §7.18 rule 11), after review 1 (F1–F7), review 2 (M1–M5), review 3 (Q1–Q4), review 4 (R1) and review 5 (U1–U6) and review 6 (pass; V1 wording applied, V2 to grade4-tools). Rules 2, 4 and 5 amend note 15 §7.18 rules 9 and 11. Applying rule 5 waits on the certify stage recording `results` (§7.1) and being re-run. Governs: which step types may take a drag template, and what a number board's destinations are (note 15 §7.18 rules 8, 9 and 11; resolution of problem 38 §5); the locate term of the declared commit-time model.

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
four missing or undeclared criteria. §7 settles the two this note can
derive, which changes the grade 4 boards, and note 79 works the other two.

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
where L is the time to locate the destination (*under the adopted model of notes 80 and 81, L counts responses, not drop destinations such as chart cells: [note 101](101-chart-cells-across-methods.md) §7*). M cancels. Taking the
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

### 7.1 The result set R_T, recorded (review 5 U1)

Both rules below read R_T, the step type's **certified result set**: the
whole-number results the type takes over every family's Θ. No tool
records it today. The certificates store `largest_result`, a maximum
only, and the earlier table here assumed every minimum was 0, which is
false (`div.self` and `frac.as_whole` always give 1).

The record is a grade4-tools change (the grade 4 thread builds
`tools/certify.py` and `tools/prove.py`):

- `certify.py` enumerates Θ, so it records `results`, the sorted set of
  each type's whole-number results, beside `largest_result`. That set is
  exact.
- `prove.py` declares `largest` per type in each proof. It also declares
  the result set per type, and its replays refuse a result outside it.
  That is a chosen input checked by replay, like `largest` now.

R_T is the union of `results` over the certificates.

**Measured meanwhile (a lower bound, not R_T).** For the table below I
took the results on the bank's traces, plus 3,000 seeded draws of each
family whose certificate lists a board type (`certify.grid`, solved by
the catalog's solvers). Every value seen is in R_T, but R_T may hold
more. One finding needs the certify stage re-run anyway: `rel.arrays`
gives 60 on the bank and in the draws, while every certificate records
at most 50. The certificates are older than the families.

### 7.2 Functional foils for ranking (criterion 2; review 5 U2, U5)

A response the step type can never have as its answer is told apart by
its format alone. This note **declares** a convention: for ranking, the
blind responder knows the type's range R_T and guesses uniformly within
it. The multiple-choice literature motivates this. Options few
examinees choose add nothing to an item, and most items have no more
than two options that work as distractors (Haladyna & Downing 1993,
"How many options is enough for a multiple-choice test item?",
*Educational and Psychological Measurement* 53(4); Rodriguez 2005,
"Three options are optimal for multiple-choice items: a meta-analysis
of 80 years of research", *Educational Measurement: Issues and Practice*
24(2)). It does not establish the convention. Those studies define a
non-functioning distractor empirically, by how rarely it is chosen, and
an erring learner can produce a value outside R_T (reversing 15 into
51). So the restriction is a choice, stated as one.

**Where |R_T| = 1 the convention does not apply.** There, knowing the
range is knowing the answer. For `ang.straight` the range {180} *is* the
fact. A blind responder who knew it would have the skill, and every
template's ranking e would be 0. Under rule 11's "largest least e over
required contexts", that would give every grade 4 build a least ranking
e of 0, and the criterion would stop separating anything. So for these
types the ranking uses rule 8's declared law unchanged. That is today's
rule, under which their e is positive.

The steps themselves are unchanged. They stay on the trace, are
committed, and are units as the split made them. Rule 5 below takes the
board from them.

### 7.3 Destinations sized to the type (criterion 1; review 5 U3, U4)

With ranking e unchanged by responses outside R_T, every extra
destination only adds locate time. §4's search inspects more row starts
and longer rows as m grows, and every serial-search slope there is
positive. So the board's **detents are R_T itself**, not its span. A
board that adds padding inside the span (`pv.unit_product`,
`scale.one_interval` {1, 2, 5, 10, 50, 100}, `mul.fact`) adds the same
locate time as padding outside it. Order stays searchable because the
detents keep fixed positions, as follows.

**The layout, mostly derived (review 6 V1).** Layouts are in the
declared menu that rule 11 selects from (resolution of problem 38 §5).
Three candidates fit the declared canvas (TRANSLATE.md §1: 29 columns ×
15 rows of 44 px, one row reserved):

- rows of ten, from 0 to 149;
- **hundred charts side by side**, where the hundreds digit names the
  chart, the tens digit the row and the ones digit the column. Two
  10 × 10 charts with a one-column gap take 21 columns and a third does
  not fit, so they cover 0 to 199;
- a 29-wide grid that draws only R_T.

Rule 11 itself picks the charts over rows of ten. Its "most types
assigned a drag" counts `ang.read` and `ang.count_degrees` (up to 180),
which only the charts can hold. Between the charts and the 29-wide grid,
every rule 11 criterion ties for grade 4, and the selection would fall to
the canonical-encoding tie-break. **Only that last step is chosen.** The
charts are declared as the instrument convention (rule 6) because each
digit of a value names one coordinate of its detent, so its position
reads off its place-value decomposition (`pv.split`). That is a
locate-time argument. It would be a dominance under §2 if digit-reading
were sourced as no slower than §4's row-start search, and it is not. It
is preferred to the tie-break because the tie-break orders encodings,
not players.

In the charts, each value of R_T sits at its position. A cell whose value
is not in R_T is not a detent and is not drawn, and a row or chart with
no detent is left out. So m = |R_T|. The positions are fixed per type,
not chosen per instance, so the board leaks nothing (rule 7(c), rule
10). The bound N of rule 9 for this layout is the range of positions,
0 to 199, not a count.

### Proposed rule (with §5)

4. **Ranking evidence counts only functional foils.** For a type with
   |R_T| ≥ 2, rule 11's "largest least e" uses g under the blind law
   uniform over the template's responses in R_T. For |R_T| = 1 it uses
   rule 8's declared law. Rule 8's feasibility is unchanged. R_T is the
   union of the certificates' recorded `results` (§7.1).
   *Amended* (decision 2026-11-30 "Ranking e: the range exception for
   |R_T| ≥ 2 needs both §7.2's reason and its consequence (note 98)"):
   for |R_T| ≥ 2, a template is ranked under rule 8's law where
   [note 98](98-ranking-degenerate-contexts.md) §5's conditions
   (a) and (b) hold.
5. **A number board shows its type's results, at their place-value
   positions.** A number-board template for type T has one detent per
   value of R_T, laid out in hundred charts side by side (hundreds,
   tens and ones as chart, row and column). Cells outside R_T are not
   drawn. It is infeasible for T when R_T has a value outside 0 to 199
   (the declared canvas holds two charts), or has one value (rule 8:
   e = 0).

**What changes for grade 4.** These figures come from the lower bound in
§7.1, so they are provisional until the certify stage records `results`:

| Types (sampled R_T) | Board after |
|---|---|
| 11 with one value: `pv.all_zero`, `pv.zero_out`, `sub.self` {0}; `div.self`, `frac.as_whole` {1}; `geo.side_count` {4}; `pv.units_in`, `dec.in_units` {10}; `pv.unit_product` {100}; `ang.straight` {180}; `ang.full_turn` {360} | infeasible (one detent); next template under rule 11 |
| 19 with at most 10 values (column digits, facts with a small range) | at most 10 detents |
| 8 with 11 to 20 values (`add.fact` 2–19, `sub.fact`, `add.missing_fact`, …) | 11 to 20 detents |
| 7 with 21 to 100 values (`mul.fact` 31 values in 4–81, `mul.one`, `pv.count_units`, `frac.unit_count`, `rel.arrays`, `add.digit_on`, `line.count_on`) | one chart, only the values in R_T |
| 2 with over 100 values (`ang.read` 10–170, `ang.count_degrees` 10–180) | two charts |

So 36 of the 47 board types keep a board, each showing only what the
step can give, and 11 move to their next template. Nine of the 36 have
gaps in their span, and for those the board is smaller than the range
(`scale.one_interval` 6 detents, not 100; `pv.tens_count` 18, not 100;
`mul.fact` 31, not 78). Whether a type with one value in the draws has
more in Θ (`geo.side_count` can give 3; `pv.unit_product` can give 10 or
1,000) is settled by the recorded `results`, not here.

## 8. What stays open, and where it is worked

- **Slips (criterion 3)** and **fit to the written form (criterion 4)**
  are opened as research in [note 79](79-column-digits-and-slips.md)
  (review 5 U6). It has already measured where the column digits come
  from. The traces give every column digit a computable place on a
  chart, the layout has no chart, and 503 commits on the bank put an
  answer digit on a board instead of at its place. It also states a
  candidate rule: drop the digit into its place, from a tray of R_T.
  Slips do not change §7, since every board keeps 44 px cells.
- **Time before practice**, which KLM does not model, is part of note
  79's Q1.

Residual: R_T comes from the certificates, so a family added later can
widen a type's results. The board is then recomputed with the record,
like every other derived value.
