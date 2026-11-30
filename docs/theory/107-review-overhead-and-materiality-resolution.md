# 107. Review overhead: minor findings, and a tie on the stored work (note 92 C1, C10)

> **Superseded** by [decisions.md, "2026-11-30. Theory holds mathematics; workflow rules live in docs/workflow.md"](../decisions.md#2026-11-30-theory-holds-mathematics-workflow-rules-live-in-docsworkflowmd) (2026-11-30). The text below no longer applies; follow the pointer.

**Status:** research (Claude, 2026-11-30); passed round 3 (reviews 5 and 6); reviews 1 to 4 applied. R1: a round still passes only when both readers report nothing; letting minor-only rounds pass is below the status quo except at production times under about 5 t_r, which M2 has not measured. D2 (stopping a note whose options tie on the stored work) is not taken: its one candidate case is not a tie (§3). Governs: decision 2026-11-30 'Reviews run until clean'; the review procedure for theory notes. Update this line and the index row when it becomes a rule (CLAUDE.md, "How to settle an open question" step 4).

2026-11-30. Claude's research. Procedure only. From Anthony's audit of
2026-11-30 17:33 UTC, which says review and meta-process work has
displaced the stages a playable subject needs, and proposes that minor
findings stop failing a round and that a note's materiality be checked
before it is reviewed.

**The question.** Two decisions. D1: does a review round of a theory note
pass when its readers report only side or citation items (note 103's
classes) and no defect on the question? D2: does a theory note whose
options give the same outputs on the stored work go through review rounds
at all?

## 1. The measurement (M16)

`python3 docs/theory/92-measurements/m16.py 595b6a6c` (the commit that
added this note, which it counts) prints:

- **Commits.** Since 2026-11-29, 291 of 402 non-merge commits touch only
  theory notes and their reviews; 9 touch `interfaces/`,
  `procedure/dag.py` or `procedure/durations.py`. Since 2026-11-23 the
  shares are 469 and 70 of 1,102.
- **Review files per note.** Note 98 has 36, note 101 22, note 100 16,
  notes 88 and 103 14 each, notes 97 and 79 10 each, notes 104 and 105 8
  each.
- **The critical path.** `procedure/dag.py` and `procedure/durations.py`
  were last changed on 2026-11-26, and so were the last reviews of the
  item compiler, gates, dag builder and durations tools, each a fail.
  `docs/status.md` lists grade 4's interfaces, gates, durations and dag
  stages as never run.

## 2. D1: whether a round with only minor items passes

**Options.** A0 (status quo, decisions 2026-11-30 "Reviews run until
clean" and "Two independent reviewers read each review round of a theory
note"): a round passes only when both readers report nothing. B: a round
that reports side or citation items and no defect on the question passes;
its items are fixed after it, with no further round.

**Inputs.** Note 103 §1's two-kind rates (pooled over notes 97 to 101;
notes 98 and 101; note 98's one-class rounds as a bound), its model
(`n103-two-kind.py`, two readers), detection d = 0.6 (note 103's) and
0.32 (M9's theory d, note 96 §2), t_p = 3, 10, 30 t_r, and an accepted
defect's later cost c of 1 to 42 t_r (note 103 §3 from M3).

**Derivation (A4).** `python3 docs/theory/92-measurements/n107-minor-pass.py`
runs both options on note 103's model, B adding only the rule that a
side-only round ends the series (its side fixes still make a defect with
probability s, unreviewed). At seed 1, in all 18 rows (two d, three rate sets, three
starting points):

- B takes fewer rounds (for example 4.5 to 3.4 at the pooled rates,
  d = 0.6, D₀ = 2, N₀ = 1).
- B accepts a defect on the question more often: P falls by 0.12 to 0.51
  (0.871 to 0.739 in the same row).
- B's I1 is lower at t_p = 10 and 30 in every row, at every c ≥ 0. At
  t_p = 3 it is higher in 5 rows, and only while c is below 2.4
  t_r; above that, inside M3's range, A0's is higher in every row.
  Over seeds 1 to 5 that cut runs from 2.4 to 3.2 t_r and the count of
  rows is 4 or 5 (review 2, S2).
- c* is linear in t_p (c* = K − t_p, review 1), so with K at most 3.2 + 3
  = 6.2 and M3's c ≥ 1, B can be higher only where t_p is below about 5.2
  t_r.

The reason is note 103 §3's: the round that a side item forces also
re-reads the whole note, and two readers catch a defect on the question
that the earlier round missed with probability 1 − (1 − d)². Ending the
series at the first side-only round gives up that re-read.

## 3. D2: a note whose options tie on the stored work

**Governing text.** W1 (note 87 R1): "A review fails, and a change
starts, only on a defect shown on the stored work, on the work in flight,
or on an input the tool's ordinary use produces." D2 is itself a workflow
change, so it starts only on a measured case: a note reviewed to a clean
round whose options give the same outputs on the stored work and the work
in flight.

**The one candidate is not such a case.** Note 98 took 36 review files
(§1), and its §6 says the adopted rule changes nothing on grade 4's
record beyond note 78's |R_T| = 1 types. That compares the chosen rule
with the status quo. Its options do not tie: its §4 says option 3 would
switch the card types, and `cnt.choose` and `fac.pick_side`, on grade 4's
record (review 1, F2). No other note in §1 is shown to tie.

**So D2 is not taken.** No defect is measured, and W1 opens no change.
Research-asks A4's first exit does not supply a stop either: on a tie it
makes the objective for that regime the research question, restarting
at A1 (review 1, F1; review 2, B2). If a note is later measured to tie
on the stored work, D2 opens from that case and is decided on note 92
§2.1's I1.

## 4. Rules

**R1 (D1; A0 stands).** A review round of a theory note passes only when
both readers report nothing, as now. B is below A0 except where t_p is
under about 5.2 t_r (§2), and t_p for a theory note is M2's, which note
92 lists as open. So D1 is not separated over the domain, and by A6 the
status quo stands. t_p is this project's own process time, so it is
measured (M2), not asked. D1 is evaluated again if M2 puts a theory
note's t_p below that cut.

**D2: not taken** (§3).

## 5. Residual (W9)

- R1 changes no text or tool, so W2 has nothing to build.
- §2's model takes note 103's rates as fixed; it inherits that note's
  residuals (one judge's classes, two long series).
- The share of commits on theory work (§1) is a fact about which threads
  were run, which this note does not decide.
