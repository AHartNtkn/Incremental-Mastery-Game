# 94. How a fix is made and when to construct (note 92 C9, C3)

**Status:** research (Claude, 2026-11-30); A4 reached for both decisions, neither separated. Their unknowns are properties of this project's own process, which no outside researcher can supply, so each is an A2 exit: measurements M7 and M8 are commissioned, and each decision is applied by its cut below when they report. No ask is sent. Governs: docs/workflow-correction.md W5, W6; review procedure.

2026-11-30. Claude's research. Procedure only. Decisions C9 and C3 of
[note 92](92-coordination-research-program-resolution.md), on the
inputs of M5 (`docs/theory/92-measurements/m5.py` at 5fbd4795).

**The question.** Note 92 §4.2 found that review rounds after the second
exist mostly to catch defects that fixes made (ι ≈ 0.5 to 0.6), so the
waste is in how fixes and first drafts are made. C9 asks how a fix is
made; C3 asks when a recurring kind of defect is removed by a
construction rather than by review.

## 1. C9: how a fix is made

**A1.** Lands in `docs/workflow-correction.md` W5 and the review
procedure (decision 2026-11-26 "A review answers its declared
question"). Options, from the kinds of fix M5 distinguishes:

- **F0 (status quo).** The author patches the artefact (theory) or edits
  the chosen inputs and recomputes (content, tools); the next full review
  checks it.
- **F1.** Another thread makes the fix.
- **F2.** A defect in a tool's output is fixed by changing the tool and
  recomputing, not by patching the output or its inputs.
- **F3.** After each fix, the fix's diff and the text that depends on
  what it changed are checked, until such a check is clean; then the full
  review runs as in F0.

**A2.** Objective I1 and model I3 (note 92 §§2.1, 2.3); operating point
d ≈ 0.9, λ ≈ 0.5, ι ≈ 0.55, d·E[D₀] ≈ 4.5, t_f ≈ 0.3 t_r (note 92 §4.2);
ι by kind of fix (M5).

**A4.**

- **F1 against F0.** M5: content fixes by the author made 196 defects
  per 296 fixed (0.66), by another thread 5 per 13 (0.38), but the
  latter is one fix window. One window cannot separate the rates. Theory
  and tool fixes were all by their authors. Not separated; the unknown
  is ι by who fixes.
- **F2 against F0.** M5: tool fixes by recomputation 3 per 46 (0.07),
  by text patch 3 per 7 (0.43). The patches were to different artefacts
  (a tool's prose, its review records), so the two rates do not compare
  the same fix made two ways. Content fixes are already recomputations
  (0.65): the defects they make are in the chosen inputs the author
  edited (domain-range 49, choice-untraced 34, false-text 31 of 201),
  which recomputation does not guard. Not separated.
- **F3 against F0.** Neither option accepts a defect that the other's
  final clean full review would catch, and F3 checks each fix before
  the full review, so F3 accepts no more defects than F0. The comparison
  is time. In the I3 model at the operating point
  (`python3 docs/theory/92-measurements/n94-c9.py`), F0 takes 14.6 t_r per
  artefact and accepts 0.19 defects. F3 takes less time exactly when the
  diff check's time t_d is below a cut that rises with its detection
  d_f of fix-made defects:

  | d_f | cut on t_d / t_r | F3's accepted defects at the cut |
  |---|---|---|
  | 0.5 | 0.34 | 0.11 |
  | 0.7 | 0.44 | 0.07 |
  | 0.9 | 0.53 | 0.04 |

  Because F3 also accepts fewer defects, the time cut is conservative:
  F3 is better on I1 everywhere below it. The model's full-round count
  (8.5) exceeds the record's mean rounds to a first theory pass (4.0,
  note 92 §2.2), so the cut is recomputed with the measured inputs when
  M7 reports, with the script above. Not separated: the unknowns are
  t_d / t_r and d_f.

**Why no ask.** Every unknown here (ι by who fixes, the time and
detection of a diff check) is a property of how this project's threads
work. No outside researcher can supply it; the source is a measurement
of the record. That is the A2 exit: the input is settled first, by M7.

**M7 (commissioned).** A blinded, retrospective diff check, which leaves
the running process untouched:

- Sample fix windows from `m5.py --csv`: 20 theory windows and 10
  content windows, each with at least one fix-made defect on the record,
  and 10 windows with none.
- For each, a thread that has not read the later reviews is given only
  the fix commit's diff and the artefact as it stood after it. It checks
  the diff and the text that depends on what changed, against the same
  declared question, and records the time taken and its findings.
- d_f is the share of the record's fix-made defects in the sample that
  the check reports. t_d / t_r is the check's time over the full-round
  time of the same artefact in the record (note 92 §2.2, M2).
  Non-defect findings per check give the diff check's λ.
- ι by who fixes (F1) cannot be measured retrospectively, because only
  one window was fixed by another thread. It stays unmeasured until
  open tool editing (note 92 C4) produces other-thread fixes, which M6's
  rerun will count.

**Application.** When M7 reports, rerun `n94-c9.py` with the measured
d_f and λ. F3 is adopted if the measured t_d / t_r is below the cut, by a
decision entry amending W5. Otherwise F0 stands. F1 and F2 stay F0 until
their unknowns are measured.

## 2. C3: construction against inspection

**A1.** Lands in `docs/workflow-correction.md` W5 and W6 and note 56.
Options, for each kind of defect k: inspect until k has occurred n times,
then build a construction that cannot produce it (n = 1, 2, …); build it
before first production; never build it (status quo in practice, note
92 §2.2).

**A2.** M5's 20 kinds with their recurrence. In the same artefact, a
later round finds the kind again for most kinds: choice-untraced 94%,
step-omitted 94%, domain-range 89%, derivation 68%. Elsewhere, over 85%
recur in another artefact for most kinds. Two kinds do not: misread-rule
16% and count 27%. Note 56 limits construction to values a function
determines. Judgment (a reason's truth, a reading of a rule) stays a
review, so kinds such as derivation, false-text and misread-rule cannot
be constructed away whatever their recurrence.

**A4.** For a kind k, let c_k be the cost of one occurrence (its finding,
its fix, and the defects that fix makes at rate ι). Let C_k be the cost
of a construction that removes k, which exists only if a function can
decide k. Let F_k be the number of future occurrences under inspection.

- Never building costs c_k F_k. Building at the first occurrence costs
  c_k + C_k.
- Neither dominates without C_k against c_k F_k. M5 makes F_k large for
  the kinds that recur: 75 domain-range defects over 3 series. It does
  not fix C_k.
- The rule "build when the cost already spent on k reaches C_k" costs at
  most twice the better of the two in hindsight, whatever F_k is (the
  deterministic break-even rule of rent-or-buy problems). Never building
  has no such bound.
- That is a worst-case guarantee, not I1's expected value. So it gives
  the rule's form, not a separation.

Not separated. The unknown per kind is C_k / c_k, plus whether a
function can decide k.

**Why no ask.** C_k and c_k are times this project spent. Whether a
function can decide a kind is note 56's own test, applied per kind. Both
come from the record, not from a researcher.

**M8 (commissioned).**

- For each kind with recurrence over 50%: classify it as decidable by a
  function or judgment-only (note 56 §§3, 6), with the reason.
- For each decidable kind: measure c_k, the mean review and fix time per
  occurrence (M2, from the review and fix commits of M1's rows).
- Measure C_k from a past construction that removed a comparable kind,
  where one exists: the time from its first commit to its passing tool
  review, for example the certification of ranges for domain-range. For
  a kind with none, the estimate is the builder's own, recorded before
  building and graded against the actual time.

**Application.** When M8 reports, build at once a construction for each
decidable kind with C_k ≤ c_k F̂_k, where F̂_k is the occurrences expected
in the remaining work: the per-artefact rate times the artefacts still
to produce. For the others, build when the cost spent on the kind
reaches C_k. Judgment-only kinds stay with review, and C9 governs how
their fixes are made.

## 3. Residual

M5's kinds are judgments, and its introducing commit is M1's
approximation. The I3 model does not reproduce the record's round
counts at the operating point (§1), so the cut is recomputed from M7's
measured values, not read from the table above. F1 waits on other-thread
fixes that do not exist yet.
