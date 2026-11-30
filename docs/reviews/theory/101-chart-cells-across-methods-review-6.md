# Theory review 6 of note 101: chart cells across an instance's methods (round 3, reader B)

**Verdict: fail (X1; X2 is minor).**

- §3's weak dominance of O4 over O2′ under study minutes is valid as far
  as it goes. Rule C″ is a least colouring, and `measure.py` reproduces
  every number.
- But the comparison fixes the keys and rows before the objective is
  applied, and drops renumbered keys because "no rule asks for it". The
  binding objective does price keys.
  - Renumbering ordinals per instance moves products that `pv.compose`
    reads out of the working row.
  - Each such product read from the working row is a missing `copy`
    commit (note 79 §2.2; decision 2026-11-26 "Column digits are
    committed at their chart cell").
  - On the bank, per-instance keys need 19 copies against 53 under
    today's keys.
- An option that takes the per-instance keys with Rule C″'s least
  colouring (O5 below) is not weakly dominated by C″, and does not
  dominate it either. So the options are still not separated under the
  objective the note itself adopts.

- **Reviewer:** thread "Review note 101 round 1 (reviewer B)", one of the
  two independent readers of round 3 (decision 2026-11-30 "Two independent
  reviewers read each review round of a theory note"). The procedure
  followed is that decision, decision 2026-11-30 "Reviews run until
  clean", and note 97's GG.
- **Read:** reviews 1 to 4, as the brief asks.
- **Not read:** the other reader's round 3 review. None was on main when
  I wrote this review. When I pushed, reader A's review had landed as
  review 5 (`be53728`), so this one is review 6. I saw only its commit
  subjects, after this review was written and committed, and have not
  opened its files.
- **Reviewed:** [note 101](../../theory/101-chart-cells-across-methods-resolution.md)
  and [`101-measurements/measure.py`](../../theory/101-measurements/measure.py),
  both at `a612204a`.
- **Declared question:** is §3's weak dominance under study minutes (O4
  against O2′, Rule C″) a valid separation? Does `measure.py` reproduce
  it?
- **Method:**
  - I read note 79 §§2–2.2, note 15 §7.18 rules 7, 10 and 11 with
    amendments (i) to (vi), note 78 §§1–4 and §7, note 80 §3.1, note 81
    §§1 and 3, research-asks.md A4, and decision 2026-11-26 "Column
    digits are committed at their chart cell".
  - I ran `measure.py`.
  - I wrote
    [`101-chart-cells-across-methods-review-6-measure.py`](101-chart-cells-across-methods-review-6-measure.py).
    It reuses `measure.py`'s functions (signatures, co-offer test, least
    colouring, `o2keys`) and adds the copy count and O5.

## Checked (holds)

- **`measure.py` reproduces §§1 and 3.**
  - 107 problems in 43 families; 4 refused; 25 distinct commits with two
    or more cells; 0 with different rows; 114 shared cells.
  - 53 conflicting pairs: 10, 38, 1 and 4.
  - Cell totals: 551 for first-fit, O1 and the least colouring alike.
  - Family cells: O2′ 484 against C″ 359. C″ draws fewer in 11 of 43
    families and more in no (column, row) (the script asserts this).
  - Targeted commits: 193 with fewer cells under C″, 195 equal, 0 more.
  - 0 compiling problems whose cells change.
- **O4 at its least is at most O2′ in every (column, row) of every
  instance, by construction.** A colouring never uses more colours than
  vertices, so this holds over Θ, not only on the bank.
- **The locate term is in the box.** Note 78 §2 writes t_drag = M + P₁ +
  B + P₂ + B + L, "where L is the time to locate the destination". Note 80
  §3.1 (adopted as rule 11 (iv)) prices it by the worst-case count of
  inspected items with a shared positive slope. For a commit whose
  gesture targets a cell, the destinations are the cells drawn. So with
  keys and rows fixed, O4's locate time is never above O2′'s, and it is
  strictly below at 193 bank commits. That is weak dominance under the
  binding objective. No other cited criterion separates O4 and O2′:
  rule 11's criteria tie, and so does (vi)'s carrier count.
- **The least colouring and its tie-break** answer reviews 3 W2 and 4 G2.

## Findings

**X1. Keys are fixed before the objective is applied, but the objective
prices them. Renumbering keys per instance saves 34 missing `copy`
commits on the bank, so O5 (per-instance keys with Rule C″'s colouring)
is neither dominated by C″ nor dominant over it. The options are not
separated.**

- §2 says renumbering ordinals per instance "changes rows … No rule asks
  for it, and it is not needed for any option here". It then compares
  only options with today's keys. But note 79 §2.2's ordinal ("its
  ordinal among that production's products in the column") is stated for
  one worked solution, like the count (round 2). Whether it is counted
  per trace or per instance is part of the same open question. A4 asks
  that every option be evaluated, and "no rule asks for it" is not an
  evaluation.
- **What keys change under the objective.** A product's row is "answer"
  only if `pv.compose` reads its key at every occurrence over Θ. A product
  that `pv.compose` reads, but that sits in the working row because its
  key is read only sometimes, needs a `copy` commit from the working cell
  to the answer cell. Note 79 §2.2 says so ("the missing step is `copy`"),
  and so does decision 2026-11-26 "Column digits are committed at their
  chart cell" ("A no-carry answer digit read by pv.compose under a key
  read only sometimes is a missing copy step (trace review)"). Each such
  `copy` is a drag commit: M + P + B + P + B under the box, at least 2.4 s at every operator vector
  (M 0.6, P 0.8 and B 0.1 at the box's low end).
- **Measured on the bank** (script part 1), of 494 occurrences that
  `pv.compose` reads directly:
  - 53 sit in the working row under today's keys (with rows by the Tally
    rule over the bank as Θ). That figure is 121 with the record's rows
    over certify's Θ.
  - 19 sit there under round 1's per-instance keys (with rows by the
    same rule).

  Per-instance keys separate method A's and method B's products, so
  fewer keys are read only sometimes. Today's keys thus need 34 more
  `copy` commits on the bank. Review 2 V3's one answer-to-working case is
  included in the 19, so the net effect runs the other way to the one
  §2 cites.
- **O5 against C″, like for like** (script part 2). Both use the least
  colouring, and both use rows by the Tally rule over the bank as Θ.
  - Family cells: O5 353, C″ 348. O5 draws more in 3 families and fewer
    in 1.
  - At targeted commits, O5 has fewer cells in the (column, row) at 16
    and more at 28.

  So C″ wins locate time at some commits, and O5 wins 34 whole commits.
  Neither is at most the other at every commit, so weak dominance does
  not apply. The total depends on how often each family is studied,
  which the course plan gives and which is not computed yet (note 81 §4
  item 3 hit the same operating point).
- §3's dominance argument is valid only within options that share keys.
  "O2′ never saves a minute against O4" holds for O2′. It does not
  separate the options the decision has, because how keys are numbered
  is one of the choices.
- **For a pass:**
  - List per-instance keys as a dimension of the options. O5 is one
    combination, and O2 is another.
  - Evaluate it under the same objective, counting the `copy` commits
    that each keying forces as well as the locate time.
  - Either derive a separation, which needs more than per-commit
    dominance here because the commit sets differ, or name the unknown
    (the course's study frequency per family, or the trade between a
    commit and a few inspected cells) and go on to A5.
  - The figures above are for the bank as Θ. Over certify's Θ they will
    differ, and the record's rows already give 121.

**X2 (minor). §3 says rule 11 "never reaches" a choice between layout
constructions. Rule 11 selects the build, layout included. So the time
criterion amends rule 11 and should be placed as one.**

- §3: "Here the objective ranks two constructions of the same cells,
  which rule 11 never reaches, before the canonical tie-break."
- Rule 11 is "Selecting the build, jointly", with feasibility "rules
  1–10" first. Rule 10 is the layout rule ("Keep only layouts …"). So
  the joint tuple includes the layout, and two layouts that tie on every
  criterion go to "least canonical encoding of the whole tuple". That is
  the text's answer when nothing ranks them.
- A study-time criterion placed before that tie-break is an amendment of
  the kind notes 80 (iv) and 81 (vi) made. Rule 11 lists both with their
  places. This one needs a stated place relative to (vi), and a banner
  on rule 11, not only on note 79 §2.2.
- **For a pass:** state the criterion as an amendment of rule 11, with
  its place in the order, and add it to §5.
