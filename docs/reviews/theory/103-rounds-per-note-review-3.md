# Theory review 3 of note 103: why a theory note takes so many rounds (round 2, reader B)

**Verdict: fail (C1; C2 minor).** Round 2 answers every finding of reviews 1
and 2:
- it drops the identity;
- it attributes children by the class of the item fixed;
- it drops the claim that A1 is better on both terms, and decides R1 and
  R2 on I1's rate;
- it moves the defect-fix question to a prospective measurement (M14).

Its decision on A1 holds. But §3's table and §2's model figures are run
at child rates that are not the ones §1 states as measured. The note
then reads conclusions off those figures that §1's rates do not give.

- **Reviewer:** thread "Review note 103 round 1 (reviewer B)", one of the
  two independent readers of round 2 (decision 2026-11-30 "Two independent
  reviewers read each review round of a theory note (note 96, note 92
  C2)"). The procedure followed is that decision, decision 2026-11-30
  "Reviews run until clean (note 92 C1, status quo kept)" and decision
  2026-11-26 "Review findings are measured defects" (W1).
- **Read:** reviews 1 (mine) and 2 (reader A, round 1), as the brief asks.
- **Not read:** the other reader's review of round 2. It was not on main
  when I took this number.
- **Reviewed:** [note 103](../../theory/103-rounds-per-note-resolution.md)
  at `67a86571`, with `92-measurements/n103-two-kind.py`, `m13.py`,
  `m13-computed.csv`, note 92 §§2.1, 2.3 and 4.2 (I1, I3, M3), note 92's
  row C10 and the theory index row.
- **Declared question:** do the note's claims follow from measurement M13
  and the I3 model?
- **Method:**
  - I checked round 2 against each finding of reviews 1 and 2.
  - I reran `n103-two-kind.py`.
  - I wrote
    [`103-rounds-per-note-review-3-check.py`](103-rounds-per-note-review-3-check.py)
    (run from the repo root). It reruns §3's comparison at §3's rates and
    at §1's. It adds an accepted defect's later cost, and counts defects
    per failed round from `m13-computed.csv`.

## Checked (holds)

- **Round 1's findings are answered.**
  - B1/F1: the X₀/(1 − g) match is withdrawn as an identity (§2).
  - B2/F2: children are now attributed by the class of the item fixed
    (§1).
  - B3: the claim of being better on both terms is withdrawn, and R1–R2
    are decided on I1's rate (§3).
  - F3: R3 is no longer a rule that fixes defects "minimally". It is now
    measurement M14, and A1 leaves defect fixes unchanged.
  - B4/F4: X₀ no longer appears, and λ is reconciled with `m13.py`'s 0.70
    (§1).
- **§1's rates.** The 0.53/0.42 pooled and 0.78/0.64 on notes 98 and 101
  are review 2's least-squares split. The 7 of 8 is note 98's defect-only
  rounds (review 1). The 0.03 to 0.09 and 0.16 to 0.55 for side fixes
  span review 2's split and review 1's rough one. 0.95 = 0.53 + 0.42, and
  1.42 = 0.78 + 0.64.
- **`n103-two-kind.py` reproduces §3's table** cell for cell, including
  the tie (91 → 91) at note 98's rates, D₀ 4, t_p 30. t_p = 3, 10 and 30 t_r
  is M2's range, as in note 92 §4.2 and note 96.
- **A1's decision.** At §1's own rates, A1's I1 is above A0's at every
  point (check, part 1). It stays at or above (one tie, 101 → 101 on notes
  98 and 101 at D₀ 4, t_p 30) when an accepted defect's later
  cost of up to 64 t_r is added. That is M3's 5.3 hours at the ~5-minute
  cycle M13 measures. So R1 and R2 follow, and the A4 second exit holds
  for them.
- **The index row and note 92's C10 row** match the note.

## Findings on the question

**C1. §2's model figures and §3's table use child rates other than the
ones §1 states as measured, and the note reads conclusions off them that
§1's rates do not give (§2, §3).**
- *Which rates.* `n103-two-kind.py` runs, per item fixed (a, b for a
  defect fixed; c, e for a side item):
  - "pooled": (0.5, 0.21, 0.09, 0.55);
  - "note 98": (0.875, 1.0, 0, 0.5).

  Those are review 1's rough split, which was built only to show a
  direction (review 1, B3: "the split is rough"). §1 gives the measured
  rates as (0.53, 0.42, 0.03–0.05, 0.16–0.22), from review 2's
  least-squares split, which §1 takes for its own figures. The "note 98"
  row rests on 8 defect fixes and 8 side fixes in one-class rounds.
- *What changes at §1's rates.* The check, part 1, at §1's rates:
  - **Rounds (§2).** On notes 98 and 101 the model gives 7.8 to 11.3
    rounds, not "14 to 21 at note 98's rates". On the pooled rates it
    gives 4.5 to 6.0, not 5 to 6.
  - **A1's effect (§3).** A1 saves 0.5 to 1.3 rounds, not "1 to 3", and
    P correct falls by 0.004 to 0.023, not up to 0.15. "Its effect is
    modest" is truer than the table shows.
  - **The tie (§3).** The one tie, at note 98's rates, is an artefact of
    the "note 98" rates. Under them, A1 falls below A0 once an accepted
    defect costs 12 t_r or more later: 120 → 120, 90 → 88 and 121 → 120
    at t_p 30, and below A0 at every t_p at 64 t_r. M3 puts that cost at
    0.1 to 5.3 hours, about 1 to 64 t_r at M13's 5-minute cycle. So if
    those rates were the measured ones, A1's decision would depend on I4,
    which §3 leaves out without saying so. At §1's rates it does not
    depend on I4 (Checked).
- *Needed.* Run §2 and §3 at the rates §1 states. Or, if the two
  one-class-round rates are kept as a bound, say what they are and state
  I4's effect on them. Then restate "1 to 3 fewer rounds" and "14 to 21
  rounds" from the run.

**C2 (minor). M14's size assumes about 2 defect fixes a round, but the
long series fix about 1 (§3, M14).**
- In the series M14 would run on, distinct defects per failed round are
  0.94 for note 98 (16 over 17 rounds) and 1.20 for note 101 (12 over 10)
  (check, part 2).
- So 60 defect fixes per method take about 50 to 64 rounds each, not 30.
  That is about 100 to 130 rounds in all.
- The power figure (48 against 24 children, about 0.8) is right for 60
  fixes per method. Only the number of rounds needed to reach them is
  wrong.
- The rule R3 is unchanged by this. Its stopping point is "until M14
  separates them". But §3's "at little cost" and the planned duration
  should use the measured rate.

## Handed on

None.
