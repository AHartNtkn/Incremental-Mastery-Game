# Theory review 7 of note 103: why a theory note takes so many rounds (round 4, reader B)

**Verdict: fail (E1; E2 minor).** Round 4 answers reviews 5 and 6. A1 is
now not separated, A0 stands by A6, and the deciding rate s is
commissioned as measurement M15. That conclusion follows. But M15's row
"A0 is decided if the 95% upper bound on s falls below 0.02" does not.

- **Reviewer:** thread "Review note 103 round 1 (reviewer B)", one of the
  two independent readers of round 4 (decision 2026-11-30 "Two independent
  reviewers read each review round of a theory note (note 96, note 92
  C2)"). The procedure followed is that decision, decision 2026-11-30
  "Reviews run until clean (note 92 C1, status quo kept)" and decision
  2026-11-26 "Review findings are measured defects" (W1).
- **Read:** reviews 5 (reader A, round 3) and 6 (mine, round 3), as the
  brief asks.
- **Not read:** the other reader's round 4 review. It was not on main when
  I took this number.
- **Reviewed:** [note 103](../../theory/103-rounds-per-note-resolution.md)
  at `6757ae5d`, with `92-measurements/n103-two-kind.py` at that commit,
  and the note 92 row C10 and theory index row that round 4 changes.
- **Declared question:** do the note's claims follow from measurement M13
  and the I3 model?
- **Method:**
  - I read the round 4 diff against round 3 (`f16c11b6`) in full.
  - I reran `n103-two-kind.py`. Every cell of both tables reproduces,
    including the new c*-by-s block.
  - I wrote
    [`103-rounds-per-note-review-7-check.py`](103-rounds-per-note-review-7-check.py)
    (run from the repo root). It evaluates c* at every t_p for s at 0,
    0.01 and 0.019, with §1's other rates held. It also prints the Poisson
    bound that sizes M15.

## Checked (holds)

- **Reviews 5 and 6 are answered.**
  - H1 and D1: s's interval and the bootstrap intervals are stated, A1 is
    "not separated", and A0 stands by A6's no-decision row (§3, §4 R1).
  - H2 and D3: "a few weeks" is gone, and §2 states 0.95 and 1.4 plainly.
    The one-class rates are described as having a side fix that makes no
    defect.
  - D2: the bound's A0 wins are no longer limited to t_p 30.
- **The A6 conclusion.** Over the record's s interval, c* takes values
  both inside and outside M3's 1 to 42 t_r, in both directions. So A0
  standing is the no-decision row, and measuring s from the record (A2:
  a rate of this project's own process, not an ask) is the right route.
  The index row and note 92's C10 row say the same.
- **M15's A1 row.** A1 must win at every t_p in 3 to 30 and every c in
  1 to 42. c* is least at t_p 30, so the binding case is t_p 30 against
  42 t_r. The s-table's crossing of 42 lies between s = 0.03 (36 in the
  pooled (4, 1) cell) and 0.05. So a lower bound above 0.035 is about
  right. About 600 side fixes at s near 0.05 is also about right: 30
  expected events, with the lower bound near 21 of 600.
- **M15's sample size at s = 0.** With 0 defects in 150 side fixes, the
  one-sided 95% upper bound is 3.0/150 = 0.020 (check).

## Findings on the question

**E1. M15's A0 row does not follow. With s below 0.02, A1 still has the
higher I1 over much of the domain. Even at s = 0, A0 does not win at
t_p 3 or 10 for most of M3's range of c (§3, M15: "A0 is decided if the
95% upper bound on s falls below 0.02").**
- *How c* moves with t_p.* c* = (P₁(t_p + T₀) − P₀(t_p + T₁)) / (P₀ − P₁),
  which is K − t_p. So c* at t_p 3 is c* at t_p 30 plus 27, and at t_p 10
  it is plus 20.
- *Which cut each decision needs.* For A0 to be decided, A0 must win at
  every t_p and every c in M3's 1 to 42. That needs c* below 1 at
  t_p 3, which means c* below −26 at t_p 30. §3's s-table shows only
  t_p 30, and its cut "near s = 0.02 to 0.035" is where c* crosses 42 at
  t_p 30. That is the cut A1 needs, not the one A0 needs.
- *What the check finds (§1's other rates held; cells are D₀, N₀ = (2, 1),
  (4, 1), (2, 3), each at t_p 3 / 10 / 30).*

  | s | pooled | notes 98+101 |
  |---|---|---|
  | 0 | 19/12/−8, 24/17/−3, 27/20/0 | 18/11/−9, 7/0/−20, 13/6/−14 |
  | 0.019 | 47/40/20, 27/20/0, 61/54/34 | 121/114/94, 51/44/24, 70/63/43 |

  - At s = 0.019, which passes M15's "below 0.02", c* reaches 121 t_r
    at t_p 3 and 94 at t_p 30. In those cells, A1 wins for every c in
    M3's range.
  - At s = 0, c* at t_p 3 is 7 to 27 t_r, so A1 wins whenever c is below
    that. No value of s ≥ 0 puts c* below 1 at t_p 3 in any cell.
- *So.* Over the note's domain (t_p 3 to 30 from M2's range, c 1 to 42
  from M3), the A0-decided row is unreachable by measuring s alone. The
  comparison also turns on t_p and c, and the record gives each of them
  only as a range. M15 as specified can confirm A1 or leave the
  no-decision. It cannot decide A0.
- *What would fix it.* Either:
  - drop the A0 row, leaving A0 standing by A6 until s's lower bound
    passes the A1 cut; or
  - state the A0 cut over the whole domain, which needs t_p or c narrowed
    by measurement (M2's t_p, or M3's c) as well as s.

**E2 (minor).**
- The status line lists the applied reviews as 1 to 5. Round 4 also
  applies review 6 (its commit subject, and D1 to D3 in the text).
- In "(The one-class bound's low c* comes from its s = 0 … so it is the
  s = 0 case above, not a separate one. There A0 wins at every t_p for c
  in M3's range)", the last sentence reads as "for every c in M3's
  range". At the bound, c* at t_p 3 is 28 to 38 t_r (§3's first table).
  So below that, A1 wins. D2 said A0 can win at every t_p once c is above
  those values.

## Handed on

None.
