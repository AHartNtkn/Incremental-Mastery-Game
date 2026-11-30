# 97. Whether paired reviewers should have different focus (note 92 C2, Anthony's question)

**Status:** research (Claude, 2026-11-30); A4 reached, not separated. The cuts are derived below. The unknowns are how this project's reviewers detect defects with and without a focus, which no outside researcher can supply, so it is an A2 exit. Measuring on the record's known defects (M10′) would have power of about 0.2, so it is not run, and GG (two generalists) stands. A seeded-defect measurement (M10″) could decide it; its size depends on within-note correlation, so a 60-read pilot comes first, and whether to spend it is put to Anthony. No ask is sent. Reviews 1 to 3 applied. Governs: the paired theory reviews of decision 2026-11-30 (note 96 R2); measurement M10′.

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

## 4. Measurement M10′ (withdrawn) and what could decide it

> **Withdrawn** (review 2): M10′, below, is not run; see "Why M10′ is not run". Its design is kept struck for the record.

> ~~Review 1 showed that randomizing live pairs over the arms cannot decide~~
> ~~this. Each arm's capture–recapture uses the arm's own two reviewers. Two~~
> ~~generalists who share blind spots then overstate their own union, which~~
> ~~biases the comparison against focus. And at a large focus effect, about~~
> ~~600 rounds per arm would be needed, against 79 theory review rounds so~~
> ~~far. So M10′ measures on defects already known, with every arm reading~~
> ~~the same text. That removes both problems.~~
>
> ~~- **The known defects.** For each theory review round on the record,~~
> ~~  take the revision the review read, and every defect known to be in it:~~
> ~~  those the record's reviews found (M1) and those M7 and M7b's blind~~
> ~~  checks found. This is set K.~~
> ~~- **The readers.** Each sampled revision is read blind by three fresh~~
> ~~  threads: two generalists G1 and G2, and one focused reader F, whose~~
> ~~  focus is group A or B, alternating by revision. None has seen the~~
> ~~  record, M7's checks or the others' findings. Each records its findings~~
> ~~  and minutes.~~
> ~~- **What is computed, per defect of K, directly and with no~~
> ~~  capture–recapture:**~~
> ~~  - each reader's detection, both overall and by group: d for G, and d_f~~
> ~~    and d_o for F;~~
> ~~  - the observed union of G1 and G2 (GG) and of G1 and F (GF);~~
> ~~  - for FF, the union of F's on-focus detection on one group and another~~
> ~~    focused reader's off-focus detection there. This is computed only if~~
> ~~    the GF arm shows d_f above FF's cut, since FF can only win then.~~
> ~~- **The comparison is paired by defect:** GF's union against GG's on the~~
> ~~  same defects, by McNemar's test on the discordant defects. The two~~
> ~~  generalists' shared misses are observed directly, so their dependence~~
> ~~  is measured, not assumed.~~
> ~~- **A fixed end point.** All theory review rounds on the record are used~~
> ~~  once. Their count is fixed now. The test runs once, at the end, at~~
> ~~  α = 0.05. GF is adopted if its union is higher and the test rejects.~~
> ~~  Otherwise GG stands, which is the A6 no-decision row. There are no~~
> ~~  repeated looks.~~
> ~~- **Its size.** The record has 79 theory review rounds, with about 5.7~~
> ~~  known defects each (M1: 160 defects over 79 rounds), so K is roughly~~
> ~~  450 defects, more with M7's. In a paired design, the power depends on~~
> ~~  how often the two unions disagree on a defect. That rate is what M10′~~
> ~~  measures, so the power is reported with the result, not assumed. If a~~
> ~~  real effect of the size review 1 simulated (0.636 against 0.578) is~~
> ~~  not separable at this K, the result lands in the no-decision row, and~~
> ~~  GG stands.~~

**Why M10′ is not run (review 2).** Three findings:
- K is about 196 defects, not 450: 160 from the record (2.0 per round)
  and 36 that only the blind checks found.
- K's selection favours GG. It holds the defects generalists found, so
  it over-represents defects that generalists catch easily. That removes
  about a third of GF's advantage.
- The power is too low. Under independence, with d = 0.35, F at 0.55 on
  its focus and 0.25 off it, and groups at 63/37, the discordant
  defects split 0.169 to 0.137 per defect. McNemar's power at α = 0.05
  is then 0.13 at K = 200 and 0.24 at K = 450, and review 2 finds the
  same.

So M10′ would almost surely land in the no-decision row, at the cost of
about 600 blind reads. By the same reasoning as A6's exit, it is not
run. **GG stands.**

**What could decide it: M10″, seeded defects.** Defects planted in
theory notes, with kinds drawn from M5's theory distribution (63/37),
can be as many as needed. They are also chosen independently of
generalists, which removes review 2's F1 bias. The note 87 R1 tool
reviews already planted defects.

The numbers, under independence:
- power 0.80 needs about 2,200 planted defects; 0.75 needs 2,000;
- at about 20 per note, that is about 110 notes;
- each note is read by three readers, so about 330 blind reads.

The remaining doubt is whether planted defects are caught like natural
ones. M10″ would score its readers on the natural defects of K as well,
as a check.

**Independence within a note (review 3).** McNemar treats the planted
defects as independent, but they sit about 20 to a note, read by the
same readers. With a within-note correlation ρ, the power at 2,200
defects is 0.77 at ρ = 0, 0.49 at ρ = 0.05 and 0.36 at ρ = 0.10. Twenty
planted defects is also about 3.5 times a note's natural load, which may
change the split-attention effect under test. Planting nearer the
natural load (about 6 per note) means about 370 notes and 1,100 reads
for the same defect count, or more if ρ > 0.

**A pilot first.** Twenty notes with 6 planted defects each, read by G1,
G2 and F (60 reads). The pilot estimates only:
- ρ;
- the discordance rate;
- how readers catch planted defects compared with the natural defects in
  the same notes.

It cannot estimate the focus effect. With 120 defects, the standard
error of b − c is about 0.05 against an assumed effect of 0.032
(review 4), so no decision is taken on the pilot's effect estimate.
M10″ is then sized from ρ and the discordance rate to detect the
smallest effect worth its reads. That effect is the assumed 0.55/0.25
focus, the +18% step in I1 below, at power 0.8 and α = 0.05. M10″ is
decided once, at its fixed end point.

**The stakes.** Focus changes detection, not how many defects are made,
so E[D₀] is held at 12.86 (= 4.5/0.35). With `c2-parallel.py`'s run() at
r = 2, I1 ×10⁻⁴ at t_p = 3 / 30 (review 3):
- d 0.35: 40.0 / 28.0;
- d 0.375: 47.0 / 32.9, about +18%;
- d 0.40: 54.4 / 38.0, about +36%.

GF's union of 0.61 to 0.64 corresponds to GG at d 0.375 to 0.40. So the
gain on every future theory review is about a sixth to a third. That
holds only if focus works as assumed (0.55 on focus, 0.25 off it); the
pilot measures that. Whether to spend the pilot, and then M10″, is a
choice about agent time.

## 5. Residual

- The grouping into A and B is a choice. The pilot's and M10″'s per-kind
  records let a different grouping be evaluated afterwards.
- Defects outside M5's kinds have no group. In FF nobody focuses on
  them, which is one more reason GF is the myopia-safe form.
