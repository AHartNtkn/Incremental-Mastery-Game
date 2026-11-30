# 94. How a fix is made and when to construct (note 92 C9, C3)

> **Superseded** by [decisions.md, "2026-11-30. Theory holds mathematics; workflow rules live in docs/workflow.md"](../decisions.md#2026-11-30-theory-holds-mathematics-workflow-rules-live-in-docsworkflowmd) (2026-11-30). The text below no longer applies; follow the pointer.

**Status:** §2 (C3): review 3 passed; decision 2026-11-30 "Recurring defect kinds stay with review; no new automated guard on the remaining work (note 94 §2, note 92 C3)", approved by Anthony. §1 (C9): content F0 stands; theory not separated after M7b exhausted the record, so F0 (the status quo) stands as no-decision. (Claude, 2026-11-30); A4 reached for both decisions, neither separated by derivation alone. C3 is applied to M8's measurements in §2: no construction is decided. The status quo of inspection stands until each kind's per-use cost and a sourced remaining artefact count are measured, and for the partly decidable kinds (M8b) a new construction for choice-untraced and step-omitted is decided against on the remaining work. Their unknowns are properties of this project's own process, which no outside researcher can supply, so each is an A2 exit: measurements M7 and M8 are commissioned, and each decision is applied by its cut below when they report. No ask is sent. Governs: docs/workflow-correction.md W5, W6; review procedure.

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
- **F3 against F0.** Both options end on a clean full review, but the
  two differ on both terms of I1. F3's diff checks catch fix-made defects
  before the full review. Their non-defect findings (λ_d per check) also
  cause fixes, and the defects those fixes make escape the diff check
  at rate 1 − d_f. So F3 can accept more defects than F0 when d_f is low
  and λ_d high (review 1 F1: at d_f = 0.1, t_d = t_r, F3 accepts 0.227
  against F0's 0.191). In the I3 model at the operating point
  (`python3 docs/theory/92-measurements/n94-c9.py`, with λ_d = λ·t_d/t_r),
  F0 takes 14.6 t_r per artefact and accepts 0.19 defects. F3 takes less
  time exactly when the diff check's time t_d is below a cut that rises
  with its detection d_f of fix-made defects:

  | d_f | cut on t_d / t_r | F3's accepted defects at the cut |
  |---|---|---|
  | 0.5 | 0.34 | 0.11 |
  | 0.7 | 0.44 | 0.07 |
  | 0.9 | 0.53 | 0.04 |

  At these cuts F3 also accepts fewer defects, but that depends on λ_d,
  so both terms are compared at the measured point. The model's
  full-round count (8.5) exceeds the record's mean rounds to a first
  theory pass (4.0, note 92 §2.2), so the comparison is recomputed with
  the measured inputs when M7 reports, not read from this table. Not
  separated: the unknowns are t_d / t_r, d_f and λ_d.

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
  the fix window's whole diff and the artefact as it stood at the window's end. It checks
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

**M7's result** (`python3 docs/theory/92-measurements/m7.py` at
ecddc453; the checks in `m7-checks.csv`, matched in `m7-match.csv`).
Forty windows were checked blind. The table gives exact 95% intervals
for d_f, the interquartile range for t_d / t_r, and the range for λ_d
(non-defect findings per check):

| Class | d_f | t_d / t_r | λ_d |
|---|---|---|---|
| theory | 0.25 [0.13, 0.41]; 0.15 without prior exposure | 0.12 [0.09, 0.20] | 0.32 – 0.39 |
| content | 0.11 [0.04, 0.22]; 0.07 without | 0.030 [0.017, 0.037] | 0.33 |

The script was run at the point estimates and at the corner of each box
that favours F3 most (highest d_f, lowest t_d and λ_d):

| Run (d_f, t_d/t_r, λ_d) | F3 time (t_r) | F3 accepted | F0: 14.6 t_r, 0.190 accepted |
|---|---|---|---|
| theory point (0.25, 0.12, 0.35) | 19.8 | 0.177 | F0 faster |
| theory best corner (0.41, 0.09, 0.32) | 15.7 | 0.138 | F0 faster |
| content point (0.11, 0.03, 0.33) | 20.2 | 0.207 | F0 better on both |
| content best corner (0.22, 0.017, 0.33) | 18.1 | 0.183 | F0 faster |

**Against I1 and across d (review 4).** Comparing time and accepted
defects at d = 0.9 alone is not enough. M7 shows that reviews miss more
than that (below): capture–recapture on M7's matched and unmatched
defects gives d ≈ 0.5. So I1 = P(no defect accepted) / (t_p + review
and fix time) is compared with E[D₀] = 4.5/d (`n94-c9.py --i1 <d> <t_p>
<λ_d> <t_d/t_r> <d_f>…`):

- **Content: F0 stands.** At content's most F3-favourable corner (d_f =
  0.22, t_d/t_r = 0.017, λ_d = 0.33), F0 has the higher I1 at d = 0.5 and
  d = 0.9, for t_p = 3 and 30.
- **Theory: not separated.** At theory's most F3-favourable corner
  (t_d/t_r = 0.09, λ_d = 0.32), F3 overtakes F0 once d_f passes a cut.
  The cut falls as d falls and as t_p grows:
  - at d = 0.5 it is 0.30 (t_p = 3), 0.28 (t_p = 10) and below 0.26
    (t_p = 30);
  - at d = 0.4 it is 0.28 (t_p = 3);
  - at the theory point (t_d/t_r = 0.12, λ_d = 0.35) it is higher: about
    0.41 at d = 0.9, 0.33 to 0.41 at d = 0.7 (0.25 to 0.33 at t_p = 30),
    and 0.25 to 0.33 at d = 0.5.
- The measured d_f is 0.15 [0.06, 0.30] once the findings that later
  text may have prompted are left out, and 0.25 [0.13, 0.41] with them.
  Both intervals straddle the cut where d is low. The unknowns are
  theory's d_f and d.

**Why still no ask.** Both unknowns are properties of this project's
reviews and checks. Two measurements narrow them:

- **M7b.** A blind check of the 12 theory windows with fix-made defects
  that M7 did not sample, by a thread that has not seen the record or
  M7's matching. This narrows d_f.
- **M9.** The detection d of full reviews by capture–recapture between
  the record and M7, per class, with its interval.

Theory's C9 is applied when they report: F3 is adopted if d_f's
interval lies above the cut at d's interval, and F0 stands if it lies
below. Until then, F0 stands.

**M7b and the pooled theory result** (`m7.py --sets m7,m7b`, `m9.py
--sets m7,m7b` at 2cd4ce91). All 32 theory windows with fix-made defects
are now checked. Pooled, without prior exposure:
- d_f = 0.22 [0.14, 0.33];
- λ_d = 0.25 to 0.35 per window;
- t_d/t_r = 0.18 [0.08, 0.22] (0.14 with all windows);
- d = 0.35 [0.22, 0.50] (note 96 §3).

With `n94-c9.py --i1`, at the point (t_d/t_r = 0.14, λ_d = 0.30) and the
corner (0.08, 0.25), for d = 0.20, 0.35 and 0.56 and t_p = 3 and 30:
- F0 wins at d_f = 0.14 everywhere.
- F3 wins at d_f = 0.33 everywhere.
- At d_f = 0.22, F3 wins at the corner for d of 0.35 or less, and at
  d = 0.50 with t_p = 30 (review 2 of note 96); F0 wins otherwise.

So d_f's interval straddles the cut throughout d's interval. **Theory's
C9 is not separated, and the record holds no more windows to narrow
it.** By A6, a comparison left undetermined maps to the status quo, so
F0 stands for theory as well. It is reopened only if prospective diff
checks are run, which nothing currently plans. Note 96 shows that
detection d, not the fix method, dominates I1 at the measured point.

**Also from M7.** At d ≈ 0.5, the model accepts a defective theory note
about four times in five under F0 (P correct ≈ 0.19). F3 reaches at most
about 0.29 in the measured box.
Raising detection may matter more than how fixes are made. That bears
on C2 (what gets reviewed, and how), which is opened next.

**What M7 found besides.** The blind checks found 24 defects that no
review on the record ever found, 17 in theory notes and 7 in content.
Two content defects are still present at HEAD (W01-F2 and W11-F1:
generators exclude part of the declared box). Full reviews therefore
miss more than the d ≈ 0.9 of note 92 §4.2 suggests. That estimate counts
only defects some review eventually found. Note 92 §4.2 is rechecked at
lower d in that note (C1 holds).

~~**Application.** When M7 reports, run `n94-c9.py <d_f> <t_d/t_r> <λ_d>` with the measured values. F3 is adopted, by a decision entry amending W5, if it is at least as good as F0 on both time and accepted defects there. Otherwise F0 stands. F1 and F2 stay F0 until their unknowns are measured.~~ Superseded by review 4: C9 is applied on I1 across d, as stated under "Against I1 and across d" above.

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

**A4.** For a kind k, let c_k be the cost of one occurrence: its share
of the review that found it, its fix, and the defects that fix makes at
rate ι, each of which costs the same again, so c_k = (r_k + f_k) / (1 − ι).
Here r_k and f_k are the review and fix time per occurrence, and ι is the
rate of the kind of fix window that fixes it (M5). Let C_k be the cost of
a construction that removes k, which exists only if a function can
decide k. Let F_k be the number of future occurrences under inspection.

- Never building costs c_k F_k in expectation. Building now costs C_k.
- I1 is an expected rate, so building is better exactly when
  C_k ≤ c_k E[F_k]. Neither option dominates without both sides.
- M5 makes E[F_k] large for the kinds that recur (75 domain-range
  defects over 3 series) but does not fix C_k.

Not separated. The unknowns per kind are C_k, c_k and E[F_k], and
whether a function can decide k.

**Why no ask.** C_k and c_k are times this project spent. Whether a
function can decide a kind is note 56's own test, applied per kind. Both
come from the record, not from a researcher.

**M8 (measured at 2a1a078c; protocol below).**

- For each kind with recurrence over 50%: classify it as decidable by a
  function or judgment-only (note 56 §§3, 6), with the reason.
- For each decidable kind: measure r_k and f_k (M2, from the review
  and fix commits of M1's rows). A round's review time is split equally
  among that round's findings, and a fix window's time among the items
  it fixed. Compute c_k = (r_k + f_k) / (1 − ι) with ι from M5's kind of
  fix window.
- For each decidable kind: give E[F_k] as the kind's occurrences per
  artefact of its class times the artefacts of that class still to
  produce (the remaining stages in `pipeline.py status`), with the
  per-artefact rate's 95% interval.
- Measure C_k from a past construction that removed a comparable kind,
  where one exists: the time from its first commit to its passing tool
  review, for example the certification of ranges for domain-range. For
  a kind with none, the estimate is the builder's own, recorded before
  building and graded against the actual time.

**M8's result** (`python3 docs/theory/92-measurements/m8.py` at
2a1a078c; judgments with reasons in `m8-kinds.csv`). Every kind but
dag-rule recurs in 89–99% of cases, so recurrence separates nothing. Of
the 20 kinds, 5 are decidable by a function, 6 partly, and 9 are
judgment-only. For the 5 decidable kinds, c_k uses the median review
and fix minutes (the means are skewed by long gaps) divided by 1 − ι for
the class where the kind occurs most (M5: theory 0.52, content 0.65,
tool 0.11). N*_k = C_k / (c_k × rate) is how many more artefacts of that
class make building worth it:

| Kind | Class (rate per artefact) | c_k (min) | C_k (comparable construction) | N*_k |
|---|---|---|---|---|
| unreproducible | content (0.40) | 9.0 / 0.35 = 26 | 0.2 h (research-certificates, its pass later overturned) | 1.2 |
| count | theory (0.73) | 1.6 / 0.48 = 3.3 | 0.2 h (game-constants) | 5 |
| unconstructed | content (1.40) | 2.0 / 0.35 = 5.7 | 0.9 h (pipeline) | 7 |
| domain-range | content (15.0) | 8.8 / 0.35 = 25 | ≥ 95 h (grade 4 certify, no pass yet) | ≥ 15 |
| dag-rule | content (1.2) | no later review | — | — |

Reading the table against the remaining work (review 2, G1 and G2):

- **The cut needs the per-use cost.** C_k above is the one-time build
  time only. A construction that runs at every use also costs u_k per
  use. For example, rebuilding a content stage before each review costs
  about 2.5 h for grade 4's certify, against about 10 minutes of
  expected unreproducible defects per content artefact. So the cut is
  C_k + u_k × uses ≤ c_k × E[F_k], and u_k is not measured. The
  research-certificates comparable's pass was later overturned, so its
  C_k is at best a lower bound.
- **unreproducible.** It occurred in 2 of 5 content series. The exact
  Poisson 95% interval for its rate is 0.048 to 1.45, so N* runs from
  0.32 to 9.5 against about 8 remaining content stages. The interval
  straddles the cut even before u_k is counted.
- **count.** It occurred in 11 of 15 theory series, so N* runs from 2.8
  to 9.9. The remaining number of notes has no source: a pace is not a
  remaining count.
- **unconstructed.** N* = 7 against about 8 remaining content stages,
  which is within the rate's uncertainty.
- **domain-range.** The construction is already in flight: grade 4's
  certification of ranges is the comparable construction. The decision
  is moot.
- **dag-rule.** Legacy only: the DAG is now built by builders that call
  `guard.py`.

**So no construction is decided.** Inspection, the status quo, stands
for every decidable kind. Each comparison above needs two inputs first:
u_k, and a sourced remaining count of artefacts per class. That is an
A2 exit, so no ask is built yet. The stakes of these kinds are small: at
the medians, together under 20 minutes of expected defect cost per
content artefact and under 3 minutes per theory note. They are measured
after M8b, which may show larger stakes in the high-rate content kinds.

**The partly decidable kinds (M8b, `python3
docs/theory/92-measurements/m8b.py` at 0ad7d53e; one part per finding,
with reasons, in `m8b-split.csv`).** Each kind's defects are split into
the part a function could have refused and the part that needs
judgment. The function parts, with c_k = median / (1 − 0.65) for
content, the exact Poisson 95% interval of the rate per content series
(5 series), and the comparable construction's C_k:

| Function part of | Count | Rate per content artefact | c_k (min) | C_k | N*_k |
|---|---|---|---|---|---|
| choice-untraced | 35 | 4.9 – 9.7 | 6.3 | 21 h (procedure-p) | 21 – 41 |
| step-omitted | 18 | 2.1 – 5.7 | 3.1 | 21 h (procedure-p) | 71 – 188 |
| unsourced | 2 (1 content) | 0.01 – 1.1 | 44 | 0.2 h (game-constants) | 0.2 – 54 |
| two-versions (banners) | 2 | 0.05 – 1.4 | 21 | 0.1 h (decide.py) | 0.2 – 5.9 |
| step-not-taken | 14 | — | 2.3 | none has passed | — |
| production-unsound | 11 | — | 6.3 | none has passed | — |

The remaining content stages are 10 (`pipeline.py status` at 0ad7d53e:
grade 4's certify, record, check-translate, interfaces, gates, durations
and dag; Book I's translate, interfaces and dag).

- **choice-untraced and step-omitted.** N* is above 10 at both ends of
  the interval, and adding u_k ≥ 0 only raises it. So, by the rule
  below, a new construction is not built for them on the remaining
  work. Inspection stands. This holds only as far as procedure-p's 21
  hours stands for what such a construction would cost. A builder who
  can show a cheaper one reopens the comparison with that C_k.
- **unsourced and two-versions.** Their intervals straddle the cut,
  and u_k is unmeasured. That is an A2 exit, as for the decidable kinds
  above.
- **step-not-taken and production-unsound.** No comparable
  construction has passed, so there is no C_k. That is an A2 exit.

The judgment parts stay with review, and C9 governs how their fixes
are made. If subjects are added, the remaining work grows and the
comparison reopens (review 3).

**Application.** When M8 reports, build a construction for each
decidable kind whose C_k ≤ c_k E[F_k] holds at both ends of E[F_k]'s
interval. Never build one for a kind where C_k > c_k E[F_k] at both ends.
Re-evaluate at each new occurrence, with E[F_k] updated. A kind whose
interval straddles the cut is not decided by its expectation: what
policy maximises I1 when F_k is uncertain is a well-defined question,
and it goes to the researchers as an ask built from this section
(rule 2). Judgment-only kinds stay with review, and C9 governs how their
fixes are made.

## 3. Residual

M5's kinds are judgments, and its introducing commit is M1's
approximation. The I3 model does not reproduce the record's round
counts at the operating point (§1), so the cut is recomputed from M7's
measured values, not read from the table above. F1 waits on other-thread
fixes that do not exist yet.
