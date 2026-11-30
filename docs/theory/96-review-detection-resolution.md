# 96. What gets reviewed, and by how many reviewers (note 92 C2)

**Status:** research (Claude, 2026-11-30). A4 on measurement M9. Sampled review (C2's options 2 and 3) is separated against: full review stays. On how many independent reviewers read each round, theory notes: one reviewer (the status quo) is separated against on the rows that meet M9's independence assumption; two against three is not separated, and two is proposed with the paired reviews measuring d (M10); content is not separated. Review 1 applied. Governs: CLAUDE.md rule 3; the review procedure (`pipeline.py review`); docs/workflow-correction.md W8.

2026-11-30. Claude's research. Procedure only. Decision C2 of
[note 92](92-coordination-research-program-resolution.md), reopened by
M9: full reviews detect far fewer defects than the d ≈ 0.9 that note 92
§4.2 assumed.

## 1. The decision (A1)

**What is decided.** What gets reviewed, and how many independent
reviewers read each round of a review.

**Lands in.** CLAUDE.md rule 3, the review procedure (`pipeline.py
review`, decision 2026-11-26 "A review answers its declared question"),
and `docs/workflow-correction.md` W8.

**Options.**
- **Sampling (note 92 C2).** Every artefact reviewed in full (status
  quo); a random sample reviewed; review only where a mechanical check
  cannot decide.
- **Which d.** The findings marked prior exposure were made after the
checker had read later text, so they depend on the record by
construction. The rows without them are the ones that meet
capture–recapture's independence assumption, so the decision uses them.
Across those rows, theory's d lies in [0.20, 0.50]: matches the record
puts in another window left out (0.32 to 0.35) or counted (0.35).
Leaving those matches out can only lower d (review 1, F2), so the
counted row bounds it from above. The all-findings rows reach 0.56 and
are reported, not used.

**Reviewers per round.** `python3
docs/theory/92-measurements/c2-parallel.py <d>…` computes I1 for r = 1
to 4 in the I3 model with E[D₀] = 4.5/d. The rates are ×10⁻⁴ per t_r;
the review 1 runs at d = 0.15 and 0.20 used the same function:

| d | t_p | r = 1 | r = 2 | r = 3 | r = 4 |
|---|---|---|---|---|---|
| 0.20 | 3 | 0 | 5 | 5 | 3 |
| 0.20 | 30 | 0 | 3 | 4 | 3 |
| 0.22 | 3 | 1 | 7 | 7 | 4 |
| 0.22 | 30 | 0 | 5 | 6 | 3 |
| 0.35 | 3 | 18 | 40 | 24 | 10 |
| 0.35 | 30 | 9 | 28 | 21 | 9 |
| 0.48 | 3 | 77 | 85 | 40 | 14 |
| 0.50 | 3 | 90 | 92 | — | — |
| 0.52 | 3 | 104 | 99 | — | — |
| 0.56 | 3 | 134 | 112 | 47 | 16 |
| 0.56 | 30 | 58 | 75 | 41 | 15 |

- **r = 1 against more reviewers.** On theory's interval [0.20, 0.50],
  r = 1 has a lower I1 than r = 2 at every t_p. The r = 1 / r = 2 cut is
  about 0.51 at t_p = 3 and higher at larger t_p. So the status quo is
  separated against on the rows that meet the assumption. Only the
  all-findings rows reach past the cut.
- **r = 2 against r = 3.** r = 3 beats r = 2 below about 0.22 at t_p = 3
  and below about 0.24 at t_p = 30 (review 1, F1). Above that, r = 2
  wins. That is not separated over [0.20, 0.50]. Where r = 3 wins, I1 is
  under 10⁻³ for every option, because almost nothing passes correct
  there.
- **Content:** d's interval [0.12, 0.74] straddles both cuts. Not
  separated.

**What it assumes.** Capture–recapture assumes the two captures are
independent, with equal catchability. If some defects are harder to
catch than others, the captures are positively dependent. Then the true
d is lower than measured, which moves theory further from the cut. But a
second reviewer would also tend to miss the same hard defects, so it
adds less than 1 − (1 − d)² suggests. M7 is the direct evidence that a
second independent reader adds detection: the blind checks found 24
defects that no review had found. The size of that gain under
dependence is the residual (§5).

## 4. Rule (proposed, pending review)

**R1.** Every artefact that is reviewed today stays reviewed in full.
No sampling.

**R2.** Each round of review of a theory note is read by two
independent reviewer threads. Neither sees the other's findings before
recording its own. The round passes only if both report nothing. Two
reviewers rather than three: r = 2 beats the status quo across the
interval, and r = 3 wins only at its bottom edge, where every option
scores near zero.

**R3 (measurement M10).** The paired reviews of R2 are themselves two
captures. Rerunning capture–recapture on them (`m9.py`'s method, the
two reviewers as R and C) measures theory's d on new rounds. If d
falls below about 0.22, the comparison of r = 2 against r = 3 is
reopened. If the paired reviews' d rises above the r = 1 / r = 2 cut,
R2 is reopened.

Content reviews keep one reviewer until content's d is narrowed, by the
same pairing on a sample of content rounds.

## 5. Residual

- d rests on 40 windows and on independence. Heterogeneous catchability
  makes the real gain of a second reviewer smaller than the model's.
- R2 is graded on its own record: rerunning `m9.py` on rounds read by
  two reviewers measures the union's detection directly. R2 is
  reopened if the union's d falls below what r = 2 needs to beat r = 1
  at the measured single-reviewer d.
