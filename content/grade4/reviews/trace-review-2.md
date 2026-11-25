# Trace review 2 (P step 2)

Independent reviewer, 2026-11-25, reading the bank as committed in 32e2b73
(after the rework for [review 1](trace-review-1.md)). Findings as reported;
dispositions follow in their own section.

## Findings: the bank does not pass yet

**Read:** note 15 §7.3, §7.15 items 9–13 and §7.16; note 40 F4–F5; note 43
Q1; brainstorm 08 §5; LOG.md, trace-review-1.md, productions.py and
teacher.py; every bank problem's step and rule counts, about 60 traces in
full covering every family type, and all 25 anchors. No files edited.

**Where the rework stands.** Most of the first review's grain fixes hold:
facts are bounded, carry, zero and lend decisions are recorded, and
rounding works on the digits. The story fix (item 4) does not hold. The two
"answered, not changed" calls on methods (LOG 18 and 19) are not sound. The
rework added a new kind of problem: the general methods are applied to
trivial operands (×1, ×10, 0-columns), which puts decisions with no real
choice and steps nobody writes into Split's input.

### A. Severe: these change the units

1. **Stories are restated situation tags, not the item's story.** Every
   sentence names its own structure (MCAS-2024-12b "The area and one side
   are known. How long is the other side?"; NYSTP-2024-30; NYSTP-2025-44;
   MCAS-2025-29a "There are equal groups. How many in all?" twice). `op.*`
   is still a table lookup, defined only when the hidden `situation`
   equals its tag. Recognising the situation in a real story is not on any
   trace. The sentences need the instance's actual story text.
2. **No step binds numbers to operations.** The sentences carry no
   quantities; `mul.fact g:l,g:w` and the like take givens directly, so the
   choice of which story quantities go into which operation is hidden.
   Note 43 Q1 keeps the choice of operands as a decision. Clearest where
   two sentences are identical (MCAS-2025-29a, MCAS-2026-32, NYSTP-2024-32)
   and NYSTP-2024-44.
3. **`op.*` is keyed by situation, not by the option picked.** Three
   productions pick ÷ and two pick −. LOG 14 says they are keyed by the
   option; §7.15 item 13 says one choice node per selected option. Fix with
   a recognition step (situation read from the sentence, keyed by the
   sought pattern, §7.15 item 10) followed by an operation choice keyed by
   option, or a recorded reason the merged form is right.
4. **The production refuses a correct answer (LOG 19).** A learner who
   writes 7 × n = 14 (MCAS-2025-29b, NYSTP-2026-41) or ? × side = area
   (MCAS-2024-12b, NYSTP-2025-22, NYSTP-2026-44) fails the step check. That
   form is a different `eq.write` and a different option (×), not "the
   same equation solved the same way".
5. **The card look-ahead is still one step.** `card.fits` is a
   permutation search over all remaining cards (MCAS-2026-12d s21, s24).
   The learner's reasoning is not refined. The 9674 trace skips trying 7
   in the hundreds and goes to 6, breaking "from the largest card down";
   the free pick among fitting cards is not recorded.
6. **The factor search decides after acting, with a rule that is not the
   taught one (LOG 17).** `factor_pairs` divides before `fac.decide_try`
   (MCAS-2024-30 s3–s11 and others). The stop rule divides n by the
   stopping number in full (MCAS-2024-30 s33–s41). The taught partner rule
   stops when the next number tried is already a partner found, a
   recognition with no division.
7. **The grade 4 divisibility methods are absent.** MCAS-2026-37 tests 53
   for 2, 3, 4 and 5 by full division (124 steps); 4.OA.4 tests 2 by
   even/odd and 5 by the last digit. The method switch follows production
   bounds, not teaching (53 ÷ 5 a long division, 53 ÷ 6 one `div.qdigit`).
   Rule 11 needs those methods traced, or a reason they are not admitted.
8. **Decisions with no rival** (§7.15 item 13). `sub.decide_no_regroup`
   with a bottom digit of 0 (86 cases) and `add.decide_no_carry` after
   0 + digit.
9. **The general methods are applied to trivial operands.** MCAS-2025-14a
   10 × 1 through a chart; MCAS-2025-9 360 ÷ 4 by full partial quotients
   then 90 × 1 (23 steps for a quarter turn); NYSTP-2024-24 1 × 15 by
   partial products; MCAS-2024-28a 0.2 to hundredths through 100 ÷ 10
   (`pv.times10` exists; s7, s8 unused); MCAS-2025-14c chart and term for
   60 before 6 × 3; 62 `mul.fact` by 0 or 1, 86 subtractions x − 0.

### B. Medium: grain, missing steps, misleading reasons

10. **Partial products hide the place inference.** 44 unused
    `pv.term_tens` results; which place the product lands in is decided
    only by picking `pv.term_hundreds`, with no step for it.
11. **The running-total rows are inconsistent** (bring-down by `copy` in
    one place, reuse without it in others: MCAS-2024-8, MCAS-2025-25).
12. **The tick value is coarse and never used.** `line.tick_unit` does a
    difference, a division and a multiplication in one step and its result
    is unused; MCAS-2026-36 counts ticks from the hundredths difference
    with no division by the tick value.
13. **Misleading place names.** MCAS-2026-36 s7–s10 "subtract the ones /
    tens" on hundredth counts.
14. **The make-a-whole decision is missing** in NYSTP-2025-44 s19 and
    possibly other improper-to-mixed traces (`whole_times_mixed`).
15. **The fact bounds are asymmetric.** `add.fact` accepts 16 + 2 but
    `sub.fact` refuses 18 − 16, so 18 − 16 is done by column subtraction
    with regroup decisions (MCAS-2024-30), and an exact fact's remainder is
    found by column subtraction in `divide`.
16. **The same decision production serves different goals**
    (`cmp.decide_settled`/`decide_next_place` for digit comparison,
    place-count equality and wholes-then-fractions; `cmp.digits` for place
    counts). Per §7.15 item 13 a choice is keyed by its goal.
17. **`pv.compose` where nothing reads the result** (46 unused results).
18. **Unused results stand in for missing inputs** (MCAS-2024-38
    `pv.place_of` results unused while `pv.term_tens` depends on them;
    MCAS-2024-28c "above or below" not an input of the subtraction).
19. **Shapes are not all counted** (MCAS-2025-30, NYSTP-2026-30); that the
    wholes are the same size is never checked.
20. **Insertion has silent placements**: the first number placed with no
    step, and "go lower" with nothing below ends with no placing step
    (MCAS-2026-29, MCAS-2026-13).

### C. Families vs items

21. NYSTP-2024-44 is tagged NY-4.OA.3b (reasonableness by estimation);
    record the evidence that the scored response is exact.
22. The other checked mappings (MCAS-2024-34, MCAS-2026-6, MCAS-2025-36,
    NYSTP-2026-19) now match their items.

### D. Low or cosmetic

23. Anchor reasons refer to things the anchor does not show (six
    anchors). Split and the anchors were rerun before this review; §7.16
    puts the review before Split.
24. MCAS-2025-29b s1 and NYSTP-2026-41 s1: the reason does not match the
    sentence.
25. "3ths" (MCAS-2025-36 s6); "3 × 9: first 3 × 9" (MCAS-2024-8 s15).

### Review 1 findings, rechecked

Holds: 1 (residual B15), 2, 5 (residual B12, B19), 7, 8 in method (B10,
A9), 9 (adds A8), 10, 11, 12 (A9), 13 (A9), 14, 15, 16 in form (A9), 17,
19 (A9, B10), 21–28, 31–33, 35, 37, 38, 40–42. Partial: 6 (A5), 18 (B17),
29, 30 (B18), 34 (C21), 36 (A4), 39 (D23). Does not hold: 3 (A6), 4
(A1–A3), 20 (rule 11 has no "adds no unit" exemption; lining up compares a
column at once and groups ties, step types insertion lacks; it is the
commonly taught grade 4 method). LOG 17, 18 and 19 are not sound.

**Order to fix:** A1–A4 and A6–A9 first (they change Split's units), then
A5, B10–B12, B15–B17, then the rest.

## Dispositions

The rules adopted are LOG items 26–37. Each finding:

| # | Disposition |
|---|---|
| A1 | Fixed. Each story is written with the instance's numbers in our own words (LOG 27); no sentence names its structure. |
| A2 | Fixed. A `bind.*` step takes the clause and the chosen operation and gives the operands in order; the arithmetic takes them as inputs (LOG 27). |
| A3 | Fixed. `op.add/sub/mul/div`, keyed by the option picked; the situation is the deciding feature, with the reason recorded in LOG 27. |
| A4 | Fixed. The multiplication form is a second traced method with `eq.write_missing` and `mul.missing_fact` wherever the unknown factor is a fact (LOG 28). |
| A5 | Fixed. The look-ahead is replaced by digit bounds with backing up (LOG 35). For "any", the order of trying is free, so the 9674 trace trying 6 first is a route of the method. |
| A6 | Fixed. The decision comes before the trial and compares the number with the last partner found; no stopping division (LOG 29). |
| A7 | Fixed. Ones-digit tests for 2, 5 and 10 beyond the facts; the division route for those is refused under rule 11 (LOG 30). |
| A8 | Fixed. Columns with a 0 or missing digit have no carry or regroup decision (LOG 31); a place with 0 units has no divide decision (LOG 33). |
| A9 | Fixed. ×1, ×10/100/1000 and x − x have their own one-step rules; x ± 0 columns bring the digit down; 360 ÷ 4 is 11 steps and the ×1 is gone (n = 1); 0.2 vs 0.89 turns 2 tenths into 20 hundredths (LOG 31–33, 36). One-digit facts with 1 inside a division (1 × 3 = 3 used) stay: they are entries of the table the learner writes. |
| B10 | Fixed. Terms of a factor are written only where a place product needs them, and `pv.unit_product` is the place step (LOG 32). |
| B11 | Fixed. Every sum or difference is a new row and every digit brought down is a copy (LOG 31). |
| B12 | Fixed. `line.tick_unit` is gone; the line is read by counting, dividing and counting ticks (LOG 36). |
| B13 | Fixed in wording: column reasons name "the tens digits" of the counts. |
| B14 | Fixed. `make_wholes` records the decision in `sum_times` and `whole_times_mixed`. |
| B15 | Fixed. `sub.fact` has the bounds of `add.fact` (LOG 31). |
| B16 | Fixed. Place counts use `cmp.whole` and their own decisions; mixed wholes have `mix.decide_wholes_*` (LOG 36). |
| B17 | Fixed. A running total is read off once; a quotient only where used. Copies of a digit that a later row replaces remain: they are digits of a written row. |
| B18 | Fixed. `pv.digit_value` takes the place found; `dist.decide_*` sets the subtraction order (LOG 36). |
| B19 | Fixed. Every shape's parts are counted and checked; equal wholes are a given of the picture (LOG 36). |
| B20 | Fixed. Every number is placed by a step, and lining up is traced (LOG 34). |
| C21 | Checked against the publisher's scoring guide: the scored answer is exact (LOG 37). |
| C22 | No change. |
| D23 | Fixed. Anchor reasons are rewritten from the anchor's own inputs. Split and the anchors were rerun only so that the checker runs; they stay provisional until a review passes the reworked traces. |
| D24 | Fixed. The reasons are now generated from the clause and the method. |
| D25 | Fixed. Fractions are named in words (thirds, eighths); the partial-product reasons are rewritten. |

On the rechecked review 1 findings: 3, 4, 20 and the partial ones are covered by A1–A7, B17, B18 and C21 above. LOG 17, 18 and 19 are struck.
