# 96. What gets reviewed, and by how many reviewers (note 92 C2)

> **Superseded** by [decisions.md, "2026-11-30. Theory holds mathematics; workflow rules live in docs/workflow.md"](../decisions.md#2026-11-30-theory-holds-mathematics-workflow-rules-live-in-docsworkflowmd) (2026-11-30). The text below no longer applies; follow the pointer.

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
- **Reviewers per round.** r independent reviewers read each round, each
  without seeing the others' findings, for r = 1 (status quo), 2, 3, 4.
  The round fails if any reviewer reports a finding, and review continues
  until a round is clean (C1).

## 2. Inputs (A2)

| Input | Value | Source |
|---|---|---|
| Objective | I1: correct accepted work per unit of agent time; an accepted defect counts zero | note 92 §2.1 |
| Model | I3, with r independent reviewers each detecting with d and reporting λ non-defects | note 92 §2.3 |
| Detection d of a full review | theory, pooled over M7 and M7b (52 windows), without prior exposure: other-window matches left out 0.321 [0.199, 0.463] (R1, the next full review, and R*, any later review, alike); counted 0.345 [0.222, 0.486] (R1) and 0.368 [0.244, 0.507] (R*). With all findings 0.403 to 0.456, intervals from 0.281 to 0.581. Content (M7 only, without prior exposure): 0.40 [0.12, 0.74] | M9: `python3 docs/theory/92-measurements/m9.py --sets m7,m7b` at 44af5fd5 |
| λ, ι, t_f, d·E[D₀] | 0.5, 0.55, 0.3 t_r, 4.5 | note 92 §4.2 |
| t_p | 3, 10, 30 t_r | note 92 §4.2 (M2's range) |

## 3. Derivation (A4)

**Sampling is separated against.** An artefact left out of review keeps
its D₀ defects. With E[D₀] = 4.5/d at least 9 at the measured d, it is
correct with probability about e^{−9}, so it contributes nearly nothing
to I1. Its production time t_p is still spent. A reviewed artefact does
better at every measured point: P correct is 0.01 to 0.2 under r = 1,
and higher under r = 2. So review of every artefact stays, which is the
status quo of C2. A mechanical check that decides a kind removes that
kind from D₀ (C3, note 94 §2). It does not replace the review of what
remains.

**Which d.** The findings marked prior exposure were made after the
checker had read later text, so they depend on the record by
construction. The rows without them are the ones that meet
capture–recapture's independence assumption, so the decision uses them.
Across those rows, theory's d lies in [0.199, 0.507]: 0.321 with the
matches the record puts in another window left out, and 0.345 (R1) to
0.368 (R*) with them counted. Leaving those matches out can only lower d
(review 1, F2), so the counted R* row bounds it from above. The
all-findings rows reach 0.581, and they are reported, not used.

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
  about 0.51 at t_p = 3 and higher at larger t_p; at R*'s top, 0.507 and t_p = 3, the two tie within noise (review 2), an end-point tie, not a crossing. So the status quo is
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

## 4. Rule (review 4 passed; decision 2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92 C2)", adopted by Anthony)

**R1.** Every artefact that is reviewed today stays reviewed in full.
No sampling.

**R2.** Each round of review of a theory note is read by two
independent reviewer threads. Neither sees the other's findings before
recording its own. The round passes only if both report nothing. Two
reviewers rather than three: r = 1 is separated against, and r = 2 is
the only option that beats r = 1 across the whole interval (at d = 0.48,
t_p = 3, r = 3 scores 40 against r = 1's 77). The comparison of r = 2
with r = 3 is not determined, and by A6 an undetermined comparison keeps
the option already in force, here the one that beats the status quo
everywhere. M10 reopens it.

**R3 (measurement M10).** The paired reviews of R2 are themselves two
captures. Rerunning capture–recapture on them (`m9.py`'s method, the
two reviewers as R and C) measures theory's d on new rounds. If d
falls below about 0.22, the comparison of r = 2 against r = 3 is
reopened. If the paired reviews' d rises above the r = 1 / r = 2 cut,
R2 is reopened.

Content reviews keep one reviewer until content's d is narrowed, by the
same pairing on a sample of content rounds.

## 5. Residual

- d rests on 52 windows (40 of M7, 12 of M7b) and on independence. Heterogeneous catchability
  makes the real gain of a second reviewer smaller than the model's.
- R2 is graded on its own record: rerunning `m9.py` on rounds read by
  two reviewers measures the union's detection directly. R2 is
  reopened if the union's d falls below what r = 2 needs to beat r = 1
  at the measured single-reviewer d.
