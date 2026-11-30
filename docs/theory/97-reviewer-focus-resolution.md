# 97. Whether paired reviewers should have different focus (note 92 C2, Anthony's question)

**Status:** research (Claude, 2026-11-30); A4 reached, not separated. The cuts are derived below. The unknowns are how this project's reviewers detect defects with and without a focus, which no outside researcher can supply, so it is an A2 exit: the paired reviews of M10 are run as a randomized comparison that measures them. No ask is sent. Pending review. Governs: the paired theory reviews of decision 2026-11-30 (note 96 R2); measurement M10.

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
as used by `pipeline.py review`), and measurement M10.

**Options.** The kinds of defect are M5's (`m5.py`). Theory's defects
fall in two groups of about equal weight:
- group A, what the note derives: derivation 86, count 11, unconstructed
  4 (101 of the 159 theory defects);
- group B, what the note rests on and says: unsourced 21, misread-rule
  15, false-text 12, two-versions 8, and 2 others (58).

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

## 4. Measurement M10, designed to decide this

The paired reviews of note 96 R3 are run as a randomized comparison:

- Each theory note entering review is assigned GG, GF or FF at random.
  For GF, the focus group alternates by round.
- Every finding is recorded by its reviewer and tagged with its M5
  kind. Findings stay separate until both reviewers have recorded.
- For each arm and each group, capture–recapture on the pair's findings
  estimates the union detection and its interval, as `m9.py` does. In
  GF and FF the two captures have different detection, and
  Lincoln–Petersen still applies.
- Reviewer minutes are recorded, so equal time can be checked.

**Application.** When the union detection's intervals separate:
- GF or FF is adopted for theory reviews if its union detection exceeds
  GG's at both ends.
- GG stands if the reverse holds, or if the intervals overlap. That is
  the A6 no-decision row.
- FF is adopted only if both groups clear the cut, so a single reader on
  a group never lowers that group's detection.

## 5. Residual

- The grouping into A and B is a choice. M10's per-kind records let a
  different grouping be evaluated afterwards.
- Defects outside M5's kinds have no group. In FF nobody focuses on
  them, which is one more reason GF is the myopia-safe form.
