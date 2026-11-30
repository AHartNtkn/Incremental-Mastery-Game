# 113. Review findings with no live instance (note 92 C1, C10)

> **Superseded** by [decisions.md, "2026-11-30. Theory holds mathematics; workflow rules live in docs/workflow.md"](../decisions.md#2026-11-30-theory-holds-mathematics-workflow-rules-live-in-docsworkflowmd) (2026-11-30). The text below no longer applies; follow the pointer.

**Status:** research (Claude, 2026-11-30); awaiting review round 1. M18 measured: 15% of blocking findings change an act on stored or in-flight work, 24% act only at positions nothing reaches, and the hypothetical share rises from 4% in round 1 to 44% from round 8. D1 (record such findings as follow-ups instead of failing the round) is not separated from the status quo: it turns on the later cost of a recorded hypothetical defect, which nothing has measured, so the status quo stands and M19 measures it. D2 (scope a note to the cases that exist) is not taken. Governs: decision 2026-11-30 'Reviews run until clean'; the review procedure for theory notes; docs/workflow-correction.md W1's reachable-domain clause. Update this line and the index row when it becomes a rule (CLAUDE.md, "How to settle an open question" step 4).

2026-11-30. Claude's research. Procedure only. From Anthony's question
of 2026-11-30 22:02 UTC: "What, exactly, is the problem that multiple
reviews of the notes is supposed to solve? How does that advance the
actual goal of the repo?", and the coordinator's brief to measure the
yield of theory-note reviews by live effect.

**The question.** D1: does a review round of a theory note fail on a
blocking finding whose only effect is at positions that no stored or
in-flight work reaches? D2: does a theory note decide positions beyond
the cases that stored or in-flight work reaches?

**What reviews are for.** Note 92 §2.1's I1 counts correct accepted work
per agent time, and an accepted defect counts zero. A full review finds a
third to a half of a note's defects (note 96, M9), and a fix writes a new
defect about half the time (note 103, M13). So a note accepted after one
reading would usually carry a defect into the rules that build the game,
and review until two readers report nothing has the highest I1 against
caps (note 92 C1) and against passing minor-only rounds (note 107 R1).
Those derivations count every defect on the question alike. This note
separates them by what they change.

## 1. The measurement (M18)

`python3 docs/theory/92-measurements/m18.py` reads
`m18-findings.csv`: the 439 blocking findings of `docs/reviews/theory/`
on notes 85 to 111, each classed by its live effect (one judge; rows whose
reviewer wrote "no live instance" or "changes no stored ..." take class C
from that statement). Editorial, minor and side items are left out.

| Class | Meaning | Findings |
|---|---|---|
| A | the note gives a different act or output on stored or in-flight work (a record value, a selection, code, a stored draft's exit, a decision in force) | 64 (15%) |
| D | the note's decision at its operating point is not supported (a missing option or input row, an argument that does not give it) | 171 (39%) |
| B | text about the record or a source is wrong (a count, a citation, a stale version), and no act changes | 100 (23%) |
| C | the note acts wrongly only at positions no stored or in-flight work reaches | 104 (24%) |

- **By round.** Round 1: A 34%, D 33%, B 28%, C 4% (n = 90). Rounds 8
  and later: A 7%, D 25%, B 23%, C 44% (n = 95).
- **Where C concentrates.** Note 111 has 55 of its 64 blocking findings in
  C, and note 105 38 of 79. Each reached a round whose blocking findings
  were all C (105 round 11, 111 round 4). Every later round of the two
  (28 reviews) found 45 C, 1 B, and no A or D.
- **C breeds C.** Over 77 consecutive round pairs, round k+1's findings
  regressed on round k's give, per item fixed: V (A and D) → V 0.74, B → B
  0.66, H (C) → H 0.92 (bootstrap 5–95%: 0.79 to 1.07), and every cross
  rate within ±0.05 of zero (`n113-follow-up.py`,
  `fit()`). Fixing a hypothetical case writes another hypothetical case
  and nothing else. On notes 105 and 111 alone the ratio is 1.06 and 1.00.
- **What reached code or content.** Of notes 97 to 111, only 100, 101 and
  104 have a commit that touches a file outside the theory documents and
  `docs/ask-drafts/` (`bindings.py`, `compile.ts`); 106 and 110 touch only
  drafts.

## 2. D1: whether a hypothetical-only finding fails the round

**Options.** S (status quo; decisions 2026-11-30 "Reviews run until
clean" and "Two independent reviewers read each review round of a theory
note"; W1's clause that "a parameter in the domain a governing note
quantifies over" counts as ordinary use): every blocking finding fails the
round and is fixed. F: a finding the reviewer shows to act only at
positions no stored or in-flight work reaches is recorded in the note's
residual with its position, is not fixed, and does not fail the round;
when stored or in-flight work reaches a recorded position, that case is a
measured defect (W1) and the note reopens there (W5). F2: as F, but a
round whose only findings are such items still fails, so the note is read
again. Editorial items fail a round under all three (note 107 R1).

**Inputs.** I1 with M3's later cost c of an accepted defect (1 to 42 t_r;
note 103 §3); detection d = 0.32 (M9, note 96) and 0.6 (note 103); t_p =
3, 10, 30 t_r; §1's rates; and h, the expected later cost of one
hypothetical defect left in an accepted note: the probability p that work
ever reaches its position, times the cost of fixing it then. h has no
measurement.

**Derivation (A4).** `python3 docs/theory/92-measurements/n113-follow-up.py`
runs note 103's model with the three kinds V, B and H, at seed 1, four
starting points, e at its fit and both bounds. P counts notes accepted
with no V defect.

- **F takes fewer rounds and accepts more V defects.** At the fitted
  rates and d = 0.6, rounds fall from 8.0–15.7 to 5.0–6.6, and P falls by
  0.06 to 0.13. The fall in P is the re-read that note 107 §2 names: a
  round forced by an H item reads the whole note again and catches V
  defects the last round missed. F2 keeps part of it (P falls by 0.04 to
  0.09).
- **Which is higher on I1 turns on h.** F's I1 exceeds S's when h is below
  h*, which is 2.5 to 6.5 t_r across those rows (c from 1 to 42, every
  t_p), and −0.7 to 2.6 t_r at e's 5% bound. A negative h* means S is
  higher even at h = 0.
- **At d = 0.32, S is higher in every row at c = 42**, even at h = 0, and
  at c = 1 F is ahead only below h* of −5.7 to 3.6 t_r.
- **Where e ≥ 1, S has no end.** At e's 95% bound, 7% to 51% of S's runs
  never pass, so S's I1 is zero and F is higher at any h. Notes 105 and 111
  sit near there (§1).

**The record tests the re-read.** S's model predicts that a note reading
on past its first round free of V and B items finds 2.0 to 3.3 more V
items at d = 0.32, and 0.64 to 0.83 at d = 0.6. Four notes on the record
read on past such a round (98 from round 14, 104 from round 6, 105 from
round 11, 111 from round 4), for 18 rounds, and found no A or D finding.
At d = 0.32 that has probability at most about 3×10⁻⁴; at d = 0.6, 0.04
to 0.08. So
the record contradicts the d = 0.32 rows, and the d = 0.6 rows remain.
There the decision turns on h against h* of about 0 to 6.5 t_r, and on e.

**So D1 is not separated.** h is p times a fix: a recorded position
reached by a new case is fixed with the case in hand, at about one review
series (F's time from two V items and one B item at d = 0.6 is 12.9 t_r).
F is ahead only if p is below about 0.2 to 0.5 in the fitted rows, and not at all in some rows at e's lower
bound. None of the 104 C findings has been reached by stored work since it
was reported, but the record covers hours to days of each note's life, so
it does not bound p over that life. p is this project's own process rate,
so it is measured, not asked (A2): M19.

**M19 on the history so far.** No C finding on the record has been
reached after its note was accepted, so no late fix has a cost to compare
with an early one. Two things bear on p:

- **The multi-reading positions were reached within hours.** Note 111's
  round 1 (18:57 UTC) and later readers wrote that no stored A4 has an
  open fact or a ranging input. Note 106's thread then stored
  `real-box-certificates-3` (20:21) and `-4` (20:35), whose A4s value
  options on open facts per family. Round 10's readers found both drafts
  outside the note's scope and sent to two cases (review 20 B1; review 19
  B2), one of them a live act (the dominated O0 held where the stored
  exits decide). About 58 of the 93 C findings of notes 105 and 111 are on
  multi-reading positions (a keyword reading of their text, not a count of
  positions those drafts reach).
- **The label "no live instance" itself errs.** The statements of rounds 6
  to 9 that no stored A4 has open facts were false after 20:35. Under F, a
  mislabelled live finding is recorded instead of fixed, which F's model
  above does not charge.

Both point to a larger p than the 0 of 104 suggests, in the regime where
threads are writing new drafts. They do not measure it.

**M19 (prospective, commissioned).** Each blocking finding states whether
it has a live instance, naming what stored and in-flight work was checked
(the readers of notes 105 and 111 already do). `m18.py` counts, for every
C finding, whether a later stored draft, record or item reaches its
position, and on each note reading past a round with no A, B or D
finding, what the later rounds find. D1 is evaluated again when p's 95%
upper bound falls below h*'s least value in the rows the record has not
rejected, or when the 95% lower bound on a note's e, taken over its last
five round pairs, is at or above 1 (S then has no expected end there).

**Note 111 does not meet that second condition.** Its C findings by
round are 4, 4, 5, 6, 6, 8, 10, 8, 4, 5 (round 10: reviews 19 B1, B4, B5
and 20 B2, B3). e over all nine pairs is 56/55 = 1.02, and over the last
five 35/36 = 0.97. With about 36 items in the window, the ratio's 95%
interval is about 0.6 to 1.5, so the series is not shown to have no end,
and the comparison for it is the h-dependent one above, not separated.
Round 10, which scoped the rule to the stored drafts, also brought two
live findings (review 19 B3, review 20 B1).

## 3. D2: a note decides only the cases that exist

**Options.** S: an author writes what the note's question covers (note
103 A0). O: a note states its rule only for the cases stored or in-flight
work reaches, and says the rest is undecided until a case reaches it.

**Derivation.** O removes H text before review, so it has F's rounds and
F's loss of re-reads. At a reached position it has no rule, so the case
waits for a note to decide it: a cost at least the fix F pays there. So O
is never ahead of F at any h, and against S it turns on the same h. Not
taken. An author may still narrow a note's scope under A0, as note 111's
round 10 does.

## 4. Rules

**R1 (D1, D2: the status quo stands).** A round fails on any blocking
finding, as now. Recording hypothetical-only findings as follow-ups (F or
F2) and scoping notes to existing cases (O) are not separated from S (§§2,
3), so by A6 S stands. In-flight series continue under it.

**R2 (measurement M19).** Every blocking finding in a theory review
states whether it has a live instance and what was checked. M19 counts
reach and the re-read yield as §2 says. A finding whose reach is not
determined is not labelled hypothetical.

## 5. Residual (W9)

- M18's classes are one judge's. A and D are told apart by whether the
  finding names a stored output that changes; D findings whose fix in fact
  changed an output are undercounted as A.
- The extractor reads labelled findings; reviews of notes 85 to 97 often
  state no round, so the round tables use the reviews that do.
- §2's rates are fitted on round-level counts of both readers, not on
  each finding's origin (note 103's M13), and both readers' copies of one
  finding are counted twice. The fit is a regression, not a measurement of
  children per fix.
- R2 is prose in the reviewers' brief. Nothing refuses a finding that
  does not state its live instance.
- This note's own question is about the review process; under note 108 R1
  it opened on a measured defect (§1's late-round yield), not on a cap.
