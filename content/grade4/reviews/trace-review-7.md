# Trace review 7 (P step 2)

Independent reviewer, 2026-11-25, reading the bank after the rework for
[review 6](trace-review-6.md). Findings as reported; dispositions follow.

## Findings: does not pass, narrowly

Step grain is consistent, every answer checked is right, and 11 of review
6's 13 dispositions hold as written (M-3 not carried to every family; L-1
left the level count unused).

### Severe

- **S-1.** `order_whole` (MCAS-2026-29) chooses between its two traced
  methods with no decision step (§7.16 rule 1, §7.15 item 13, LOG 50).

### Medium

- **M-1.** LOG 52's rule for a whole less several known parts is not
  applied to `frac_from_whole` (MCAS-2025-3b, NYSTP-2026-2).

### Low

- **L-1.** Inputs that license a result are left off: the level count in
  `scale_read`; the numerators in `frac.via_numerators`; the other rows'
  zeros in "every digit in the ones is 0".
- **L-2.** The one-half feature omits the case where exactly one fraction
  is one half.
- **L-3.** `sum_times`: multiplying each first is neither traced nor
  refused (judgment).
- **L-4.** Four `test.*` keys compare a found relation with the one asked
  (judgment).
- **L-5.** Doubling reuses one chart row (judgment).

## Dispositions

The rules adopted are LOG items 54–55.

| # | Disposition |
|---|---|
| S-1 | Fixed. `ord.meth_line_up`, `ord.meth_insert` (LOG 54). |
| M-1 | Fixed (LOG 54). |
| L-1 | Fixed (LOG 55). |
| L-2 | Fixed (LOG 55). |
| L-3 | Fixed: both methods traced with a decision (LOG 54). |
| L-4 | Kept, with reason (LOG 55). |
| L-5 | Kept, with reason (LOG 55). |
