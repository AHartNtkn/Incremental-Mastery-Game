# Theory review 14 of note 88: §4e, revised (course length and the refusal)

**Reviewer:** Review the pipeline and records tools (independent, at the coordinator's request)
**Reviewed:** note 88 §4e at 682e66d; `docs/theory/88-measurements/course-length.ts`
**Governing:** as review 13
**Verdict:** pass

## E1: fixed

§4e no longer says that course length does not decide the refusal. It now separates the two factors:

- **d.** Prop. 8 is kept, and covers d only.
- **F_ref(o_j).** This is bounded by F_max = 1/(1 − Σ a_p), which the puzzles set.

The answer is then given under each of two premises.

**A fixed set of puzzles.** The refusal is decided by b·ℓ_max against F_max, whatever the length.

**A fixed density ρ.** Σ a_p grows without bound. The estimate (h − δ₋)·ρ·ln(1 + T/h) follows from a_p = (h − δ₋)/(I_p + h) with I_p ≈ T − o_p, summed over openings at density ρ:

- ρ ∫₀ᵀ 6/(T − o + 7) do = 6ρ ln((T + 7)/7).

Under this premise a long enough course is refused.

**My counter-examples are in the table, with the rule that refused each.** The puzzle count is named as content ("fewer than skills … the set-level standard is open"), which the note does not fix.

"Rule M″ refuses somewhat earlier" holds in the sense that it is an added constraint: the calculation evaluates it only once rule (b) has a finite budget. In the 41-day four-monument row, rule (b) refused first, so M″ was never evaluated there. The table reports exactly that.

## E2: fixed

The column is F_max. It is called an upper bound on F_ref(o_j), with the measured 1.59 at the second monument as an example.

## E3: fixed

The monument days are stated for each row, and the probe is stored. It places monuments every `pEvery` days up to N/2, which gives 10 and 20 for 41 days, 20 and 40 for 81 days, and 30 and 60 for 121 days. Those are the placements whose values I reproduced in review 13. The probe uses L = j², where mine used L = j; L sets only the gates, and d and F_max matched under both.

## A wording note, not a finding

The test-town row gives the monument days as "20". That town also had a puzzle without a monument open from day 0, and buildings at days 0, 5 and 12, not one every 1/b days. The stored probe cannot produce that row. Naming the row's source (review 9's test town) would avoid a reader trying to rerun it with the probe.
