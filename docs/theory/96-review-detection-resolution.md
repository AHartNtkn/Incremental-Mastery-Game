# 96. What gets reviewed, and by how many reviewers (note 92 C2)

**Status:** research (Claude, 2026-11-30). A4 on measurement M9. Sampled review (C2's options 2 and 3) is separated against: full review stays. On how many independent reviewers read each round, theory notes are separated toward two, under M9's independence assumption; content is not separated. Governs: CLAUDE.md rule 3; the review procedure (`pipeline.py review`); docs/workflow-correction.md W8.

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
| Detection d of a full review | theory 0.26 [0.10, 0.48], content 0.40 [0.12, 0.74] (exact 95%), from findings that meet the independence assumption (prior exposure left out); with all findings, theory 0.42 [0.25, 0.61], content 0.50 [0.21, 0.79] | M9: `python3 docs/theory/92-measurements/m9.py` at dd592143 |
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

**Reviewers per round.** `python3
docs/theory/92-measurements/c2-parallel.py <d>…` computes I1 for r = 1
to 4 in the I3 model with E[D₀] = 4.5/d. The rates, ×10⁻⁴ per t_r:

| d | t_p | r = 1 | r = 2 | r = 3 | r = 4 |
|---|---|---|---|---|---|
| 0.26 | 3 | 3 | 15 | 12 | 6 |
| 0.26 | 30 | 2 | 11 | 10 | 5 |
| 0.40 | 3 | 36 | 56 | 31 | 12 |
| 0.48 | 3 | 77 | 85 | 40 | 14 |
| 0.48 | 30 | 35 | 58 | 35 | 14 |
| 0.50 | 3 | 90 | 92 | — | — |
| 0.52 | 3 | 104 | 99 | — | — |
| 0.54 | 3 | 119 | 106 | 46 | 16 |
| 0.60 | 3 | 168 | 125 | 50 | 16 |
| 0.60 | 30 | 71 | 84 | 43 | 16 |

- r = 3 and r = 4 are never best in this range.
- r = 2 beats r = 1 for every t_p when d is at most about 0.50. At t_p =
  3 the cut is about 0.51, and it rises with t_p.
- At d = 0.10 every option gives I1 ≈ 0: E[D₀] = 45, and nothing passes
  correct. That is a tie at the bottom of the interval (A4's first exit
  there), not a ranking.
- **Theory:** d's interval [0.10, 0.48] lies below the cut. So r = 2 is
  at least as good as r = 1 throughout, and strictly better wherever I1
  is not zero. That is separated.
- **Content:** d's interval [0.12, 0.74] straddles the cut. That is not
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
recording its own. The round passes only if both report nothing.
Content reviews keep one reviewer until content's d is narrowed. A
second M9 on content, from blind checks of content windows, would
decide it.

## 5. Residual

- d rests on 40 windows and on independence. Heterogeneous catchability
  makes the real gain of a second reviewer smaller than the model's.
- R2 is graded on its own record: rerunning `m9.py` on rounds read by
  two reviewers measures the union's detection directly. R2 is
  reopened if the union's d falls below what r = 2 needs to beat r = 1
  at the measured single-reviewer d.
