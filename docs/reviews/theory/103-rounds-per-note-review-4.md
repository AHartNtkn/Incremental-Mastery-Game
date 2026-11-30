# Theory review 4 of note 103: why a theory note takes so many review rounds (round 2, reader A)

**Verdict: fail (G1; G2 and G3 are minor).** Round 2 answers round 1's
findings: the identity is gone, children are split by the class of the
item fixed, R3 is replaced by a measurement (M14), and A1 is compared on
I1's rate. Every number of the new table reproduces. But I1 as note 92
§2.1 defines it counts the later time an accepted defect costs (I4), and
§3 evaluates it with that cost at zero. A1 accepts more defects on the
question than A0 in every row. At note 98's rates and t_p = 30 t_r, A0
has the higher I1 once an accepted defect costs more than 0.55 to 10.6
t_r. M3's measured redo times exceed that. So "A1's I1 is at least A0's
at every point" does not follow, and neither does the A4 second exit, on
the domain the note itself sets.

- **Reviewer:** thread "Review note 103 round 1 (reviewer A)", one of the
  two independent readers of round 2 (decision 2026-11-30 "Two independent
  reviewers read each review round of a theory note"). The procedure
  followed is that decision, with decision 2026-11-30 "Reviews run until
  clean", decision 2026-11-26 "Review findings are measured defects"
  (workflow-correction.md W1) and decision 2026-11-26 "A review answers
  its declared question".
- **Read:** round 1's reviews 1 (reader B) and 2 (mine), as the brief
  asks.
- **Not read:** review 3, the other reader's round 2 review. It was on
  main when I took this number, so I have seen only its file name.
- **Reviewed:** [note 103](../../theory/103-rounds-per-note-resolution.md)
  at `67a86571`, with `92-measurements/n103-two-kind.py` (new), and the
  note 92 row C10 and theory index row that the commit changes. Also
  note 92 §2.1 (I1), §2.2 (theory t_r), §4.2 (M3 and the t_p range), and
  `m1.py`'s M3 output at `67a86571`.
- **Method:** I read the round 2 diff against `836610dd` in full. I reran
  `n103-two-kind.py`. I checked §1's new rates against my round 1 script
  and reader B's check. Then I wrote
  [`103-rounds-per-note-review-4-check.py`](103-rounds-per-note-review-4-check.py)
  (run from the repo root). It re-evaluates §3's table with I1's
  later-cost term, reruns it at §1's stated rates, and prints the
  dispersion of children per round.

## Question

Do the note's claims follow from measurement M13 and the I3 model? That
covers the branching account against notes 98 and 101's review histories,
the model table, and whether option A1 is at least as good as A0 on I1.

## Verdict

Not accepted: G1 is on the question.

## Checked (holds)

- **Round 1's findings are answered.**
  - Reviews 1 B1 and 2 F1: the identity is now stated as an identity
    (§2) and no longer used as support.
  - Reviews 1 B2 and 2 F2: §1 now splits children by the class of the
    item fixed.
  - Review 2 F3: R3 no longer claims dominance. It is now the
    measurement M14.
  - Review 1 B3: A1 is compared on I1's rate, not on rounds alone.
  - Reviews 1 B4 and 2 F4: λ is reconciled with m13.py's 0.70, and §2 no
    longer uses X₀ in two senses.
- **§1's new rates reproduce.**
  - Defects per defect fixed: 0.53 pooled and 0.78 on 98 and 101 (my
    round 1 script, part 2). Note 98's defect-only rounds give 7 of 8.
  - Side or citation per defect fixed: 0.42 and 0.64.
  - Per side or citation item fixed: defects 0.03 (98 and 101), 0.05
    (pooled split) and 1/11 = 0.09 (pooled one-class rounds, review 1).
    Side or citation: 0.16 to 6/11 = 0.55.
  - 0.53 + 0.42 = 0.95 and 0.78 + 0.64 = 1.42.
- **The table reproduces.** `n103-two-kind.py` prints every cell:
  rounds, P correct, and I1 at t_p = 3, 10 and 30.
- **"14 to 21 rounds at note 98's rates and 5 to 6 at the pooled rates."**
  14.4 to 20.6, and 5.0 to 6.4.
- **The t_p range.** 3, 10 and 30 t_r is M2's range as note 92 §4.2 and
  note 96 §2 use it.
- **At the rates §1 states, the c = 0 comparison still favours A1.** The
  model's pooled row uses a = 0.5 and b = 0.21 (G2). At §1's own 0.53,
  0.42, 0.05 and 0.22, A1 is ahead at every t_p in range, and A0 overtakes
  only above t_p = 129 to 477 t_r (check, part 2).
- **M14's power figure.** 48 against 24 children, conditional on the
  total of 72 and tested at α = 0.05, gives power about 0.8. The counts
  per round are overdispersed in note 98 (variance over mean 1.74) and
  underdispersed in note 101 (0.64) (check, part 3). So the Poisson
  figure is neither clearly optimistic nor pessimistic, and the rule does
  not rest on it.

## Findings on the question

**G1. §3 evaluates I1 without its later-cost term. With M3's measured
cost, A0 beats A1 at note 98's rates at t_p = 30, so A1 is not separated
on the note's own domain (§3, "A1's I1 is at least A0's at every
point").**
- *What I1 counts.* Note 92 §2.1 defines I1: "An artefact accepted with a
  defect counts zero, and the time later spent finding and redoing it,
  and the work built on it, counts as time spent". So an accepted defect
  adds a cost c (I4) to the denominator: I1 = P / (t_p + T + (1 − P)·c).
  `n103-two-kind.py` computes P / (t_p + T), which is c = 0.
- *Why it matters here.* In every row A1 has the lower P (0.846 against
  0.868, down to 0.755 against 0.907). A positive c lowers A1's I1 more
  than A0's. Note 92 §4.2 could leave c out for C1 because "adding that
  cost only lowers the capped options further", which strengthened its
  conclusion. Here, leaving c out favours the option the note decides
  for.
- *Where it flips (check, part 1).* A0's I1 exceeds A1's for c above:
  - note 98's rates, D₀ 4, N₀ 1: 0.55 t_r at t_p 30 (this is the row the
    note calls a tie), 20.6 at t_p 10, 27.6 at t_p 3;
  - note 98's rates, D₀ 2, N₀ 1: 5.6 t_r at t_p 30;
  - note 98's rates, D₀ 2, N₀ 3: 10.6 t_r at t_p 30;
  - the pooled rows: 72 t_r or more.
- *What M3 measures.* `m1.py`'s M3 lists the theory defects found after a
  pass. Each was redone in 0.1 to 0.7 h, with 2 to 5 commits built on it
  meanwhile. Note 92 §2.2 gives a theory review round as 1 to 7 minutes.
  So one accepted defect cost at least about 1 t_r to redo, before the
  time to find it or the work built on it. That is above the 0.55 t_r cut
  of the D₀ 4 row, and likely above the 5.6 cut too.
- *So.* At note 98's rates and t_p = 30 t_r, A0 has the higher I1 with
  c in M3's range. A1 against A0 is not separated over the domain §3
  sets (both rate sets, t_p = 3 to 30 t_r), and the A4 second exit is not
  earned as stated.
- *What would settle it.* Either evaluate I1 with c from M3 and show
  where A1 wins, or show that note 98's rates are outside the operating
  point that A4 must cover. If neither separates, the decision is the A6
  no-decision row, or an ask.

## Handed on

- **G2 (minor, citation).** The model's pooled rates are not the ones §1
  states, and the note does not source them.
  - `n103-two-kind.py` uses a = 0.5, b = 0.21, c = 0.09 and e = 0.55.
    These are review 1's split: one-class rounds for side parents, and
    the remainder shared out for defect parents.
  - §1 says a defect fixed makes a side or citation finding with
    probability "0.42 pooled", not 0.21.
  - At §1's rates the c = 0 comparison is unchanged ("Checked"), but a
    reader cannot get from §1's numbers to the table's.
- **G3 (minor, side).** §2 says each defect fix "makes on average more
  than one new finding of some class (0.95 pooled, 1.4 on notes 98 and
  101)". 0.95 is less than one. Under the note's own R1, the remedy is
  trimming it to "about one".
