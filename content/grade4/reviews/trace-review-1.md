# Trace review 1 (P step 2)

Independent reviewer, 2026-11-25. Findings as reported; dispositions follow.

## Findings: the bank should not pass yet

**Scope.** I read all 172 problems in `content/grade4/procedure/bank/*.json`, which includes 17 `anchor-*` problems. I also read `productions.py`, `tools/teacher.py`, `tools/catalog.py`, `families.md`, `items.csv` and LOG.md. I judged them against note 15 §7.3 and §7.16 rules 1–13, note 40 F5, note 43 and brainstorm 08 §5. I edited no files.

**Verdict.** A careful teacher would not yet accept the bank as showing every step a learner takes. Every step does replay correctly. The problems are grain and method:
- several productions are too coarse;
- several hide a sub-step a teacher would write;
- some decisions are missing, for example carrying, and a 0 in the quotient;
- several "givens" are not literally displayed, so a step is being done for the learner;
- the column methods are the later-grade standard algorithms, not the grade 4 place-value strategies.

### A. Severe: these would change the units or skills

1. **One production covers both facts and multi-digit mental work.**
   - `add.w100` allows any sum up to 100. The bank uses it for 80 one-digit facts and also for two-digit sums with regrouping: MCAS-2025-4 s3 is 27+15, and MCAS-2024-8 s10 is 27+5 with a carry.
   - `sub.w100` likewise: MCAS-2024-4 s2 is 90−17, and MCAS-2024-28c s7 is 64−16, both with regrouping. There are 7 such borrows in the bank.
   - `div.w100` with a quotient above 10: NYSTP-2025-17 s7 is 48÷3=16 in one step, while the same family uses long division above 100.
   - Split will treat "3+0" and "27+15" as one unit. Each production needs to be split into the fact and the multi-digit computation (expanded, or a call).
2. **`test.divides` is one step for any n ≤ 100 and k ≤ 12.** Examples: MCAS-2026-37 s4–s19 ("does 7 divide 53?"), MCAS-2026-37 s7 (53÷3), NYSTP-2024-37. Outside the multiplication facts, a 4th grader finds this by dividing or skip-counting. Only a fact recall is one step.
3. **The factor-pair stopping rule hides a product and is not the grade 4 method.**
   - `fac.decide_try` and `fac.decide_stop` use "k×k ≤ n" (MCAS-2024-30 s3/s7/s11/s14, MCAS-2026-37 s21: "8 × 8 is more than 53"). The product k×k is never produced as a step.
   - Grade 4 teaches stopping when the next number tried is already the partner of a pair found.
   - Related: `test.divides` followed by `div.w100` (MCAS-2024-30 s4+s5, s8+s9) writes one mental act, dividing and seeing nothing left, as two steps.
4. **Story relations are supplied as fixed givens.**
   - The `relation` inputs (`take_away`, `how_many_groups`, `equal_groups_total`…) and `context` (`all_must_fit`) are not on screen; the story text is. Under §7.16 rule 9, an input that is not literally displayed must be produced by a step.
   - Recognising the situation from the story is the hard part. With the tag supplied, `op.*` and `rem.decide_*` become table lookups.
   - Affected: every `op.*` step (e.g. MCAS-2025-22 s1, NYSTP-2024-44 s1/s17/s31) and `rem.decide_round_up` (NYSTP-2024-44 s31).
   - The tags also mix situation types. `take_away` is used for missing addend (MCAS-2025-22), missing angle part (MCAS-2024-4) and mixed missing addend (NYSTP-2025-27), with the reason "a whole and one of its parts are known", which is part–whole. `how_many_groups` is used for area ÷ side (MCAS-2024-12b, NYSTP-2026-44).
5. **Quantities read off a picture are stored as numbers.** Counting the shaded parts, the shapes, the marks or the ticks is the core skill of these items, and it is not a free reading.
   - `mixed_from_model`: NYSTP-2026-37 `shaded=[12,12,5]`.
   - `frac_from_model`: NYSTP-2026-30.
   - `model_product`: MCAS-2025-30, NYSTP-2026-24.
   - `scale_read`: MCAS-2025-14a, where `marks=3` and `per_mark=2`; the value of one mark has to be worked out from the labels.
   - `dec_plot`: MCAS-2024-29 and MCAS-2026-36, where `step` (the value of one tick) is given. Working out the tick value is the step the item tests.
   - `frac_plot`: MCAS-2026-6, where `tpw` is given and s1 is just `copy`, "count 5 ticks". The counting is the step and it is not on the trace.
6. **Rounding-to-cards (`round_cards`, MCAS-2026-12a–d), flagged by the builder in LOG 13.**
   - `card.least` and `card.greatest` hide a look-ahead: whether the remaining cards can still complete a number in range. In 12d s4, choosing 6 for the hundreds needs "tens ≥ 5 is still possible with 7". Too coarse.
   - `rnd.lowest` and `rnd.highest` (s1, s2) hide halving the unit and then subtracting (4000−500=3500, and 4499). Too coarse.
   - For `want="any"`, the trace silently picks the least card. A free choice among valid cards is not recorded, and rule 11 (one trace per admitted method) is open.
7. **Rounding up hides the addition.** `rnd.up` takes the whole number (NYSTP-2024-12 s3: 16,921 → 17,000; MCAS-2024-40 s3/s6/s9). It hides adding 1 to the rounding digit, and the carry when that digit is 9 (e.g. 49,960 → 50,000). It should work on the chart digit: add one there, then zeros after.
8. **The column methods are not the grade 4 taught methods.**
   - 4.NBT.5 and 4.NBT.6 (and NY's versions) call for strategies based on place value: partial products, area models, partial quotients. The standard algorithms are 5.NBT.5 and 6.NS.2.
   - `mul_1digit`, `mul_2by2`, `mul_test`, `div_1digit`, `div_exact` and `div_word` all use the standard algorithm (MCAS-2025-25, NYSTP-2026-35, MCAS-2024-8). The units from Split would be standard-algorithm units.
   - At least a partial-products or partial-quotients trace should exist per family. Rule 11 already requires one trace per admitted method.
   - Column addition and subtraction (4.NBT.4) are correct for grade 4.
9. **Missing decision: carrying.** `column_add` and `mul_by_digit` never record "carry / don't carry". Subtraction records regroup / no regroup in every column (`sub.decide_*`). Carrying is the same kind of choice. Examples: MCAS-2025-25 s4/s5, s24–s26; MCAS-2024-8 s3/s4.
10. **Missing decision: a 0 in the quotient.** When the part brought down is smaller than the divisor, the trace goes straight to `div.qdigit → 0` with no decision step. Examples: MCAS-2024-36 s7, NYSTP-2025-28 s17, NYSTP-2026-13 s14, MCAS-2024-3 s17, NYSTP-2024-30 s11. Leaving out this 0 is the classic error, and the other columns do record `div.decide_divide`.
11. **Missing decision: borrowing across a zero.** When the next place is 0, the learner decides to go further left. Nothing records that. In MCAS-2025-22, s5 jumps from the ones to the hundreds.
12. **`whole_times_test` uses an invalid rule.** It reasons "different denominators → not equal" (`test.equal(a_d,c_d)` then `logic.and`). NYSTP-2024-24 gets the right answer (5×3/4 vs 15/20: False) for the wrong reason, and the rule would also reject 30/8 = 15/4. It should compare as fractions, e.g. through a common denominator.

### B. Medium: grain or missing steps

13. `dec.hundredths` covers both reading "0.37 → 37" and converting tenths ("0.4 → 40"). The second is the classic 0.4 vs 0.37 misconception, and it is hidden. Split it into: read the digits, then tenths × 10 (`pv.times10`). Seen in MCAS-2024-28a/28c, MCAS-2025-26.
14. `pv.combine` hides the 0 placeholders when the parts skip a place. MCAS-2025-7a s5 is 60000+300+80+1 = 60381, with a thousands place that holds nothing. This is the key difficulty of the item.
15. `mix.trade_whole` (4 1/4 → 3 5/4) and `mix.carry_whole` each do two operations in one step: −1 whole and +d parts. Seen in NYSTP-2024-22 s2, NYSTP-2025-27 s3, NYSTP-2026-26.
16. `ang.turn_degrees` computes 360×n/d in one step. That is fine for 1/4 (MCAS-2025-9), but the bounds allow 5/12, which needs ÷12 and then ×5.
17. `ang.read_scale` computes the outer-scale reading as 180 − the inner reading. A learner reads the outer number directly. The production misdescribes the act, and the given `ray` is an inner-scale value the learner never sees on the outer scale.
18. `pv.compose` is one production for two different acts: "bring down: 1 and 6 make 16" in long division, and "read the product off the chart". Merging them will merge units. Reading off the chart is arguably not a step at all, because the written digits already are the answer.
19. Numbers already in the chart are written into it again. A learner would not do this.
    - `order_whole` MCAS-2026-29 splits `a` three times (s1, s4, s12) and `c` twice.
    - `forms_compare` MCAS-2024-7c s9/s10 repeats s1/s5.
    - `mul_2by2` composes each row and then splits it again (MCAS-2025-25 s10, s18–s21; NYSTP-2024-44 s11–s12).
    - `mul_area_model` NYSTP-2024-34 re-splits the running total each time (s11, s18, s25).
    - `estimate_total` MCAS-2024-40 s20.
20. `order_whole` sorts by insertion with pairwise full comparisons. Grade 4 lines the numbers up by place and compares each place across all of them. Where each number goes is never recorded as a decision.
21. `compare_big` (NYSTP-2026-9, MCAS-2025-7b) has no step checking that both numbers have the same number of digits, and no "stop at the first different place" decision.
22. Some reasons claim a check that is never made:
    - `dec_between` MCAS-2024-28b s3 says "still less than 49" with no comparison step.
    - `between_units` MCAS-2025-14d s3 says "still less than 8,000" with no comparison step.
    - `model_product` checks only shapes 1 and 2 (MCAS-2025-30 s2 has 3 shapes).
    - `mixed_from_model` never checks that the last shape is the part-filled one.
23. Some steps are decisions in name only:
    - `frac.decide_vs_half_more` and `frac.decide_vs_half_less` (NYSTP-2025-39 s2/s4) record the result of a comparison (2n vs d) as a decision with options `>`, `<`, `=`. It is an inference, not a choice of method.
    - The `rem.decide_*` production ignores whether there is a remainder. `rem.decide_round_up` would say "one more" with remainder 0. The feature should include remainder > 0.
24. `expanded`: a zero digit is skipped with no step ("0 tens: no term"). Seen in MCAS-2024-7c, where `a` = 5350 has 0 ones, and NYSTP-2026-1.
25. `dec_plot` method: MCAS-2024-29 converts 0.6 to 60 hundredths, subtracts 0, then divides by 10. A grade 4 learner counts 6 tenths. The `0 − 0` and `÷` steps would not be written.
26. Area model, NYSTP-2024-34. Two problems:
    - tens × tens is done as ×10 twice (s4, s5) when `pv.times_pow10` is available.
    - The reasons "ones × tens: 5 × 4" should say 5 × 40; the same applies to "multiply the ones by the tens digit" in `mul_2by2`.
27. `between_test` MCAS-2025-36 converts all three mixed numbers to improper fractions. A teacher compares the wholes first.
    - The middle givens are `m_w=5, m_n=0`, which would be displayed as "5 0/5". That is not a real display.
    - Also see item 33 on whether the family fits the item.
28. `name.read` (LOG 13): one step is acceptable for 1–999, except names with an inner zero ("eight hundred one"), where the 0 placeholder is hidden. Low to medium.
29. Steps that are too fine:
    - `regroup_units` NYSTP-2024-23 s1: "1 groups of 1,000 is 1,000".
    - `convert_compound` MCAS-2025-14c s2–s7: column multiplication of 60×3 including "0 × 3". A teacher writes 3 × 6 tens = 18 tens = 180.
30. `digit_ratio` MCAS-2024-38: locating which place the digit is in is not a step; the code indexes it.

### C. Families vs items (from `items.csv`, `families.md` and LOG)

31. MCAS-2024-34 is a word problem with both addition and subtraction of mixed numbers (LOG 5). It was mapped to `mixed_add`, so the subtraction steps are missing.
32. MCAS-2026-6 is tagged 4.NF.A.1 (equivalent fractions), but the instance has `tpw = d`, so no equivalence happens; the trace is one `copy`.
33. MCAS-2025-36 is tagged 4.NF.A.2, which compares fractions with different numerators and denominators. The `between_test` family uses one shared denominator d, so it may not sample the item.
34. Check these against the source's standard text; I am not certain:
    - NYSTP-2026-19 (`sub_two`, LOG 7) and NYSTP-2024-44 (`mul_then_group`) are tagged NY-4.OA.3b.
    - I believe 3b is the estimation and reasonableness part. If so, LOG 7's choice to drop the estimation in NYSTP-2026-19 removes the obligation the item samples.
35. `straight_test` MCAS-2024-20 gives the rays as compass directions (70°, 240°). An item would show a figure. These givens are not what is displayed, and the trace hides the actual recognition.
36. MCAS-2025-29b and NYSTP-2026-41 (`equation_div`): 4.OA.3 asks for a letter for the unknown. `eq.write` produces "14 ÷ 7 = ?" while its reason says "with a letter". The alternative equation 7 × n = 14 has no trace.
37. NYSTP-2025-27 (`mixed_missing`) answers "0 3/4". A teacher writes 3/4.
38. MCAS-2024-12c (`other_rectangle`) checks only 1 against l. The reason "its sides are not 6 and 6" states more than the step checks. Only one of the admitted answers (factor pairs) has a trace.

### D. Low or cosmetic

39. The 17 `anchor-*` problems (family `step:…`, givens `in0`, …) are already in `bank/`, which is before Split. They have no problem statement, and their reasons refer to another problem (anchor-pv.ones: "keep the ones digit of 24 in the ones"). They must not be weighted in D, and Anchor is step 4 of P.
40. 125 of the 172 traces end without the base `ans.state` commit, while the other 47 have it. The answer-slot commit is base but should still be on the trace (§7.16 rule 3), so this is inconsistent.
41. `order_units` reasons read "is a m shorter than a km?" when the result is a three-way relation. `square_side` NYSTP-2024-30 picks ÷4 (s1) before it establishes that a square has 4 sides (s2).
42. `dec_closest` MCAS-2024-28c does not record "keep the closer candidate" as a choice. All three candidates are below x, so a teacher would simply pick the largest.

### On the builder's LOG item 13 grain list

| Production | Verdict | Where |
|---|---|---|
| `card.greatest` / `card.least` | Too coarse | Item 6 |
| `rnd.up` | Too coarse | Item 7 |
| `rnd.down` | Acceptable | — |
| `dec.hundredths` | Too coarse for tenths | Item 13 |
| `pv.combine` | Too coarse when a place holds nothing | Item 14 |
| `name.read` | Acceptable except inner zeros | Item 28 |
| `unit.factor` | Acceptable (one recalled fact) | — |

**Suggested order of fixes:** items 1–5 and 8 first, because they change which units Split will find. Then the missing decisions in 9–11, then the rest.

## Dispositions (builder, 2026-11-25)

Every finding was acted on or answered. "Fixed" means the productions,
methods or families were changed and the bank rebuilt; the rebuilt bank
passes `procedure/check.py` (stage units). Where a finding was answered
without the change it suggests, the reason is given and the call is in
[`../LOG.md`](../LOG.md).

| # | Disposition |
|---|---|
| 1 | Fixed. `add.w100`, `sub.w100` and `div.w100` are gone. Facts are `add.fact` (one addend ≤ 9, sum ≤ 19), `sub.fact` (difference of a fact) and `div.fact` (quotient ≤ 10, exact); everything larger goes through the column methods or partial quotients. |
| 2 | Fixed. `test.divides` holds only inside the facts (n ≤ 10k, k ≤ 10). Outside them the trace divides and tests the remainder (`test.zero`). |
| 3 | Fixed, with a different stop rule. Each number tried is divided into n; the trace stops when the number tried passes its quotient (`fac.decide_try`/`fac.decide_stop` on [k, quotient]). This is the partner rule applied to every quotient, it writes no hidden product, and the division and the remainder test are separate steps because they are separate acts on the page (the division is written out). |
| 4 | Fixed. A story is a given list of sentences, each displayed as its text; `op.*` and `rem.*` take the sentence itself as input. The sentence's `situation` is the meaning of its text, used by the production to check the pick the way a digit's value settles a rounding decision; it is not a separate hidden input. Situation types were corrected: missing addend, missing angle part and mixed missing addend are `missing_part`; area ÷ side is `missing_factor`. `rem.decide_*` now takes the remainder as an input and is undefined when it is 0. |
| 5 | Fixed. Shapes are displayed as [parts, shaded] and counted (`cnt.parts`, `cnt.shaded`, `cnt.items`); a scale is {intervals, level} with its labelled top mark, read by `cnt.intervals`, `cnt.level` and a division; number lines carry their intervals and the tick value is worked out (`line.tick_unit`, or a quotient of ticks per part); the count on is a step (`line.count_on`). |
| 6 | Fixed. `rnd.lowest`/`rnd.highest` are gone: the trace halves the unit (`pv.half_unit`), subtracts and adds, then steps back one. Card choice is now a check per card tried (`card.fits`: with this card here, can the cards left still land in the range?) and a decision (`card.decide_take`/`card.decide_next`), from the largest or smallest card down. For "any", there is one trace per number the cards can make (rule 11). |
| 7 | Fixed. Rounding works on the chart: decide from the next digit, `pv.digit_up` on the rounding digit with the 10 carried on when it was 9, zeros after, the higher places kept. |
| 8 | Fixed. Multiplication is partial products (each place of one factor times each place of the other, then added); division is partial quotients place by place (count the units of the place, decide divide or 0, the quotient digit, what it uses up, subtract). Column addition and subtraction stay (4.NBT.4). |
| 9 | Fixed: `add.decide_carry`/`add.decide_no_carry` in every column where something is added. |
| 10 | Fixed: `div.decide_zero`/`div.decide_divide` at every place, with the 0 written once the quotient has started. |
| 11 | Fixed: `sub.decide_look_further`/`sub.decide_lend_here`, and the lending chain through the zeros. |
| 12 | Fixed: both sides become counts of parts, compared as fractions over a common denominator, then `test.is_equal`. |
| 13 | Fixed: `dec.read` reads a decimal as a count of its last place's unit (0.4 is 4 tenths); tenths and hundredths meet through the common-denominator decision, so 0.4 → 40 hundredths is a written step. |
| 14 | Fixed: `pv.combine` is gone; terms are added in columns, so an empty place is written as 0. |
| 15 | Fixed: trading a whole is `cnt.prev` on the wholes and an addition of d parts; making a whole is a subtraction of d and `cnt.next`. |
| 16 | Fixed: 360 is recalled (`ang.full_turn`), divided by d, then multiplied by n. |
| 17 | Fixed: the protractor reading is the displayed pair [inner, outer]; the decision picks the scale and `ang.read` reads that number. |
| 18 | Fixed in part. Long division no longer uses `pv.compose` (it counts units with `pv.count_units`). Reading a number off the chart stays a step: putting digits together into one number is a place-value act a learner can get wrong (dropping an empty place), so it is kept for the translation step to decide whether it is typed. |
| 19 | Fixed: a number's chart is written once per trace, and a number read off a chart keeps that chart for later work. A number that came out of a fact or a term is written into a chart when column work needs it, which is the act of writing it in columns. |
| 20 | Answered. Insertion with pairwise comparisons is kept as the method, now with the insertion recorded as a decision (`ins.decide_here`/`ins.decide_lower`) and each number's chart and place count written once. Lining up all four by place is a second admissible method; LOG item 18 records why it is not traced. |
| 21 | Fixed: `compare_big` counts places first (`pv.count_places`, compared), then goes place by place with a decision to stop or go on. |
| 22 | Fixed: the comparisons are steps (`cmp.whole` in `dec_between`, `compare_big` in `between_units`); every shape is counted. |
| 23 | Fixed: the half benchmark is an inference (`mul.double`, then `cmp.whole`), and `rem.decide_*` takes the remainder (see 4). |
| 24 | Fixed: `pv.decide_no_term` for every 0 digit. |
| 25 | Fixed: the count of tenths is the count of ticks; nothing is converted or divided when the line is in tenths. |
| 26 | Fixed with partial products: each partial product is a fact and one place-value term, with reasons in the real values (80 × 30 = 2,400). |
| 27 | Fixed: the family takes three mixed numbers with their own denominators, compares the wholes first, then the fractions. |
| 28 | Accepted as the reviewer allows; inner-zero names are LOG item 13. |
| 29 | Fixed: `regroup_units` uses how many of one unit make the other; 60 × 3 is one fact and one term. |
| 30 | Fixed: `pv.place_of` finds the digit's place on the chart. |
| 31 | Fixed: new family `mixed_add_sub`. |
| 32 | Fixed: the instance is generated with two ticks per third, so the item's equivalence is on the trace. |
| 33 | Fixed by 27. |
| 34 | NYSTP-2026-19 is now `estimate_left` (round to tens, then subtract), the estimate the item scores. NYSTP-2024-44 keeps its exact answer: the item asks for the number of containers, and the remainder decision is on the trace; LOG item 7 is struck. |
| 35 | Fixed in form: the figure is one displayed given (the two rays), and recognising the straight angle is the step. |
| 36 | Fixed: the letter is a given and is written into the equation. The equation in multiplication form is not traced (LOG item 19). |
| 37 | Fixed: no wholes means the answer is the fraction alone. |
| 38 | Fixed: one trace per admissible rectangle, each found by the factor search and checked against both given sides. |
| 39 | Answered. Anchors are written by `tools/split_anchor.py` in P step 4, after Split, as §7.3 step 4 says ("write anchors where missing"); they are bank problems because `check.py` requires an anchor to be one, and they carry no weight (they are not in `items.csv`). Each now ends with `ans.state`. Their reasons are the reasons of the step they copy, on the same input values. |
| 40 | Fixed: every trace ends with `ans.state`; `tools/build.py` refuses a trace that does not. |
| 41 | Fixed: `unit.compare` reasons ask for the relation; `square_side` counts the sides before choosing the operation. |
| 42 | Fixed: keeping or replacing the best so far is a decision (`cmp.decide_take`/`cmp.decide_keep`). |
