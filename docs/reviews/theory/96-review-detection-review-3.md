# Theory review 3 of note 96

**Reviewer:** Review the pipeline and records tools (independent)
**Reviewed:** note 96 and note 94 §1 at 44af5fd5; `m9.py --sets m7,m7b` rerun at 44af5fd5
**Declared question:** are review 2's findings resolved, and do the claims follow from their inputs?
**Verdict:** fail (one input row misstates its source; the decision itself holds)

## Resolved

- **Review 2 F1.** §1's reviewers option, §2, the §3 heading and the
  sampling derivation are restored. "Which d" and the table sit under §3.
  `grep '^#'` gives §§1–5.
- **The interval.** "Which d" gives [0.20, 0.51], 0.199 to 0.507, with R1
  at most 0.50 and R* reaching 0.507. Those are the extreme values `m9.py`
  prints for the rows without prior exposure. With review 2's runs, r = 2
  beats r = 1 on the interval, with a tie at 0.507 when t_p = 3.
- **R2's reason** is now the A6 one, and it holds.
- **§5** says 52 windows.
- **Note 94 §1's corner wording** now matches `n94-c9.py` at every point
  review 2 ran. Note 94 §1 holds.

## F1. §2's d row describes rows that `m9.py` does not print

This is `m9.py --sets m7,m7b` at 44af5fd5, theory rows, without prior
exposure:

| other-window matches | R1, the next full review | R*, any later review |
|---|---|---|
| left out | 0.321 [0.199, 0.463] | 0.321 [0.199, 0.463] |
| counted in both | 0.345 [0.222, 0.486] | 0.368 [0.244, 0.507] |

With all findings, d runs from 0.403 to 0.456, and the intervals from 0.281
to 0.581.

§2 says something different on every count:

- **The windows.** It reads "0.35 [0.22, 0.50] on the 32 windows with
  fix-made defects (R1)" and "0.32 [0.20, 0.46] on all 40 theory windows".
  `m9.py` does not split windows that way. It computes one value over
  every theory window. The 0.32 and 0.35 values differ by the
  other-window choice, not by which windows are counted.
- **The R1 counted interval.** Its upper end is 0.486, not 0.50.
- **R\*.** §2 gives "0.35 counting other-window matches (R*: any later
  review, top 0.507)". The counted R* value is 0.368. The R* row with
  matches left out is 0.321.
- **The all-findings rows.** §2 gives "0.40–0.42 [0.28, 0.56]". `m9.py`
  gives 0.40–0.46 [0.28, 0.58]. "Which d" also says these rows "reach
  0.56".

The interval the decision uses, [0.199, 0.507], is right. So this changes
no rule. But §2 is the note's record of its inputs and their source, and
as written a reader who reruns `m9.py` cannot find the rows it names.

**To pass:** restate §2's row, and "Which d"'s "(0.32 to 0.35)" and
"0.56", from the table above.
