# 97. Whether paired reviewers should have different focus (note 92 C2, Anthony's question)

**Status:** research (Claude, 2026-11-30); A4 reached, not separated. The cuts are derived below. The unknowns are how this project's reviewers detect defects with and without a focus, which no outside researcher can supply, so it is an A2 exit, measured by M10′: a paired comparison, made after the fact, of fresh blind readers on the record's known defects. No ask is sent. Review 1 applied. Governs: the paired theory reviews of decision 2026-11-30 (note 96 R2); measurement M10′.

2026-11-30. Claude's research. Procedure only. From Anthony's question
of 2026-11-30 03:19 UTC: "I wonder if it would be be better to give
reviewers different priorities. Missing defects often stems from split
attention. Allowing reviewers to focus attention could help. Though its
important they don't become collectively myopic."

## 1. The decision (A1)

**What is decided.** What each of the two independent reviewers of a
theory review round attends to (decision 2026-11-30 "Two independent
reviewers read each review round of a theory note").

**Lands in.** The reviewer brief for theory reviews (brainstorm 08 §5,
as used by `pipeline.py review`), and measurement M10′.

**Options.** The kinds of defect are M5's (`m5.py`). Theory's defects
fall in two groups, 63% and 37%:
- group A, what the note derives: derivation 86, count 11, unconstructed
  4 (101 of the 160 theory defects);
- group B, what the note rests on and says: unsourced 21, misread-rule
  15, false-text 12, two-versions 8, and 3 others (59).

The options for the pair are:
- **GG (status quo).** Two generalists, each checking everything on the
  declared question.
- **GF.** A generalist and a focused reviewer. The focus is group A or
  group B, alternating from round to round, so neither group is left to
  the generalist alone for long.
- **FF.** Two focused reviewers, one on each group. Each group has one
  reader, as in perspective-based reading.

## 2. Inputs (A2)

| Input | Value | Source |
|---|---|---|
| Objective | I1 (note 92 §2.1). With review time fixed at two reviewers per round, I1 rises with the pair's union detection, so the comparison is of union detection | note 92 §2.1; note 96 §3 |
| A generalist's detection d | 0.35 [0.20, 0.51] per defect, theory | M9 (note 96 §2) |
| A focused reviewer's detection on its group, d_f, and off it, d_o | not measured | — |
| Dependence between two generalists' misses | not measured. M9's independence assumption is the reason d is an upper bound | M9 (note 96 §3, "What it assumes") |

## 3. Derivation (A4)

The independence model is the one M9 and note 96 use. Per defect, a
pair's union detection is one minus the product of the two reviewers'
miss probabilities.

- **GG:** 1 − (1 − d)². At d = 0.35 this is 0.58.
- **FF:** on each group, 1 − (1 − d_f)(1 − d_o). FF beats GG on a group
  exactly when (1 − d_f)(1 − d_o) < (1 − d)², which is 0.42 at d = 0.35.
  For example, with d_o = 0 it needs d_f > 0.58. With d_o = 0.2 it needs
  d_f > 0.47. This is the myopia Anthony names: each group has a single
  reader, so a focused reviewer who ignores the other group must be very
  much better on its own.
- **GF:** the generalist covers every group. GF beats GG exactly when
  s·d_f + (1 − s)·d_o > d, where s is the share of defects in the
  focus. In words, the focused reviewer must find more defects in total
  than a generalist does. Split attention is the hypothesis that it
  will. No group is ever left without a full reader, so GF cannot be
  collectively myopic in the sense of a kind nobody checks.
- **Dependence.** If two generalists tend to miss the same defects, GG's
  real union detection is below 0.58. A focused reviewer reads
  differently and plausibly misses different defects, which helps GF and
  FF. This is unmeasured and pulls in the direction of focus.

**The literature.** Perspective-based and checklist-based reading in
software inspection compare these options for human inspectors. The
results are mixed across studies and replications, so they fix no d_f or
d_o for this project's reviewers. They give no parameter to enter here.

**Verdict.** Not separated. The comparison turns on d_f and d_o, and on
the dependence between reviewers. These are properties of how this
project's reviewers read, so no outside researcher can supply them, and
an ask may not take up experiments (decision "Research asks are about
procedure only"). This is an A2 exit, settled by measuring.

## 4. Measurement M10′: a paired, retrospective comparison on known defects

Review 1 showed that randomizing live pairs over the arms cannot decide
this. Each arm's capture–recapture uses the arm's own two reviewers. Two
generalists who share blind spots then overstate their own union, which
biases the comparison against focus. And at a large focus effect, about
600 rounds per arm would be needed, against 79 theory review rounds so
far. So M10′ measures on defects already known, with every arm reading
the same text. That removes both problems.

- **The known defects.** For each theory review round on the record,
  take the revision the review read, and every defect known to be in it:
  those the record's reviews found (M1) and those M7 and M7b's blind
  checks found. This is set K.
- **The readers.** Each sampled revision is read blind by three fresh
  threads: two generalists G1 and G2, and one focused reader F, whose
  focus is group A or B, alternating by revision. None has seen the
  record, M7's checks or the others' findings. Each records its findings
  and minutes.
- **What is computed, per defect of K, directly and with no
  capture–recapture:**
  - each reader's detection, both overall and by group: d for G, and d_f
    and d_o for F;
  - the observed union of G1 and G2 (GG) and of G1 and F (GF);
  - for FF, the union of F's on-focus detection on one group and another
    focused reader's off-focus detection there. This is computed only if
    the GF arm shows d_f above FF's cut, since FF can only win then.
- **The comparison is paired by defect:** GF's union against GG's on the
  same defects, by McNemar's test on the discordant defects. The two
  generalists' shared misses are observed directly, so their dependence
  is measured, not assumed.
- **A fixed end point.** All theory review rounds on the record are used
  once. Their count is fixed now. The test runs once, at the end, at
  α = 0.05. GF is adopted if its union is higher and the test rejects.
  Otherwise GG stands, which is the A6 no-decision row. There are no
  repeated looks.
- **Its size.** The record has 79 theory review rounds, with about 5.7
  known defects each (M1: 160 defects over 79 rounds), so K is roughly
  450 defects, more with M7's. In a paired design, the power depends on
  how often the two unions disagree on a defect. That rate is what M10′
  measures, so the power is reported with the result, not assumed. If a
  real effect of the size review 1 simulated (0.636 against 0.578) is
  not separable at this K, the result lands in the no-decision row, and
  GG stands.

**Its bias.** K holds only defects someone found, so they are easier to
catch than the defects nobody found, and every arm's detection is higher
on K than in live review. The bias is the same for every arm, because all
arms read the same revisions and are scored on the same K, so the
comparison stays fair. The absolute levels are not used.

The live paired reviews of note 96 R2 run as GG until M10′ decides.
Their own capture–recapture (note 96 R3) continues for d.

## 5. Residual

- The grouping into A and B is a choice. M10′'s per-kind records let a
  different grouping be evaluated afterwards.
- Defects outside M5's kinds have no group. In FF nobody focuses on
  them, which is one more reason GF is the myopia-safe form.
