# Tool review 2: grade4-tools (rank stage)

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** 9cc64ff8 (on main at 201c1cda): `tools/rank.py`, `tools/translate.py` (record), `pipeline.json` (certify's and rank's inputs), `proofs/rank/copy.md`, `procedure/owners.json`
**Governing:** decision 2026-11-30 "Grade 4's rank stage states proof families' least in proofs/rank, never stamps a refused family, and certify declares the tools it runs"; note 78 rule 4; note 93 R2; CLAUDE.md rule 12
**Verdict:** pass

## Review 1 F1: resolved

All five families now state the least copy ranking 1/2, and
`proofs/rank/copy.md` proves it.

**The argument.** The copied digit d is in W, so the proof only has to
show a second value of W in each of four kinds of copy step. I checked
each case:
- **Brought down.** If every written digit were d, the ones column would
  write 0 or 2d (or 2d − 10), and none of those is d, since d is not 0.
- **Lent.** The lent-from digit t is shown, and t ≠ d.
- **Carry.** If the column's written digit equals d, its digits sum to
  10 + d. But at most three digits of at most d ≤ 2 sum to at most 6.
- **Rounding.** 0 is shown by the zero-out. When d = 0, a nonzero digit
  of a positive number is shown.

**My searches.** I looked for a copy step with |W| = 1 using
`rank.least_at` (R_T for copy is 0 to 9):
- add_multi: every pair from 770 numbers (all repdigits and all numbers
  with digits 0 to 2, up to six places), 592,900 instances. The least is
  0.5.
- sub_multi: the same 770 numbers, 409,411 instances. The least is 0.5.
- dec_closest: 100,000 draws from its generator. The least is 0.5.
- estimate_total and closest_left: 20,000 draws each. The least is 0.5.

**The replays.** `rank.by_proof` replays 405 to 6,435 instances per
family, including review 1's two counterexamples as witnesses. It reports
no failures, and every family attains 1/2.

## Review 1 F2: resolved

A refused family is now written with its failures and without the stamp,
and `translate.record` refuses a rank file that carries failures. I reran
review 1's probe, with STATED forced to 0.9 for one family and
`PIPELINE_INPUTS_DIGEST` set. Both runs refuse, and the file has no
`inputs_digest`, so no rerun keeps it.

## Also checked

- **Certify's inputs.** The six tool files certify now declares are the
  import closure of `certify.py`: catalog, chart, prove, teacher and
  translate, plus certify itself. Rank adds `rank.py` and
  `proofs/rank/*.md`.
- **The owner entry.** grade4/rank is listed under grade4-tools in
  owners.json.
- **verify.py** reports 0 errors.
