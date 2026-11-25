# Trace review 5 (P step 2)

Independent reviewer, 2026-11-25, reading the bank after the rework for
[review 4](trace-review-4.md) (172 problems, 224 traces, 3,057 steps, 49
anchors). Findings as reported; dispositions follow.

## Findings: does not pass (narrowly)

Most of the bank would satisfy a careful teacher. Review 4's dispositions
hold (M-a as scoped; L1 partially).

### Severe

- **S-1.** `other_rectangle` (MCAS-2024-12c) chooses among three routes
  with no decision step, unlike every other family with competing methods
  (§7.16 rule 1; §7.15 items 10 and 13).

### Medium

- **M-1.** Creating common numerators (4.NF.2) is neither traced nor
  refused; it is the natural route in MCAS-2024-25, MCAS-2025-1 and
  NYSTP-2026-16.
- **M-2.** Doubling in the perimeter formula switches method at 12
  (`mul.double` vs adding), a bound, not teaching.
- **M-3.** "A goal minus what is done" is `rel.take_away` in NYSTP-2026-19
  but `rel.missing_part` in NYSTP-2025-27.

### Low

- **L-1.** "the only digit other than 0 in the ones is 0" (MCAS-2024-40 and
  others).
- **L-2.** `mul.one` for a 1 × that is never shown (`whole_times_test` with
  m = 1; NYSTP-2024-23).
- **L-3.** A 6 by 6 rectangle checked twice against the same side.
- **L-4.** One whole written two ways in MCAS-2026-4.
- **L-5.** NYSTP-2026-19 rounds 750 (judgment).
- **L-6.** Bounds choose the grain of comparing whole numbers and of
  divisibility (judgment).
- **L-7.** anchor-ins.decide_here names a "next" number it does not show;
  NYSTP-2024-35 "turn each mixed number into parts" with no mixed addend.
- **L-8.** MCAS-2026-8 stores a false statement where the key marks true
  ones; NYSTP-2024-24 unverified.
- **L-9.** Comparing decimals place by place neither traced nor refused
  (judgment).

## Dispositions

The rules adopted are LOG items 50–51.

| # | Disposition |
|---|---|
| S-1 | Fixed. `rect.meth_one`, `rect.meth_recall`, `rect.meth_divide` (LOG 50). |
| M-1 | Fixed. Creating common numerators is traced as part of the part-size method where one numerator is a multiple of the other (LOG 50). |
| M-2 | Fixed. Doubling is adding the sum to itself at any size (LOG 50). |
| M-3 | Fixed. NYSTP-2026-19 is a missing part (LOG 50). |
| L-1 | Fixed. "every digit in the ones is 0: write 0". |
| L-2 | Fixed (LOG 51). |
| L-3 | Fixed (LOG 51). |
| L-4 | Fixed (LOG 51). |
| L-5 | Kept: the item's story rounds every number it gives (LOG 51). |
| L-6 | Kept, with reasons (LOG 51). |
| L-7 | First fixed (the anchor reason names only the comparison it shows). Second kept: the target there is a mixed number, which the route turns into parts. |
| L-8 | Fixed for MCAS-2026-8; NYSTP-2024-24 checked against the item notes: the stem asks which is not true (LOG 51). |
| L-9 | Refused under §7.16 rule 11, recorded (LOG 51). |
