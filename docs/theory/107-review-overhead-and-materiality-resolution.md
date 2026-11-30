# 107. Review overhead: minor findings, and a tie on the stored work (note 92 C1, C10)

**Status:** research (Claude, 2026-11-30); in review. R1: a round still passes only when both readers report nothing (the status quo is not beaten by letting minor-only rounds pass). R2 proposed: a theory note on how a stage makes its outputs first counts the stored outputs its options change, and stops at a tie. Governs: CLAUDE.md 'How to settle an open question' step 3; docs/workflow-correction.md W1; the review procedure for theory notes. Update this line and the index row when it becomes a rule (CLAUDE.md, "How to settle an open question" step 4).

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

`python3 docs/theory/92-measurements/m16.py` at the commit that adds this
note prints:

- **Commits.** Since 2026-11-29, 290 of 401 non-merge commits touch only
  theory notes and their reviews; 9 touch `interfaces/`,
  `procedure/dag.py` or `procedure/durations.py`. Since 2026-11-23 the
  shares are 468 and 70 of 1,101.
- **Review files per note.** Note 98 has 36, note 101 22, note 100 16,
  notes 88 and 103 14 each, notes 97 and 79 10 each, notes 104 and 105 8
  each.
- **Minor-only failures.** Of 112 theory review commits that fail, 6
  fail on minor items only (by their subjects).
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
probability s, unreviewed). In all 18 rows (two d, three rate sets, three
starting points):

- B takes fewer rounds (for example 4.5 to 3.4 at the pooled rates,
  d = 0.6, D₀ = 2, N₀ = 1).
- B accepts a defect on the question more often: P falls by 0.12 to 0.51
  (0.871 to 0.739 in the same row).
- B's I1 is lower at t_p = 10 and 30 in every row, at every c ≥ 0. At
  t_p = 3 it is higher in 5 rows, and only while c is below 2.4
  t_r; above that, inside M3's range, A0's is higher in every row.

The reason is note 103 §3's: the round that a side item forces also
re-reads the whole note, and two readers catch a defect on the question
that the earlier round missed with probability 1 − (1 − d)². Ending the
series at the first side-only round gives up that re-read. Only 6 of 112
failing rounds were minor-only (§1), so B would also save little.

## 3. D2: a note whose options tie on the stored work

**Governing text.** W1 (note 87 R1): "A review fails, and a change
starts, only on a defect shown on the stored work, on the work in flight,
or on an input the tool's ordinary use produces", reachable states
included. Research-asks A4's first exit stops an ask when the options tie
at the operating point.

**Reading.** A theory note that decides how a stage makes its outputs
proposes a change to that stage. If every option gives the same outputs
on the stored work, on the work in flight and on the inputs W1 counts,
no defect is shown, and the stage's work does not wait on the decision.
Reviewing it to a clean round then spends review time on a decision that
changes no output now. Parking it defers that time to when an input
appears on which the options differ; if none appears, the time is saved.

**Measured case.** Note 98 took 36 review files (§1), and its §6 says
that on grade 4's record its rule changes nothing beyond the |R_T| = 1
types that note 78 already covers.

## 4. Rules

**R1 (D1; not separated, A0 stands).** A review round of a theory note
passes only when both readers report nothing, as now. B is below A0
everywhere except at t_p = 3 with c under 2.4 t_r (§2), so by A6 the status
quo stands. s, c and t_p are this project's own process quantities,
measured by M14, M15 and M3 (note 103), so no ask is sent.

**R2 (D2).** Before a theory note that decides how a stage makes its
outputs goes to its first review round, it states the number of stored
outputs, and of inputs counted by W1, on which its options give different
outputs, computed by a script the note cites. If that number is zero on
every subject, the note records the count and stops, parked on a tie at
the operating point. Its one review checks that the count reproduces (a
reproduction, note 56 §3). It reopens when a stage run, or a new subject,
produces an input on which the options differ. A note already in review
applies R2 at its next round.

## 5. Residual (W9)

- R2's count is the author's script. A reader reproduces it; nothing
  refuses a review round on a tied note (W2's refusing half is missing:
  CLAUDE.md step 3 guides, nothing blocks).
- R2 does not apply to a note about the workflow itself, whose options
  change time and defects rather than stored outputs. W1 already asks such
  a change for a measured defect.
- §2's model takes note 103's rates as fixed; it inherits that note's
  residuals (one judge's classes, two long series).
- The share of commits on theory work (§1) is a fact about which threads
  were run, which this note does not decide.
