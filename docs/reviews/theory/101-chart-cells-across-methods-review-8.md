# Theory review 8 of note 101: chart cells across an instance's methods (round 4, reader A)

**Verdict: fail (I1, I2).** The settled results in §7 hold: 7(a) is per
state, O1's only defect is the four refused problems, and the least
colouring's count is a lower bound that C″ attains. But the first exit's
premise, "under the box as recorded they tie", contradicts §7's own next
paragraph. The declared box prices a `copy` commit as a whole drag, and the
options differ in `copy` commits. Measured on the bank, per-instance keys
need a copy only where today's keys also do, except at one occurrence in
`mul_then_add`. So under the declared box the options are ordered almost
everywhere, not tied, and the course plan's frequencies are not shown to be
needed. Separately, "nothing decides, so the status quo runs" does not
follow. On the bank C″ is identical to O1 on every problem O1 builds and
also builds the other four, so O1 is not among the undominated feasible
choices that note 37 Q3 says to report.

- **Reviewer:** thread "Review note 101 round 1 (reviewer A)", one of the
  two independent readers of round 4 (decision 2026-11-30 "Two independent
  reviewers read each review round of a theory note"). The procedure
  followed is that decision, with decision 2026-11-30 "Reviews run until
  clean" and decision 2026-11-26 "Review findings are measured defects".
- **Not read:** the other reader's review of round 4 (review 7). It was
  pushed while I wrote this one, so this one is review 8. I saw only its
  commit subject in `git log`, after both findings here were measured and
  written, and I have not opened the file. I read reviews 1 to 6. Reviews 1, 4
  and 5 are mine.
- **Reviewed:** [note 101](../../theory/101-chart-cells-across-methods-resolution.md)
  at `11b596e0`.
- **Declared question:** are research-asks.md A4's first exit and §7's
  "what runs meanwhile" right?
- **Method:**
  - I read research-asks.md A1, A2 and A4, note 37 Q3's answer (the
    "undominated feasible choices" sentence), note 78 §2 (L), note 79
    §2.2 on the missing `copy`, and grade 4's `durations.json`.
  - I wrote
    [`101-chart-cells-across-methods-review-8-check.py`](8STEM-check.py), which loads review 6's
    script. Per family, it counts the occurrences `pv.compose` reads
    directly from the working row (a missing `copy`), under today's keys
    and under per-instance keys. Both use rows by the Tally rule over the
    bank, as §7 and review 6 count them. It also records, per occurrence,
    which of the two needs the copy.

## Checked (holds)

- **The quotations.** Note 78 §2's L ("the time to locate the
  destination") is quoted as written. So are note 37 Q3's "report the
  undominated feasible choices" and A4's first exit.
- **The copy counts.** 494 occurrences are read directly. 53 of them need
  a missing copy under today's keys and 19 under per-instance keys (121
  under the record's rows), as §7 says.
- **"What is settled here".** All three items follow from §§1 and 3, as
  checked in reviews 5 and 6.
- **The O2′–C″ tie under a box with no destination term.** Both use
  today's keys, so they need the same copies. No declared term counts
  cells. So they tie.

## Findings on the question

**I1. The declared box does not tie the options. It prices `copy` commits,
and on the bank per-instance keys need fewer of them in every family but
one. The first exit's premise fails, and the course plan's frequencies are
not shown to be needed.**

- §7, "The exit", says: "under the box as recorded they tie", and "study
  minutes under the declared box, also ties them, because the box has no
  destination term".
- The paragraph above it says a missing `copy` "is a whole drag, priced by
  the box". `commit:drag` is a declared term (M + P + B + P + B). O5 keeps
  C″'s colouring but changes keys, so it changes how many copies are
  needed.
- So under the declared box, cells cost nothing and copies cost a drag
  each. O2′ and C″ tie with each other. O5 does not tie with either.
- **Measured** (check script):
  - Per-instance keys need a copy at 1 occurrence where today's keys do
    not (`mul_then_add`, the MCAS-2025-29a case review 2 V3 found).
  - Today's keys need one at 35 occurrences where per-instance keys do
    not.
  - By family, per-instance keys need fewer copies in 7 families
    (`angle_missing`, `closest_left`, `equiv_test`, `estimate_total`,
    `larger_perimeter`, `rect_perimeter_units`, `sum_times`).
  - They need the same in 3 (`add_multi`, `mixed_sub`, `mul_2by2`), where
    the same occurrences need it under both.
  - Only `mul_then_add` is mixed, with 1 occurrence each way.
- So under the declared box O5 is at least as fast as C″ and O2′ at every
  occurrence outside `mul_then_add`, and faster at 35. That is not a tie
  "for every option", which A4's first exit needs.
- **The frequencies.** §7 says the totals "need each family's study
  frequency, which comes from the course plan", and takes A2's exit on
  that input.
  - Course-plan weights are needed only to add a family where one option
    wins to a family where the other wins. Under the declared box no
    family on the bank is like that.
  - Rows and keys are per family, as the record's `rows` already are. So
    the only open comparison is inside `mul_then_add`, between its own
    instances. That needs the family's draw over Θ, not the course plan.
  - Under the note 78 L reading, cell counts enter too. Then families can
    differ in direction (review 6 measures O5 against C″ on cells), and
    the frequencies might be needed. The note should say that the input
    depends on the reading.
- The bank stands in for Θ here, as it does throughout the note.
  certify.py, which already solves every method of each instance, would
  give the same counts over Θ.
- **For a pass:**
  - Withdraw "under the box as recorded they tie".
  - Evaluate O5 against C″ and O2′ under the declared box (copies priced,
    no destination term), per family. Take the exit that comparison gives:
    the second exit if it separates (it does, except possibly inside
    `mul_then_add`), or A5 or A2 for what remains.
  - Give the course plan's frequencies as an input only under the reading
    that needs them.

**I2. "Nothing decides, so the status quo runs" does not follow. On the
bank, O1 is dominated by C″, so it is not one of the undominated feasible
choices the note itself cites.**

- §7 cites note 37 Q3: for a partial order, "report the undominated
  feasible choices". It then runs O1.
- `measure.py` prints that C″ changes no cell of any problem compile.ts
  builds today. So on the 103 problems O1 builds, C″ gives the same items,
  the same cells and the same times under every reading of the box.
- On the other 4, O1 gives no item. Because the compiler refuses a whole
  run, it also blocks the interfaces stage for every grade 4 family, as §7
  says. C″ builds them and meets 7(a), rule 10 and rule 11 (§3).
- So C″ is at least as good as O1 on every problem and every criterion,
  and strictly better on four. O1 is dominated, and the undominated set
  does not contain it. Under the declared box, O5 is undominated as well
  (I1).
- Over Θ, C″'s family count exceeds O1's only where an instance's least
  colouring exceeds its per-trace maximum. There O1's per-trace assignment
  cannot be valid: it would be a colouring with fewer colours. So O1
  refuses that instance or breaks 7(a) on it. Any extra cells C″ draws are
  the price of building an instance O1 cannot build. Whether that is worth
  it is the comparison A4 asks for, not a reason for O1.
- A1's status quo is the option that runs if nothing is learned. It is the
  baseline for an ask's no-decision rows. It does not make a dominated
  option the meanwhile choice when the derivation already rules it out.
  The note hands the result (four problems out by `refused`, or the whole
  interfaces stage blocked) to grade 4 without weighing it.
- **For a pass:** say what runs meanwhile from the undominated set: C″,
  O5, or a stated way to choose between them. Or show what makes O1 not
  dominated over Θ.
