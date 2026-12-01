# 93. How a long stage runs: kept units and no tree lock

> **Withdrawn 2026-12-01** by decision "Process has to earn its place" (docs/decisions.md). The process this note designs or tunes is removed; kept as history only. Do not apply it or continue its rounds.

**Status:** research (Claude, 2026-11-30); rule, decided by derivation (research-asks.md A4, second exit), so no ask is sent. Settles decision C6 of [note 92](92-coordination-research-program-resolution.md). Implementation is handed to the pipeline tool's builder (`procedure/owners.json`, the status quo of note 92 C4). Governs: `procedure/pipeline.py run` and every unit-by-unit stage tool.

> **Amended by [note 115](115-staleness-without-byte-checks-resolution.md)** (decision 2026-12-01 "No byte-for-byte checks"). The ledger no longer records hashes of inputs and outputs, and `verify.py --full` is removed: a stage is current while git reports no change to its inputs since the run's commit by what affects results (note 115 R4), and a unit is kept by the same test (R3). The kept-units design stands.

2026-11-30. Claude's research. Procedure only. From Anthony's question
of 2026-11-30 00:25 UTC: "there was a way to set it up so the session
length doesn't matter"
([his words](../vision/anthony-in-his-own-words.md#how-the-work-is-coordinated)).

## 1. The decision (A1)

**What is decided.** How a stage that takes longer than a session can be
relied on to last runs.

**Lands in.** `procedure/pipeline.py` (`run`), `procedure/verify.py`
(`stage_state`), and each stage tool that works unit by unit (grade 4's
`tools/certify.py` over 108 families is the case on main).

**Options.**

- **S0 (status quo).** One run computes every unit and writes the outputs
  at the end of each unit, but a rerun recomputes every unit. While the
  run lasts, a change to any file the stage does not own makes `run`
  refuse to record it, so no other work may change the subject's tree.
- **S1.** As S0, but each unit's output is stamped with a digest of the
  stage's declared inputs as they were when the run started, and a rerun
  skips every unit whose stamp matches.
- **S2.** As S1, and `run` records the inputs' hashes as read at the start
  of the run, lists any other change in the tree during the run without
  refusing it, and leaves the stage stale if an input changed during the
  run.

## 2. Inputs (A2)

| Input | Value | Source |
|---|---|---|
| Objective | I1: correct accepted work per unit of agent time, waiting included | note 92 §2.1 |
| Stage length | grade 4 `certify`: about 2.5 hours for 108 families | note 92 §2.2 |
| Session limits | a background job ends at 2 hours; a container stops when its thread is idle | note 92 §2.2 (the two cut-off runs) |
| Provenance | the ledger records, for the last run, the hash of every input and output; a stage is current only when both match | decision 2026-11-26 "Tools are the only write path (note 66)"; `procedure/verify.py` `stage_state` |
| Determinism | a unit's output depends only on the stage's declared inputs | the same decision (a stage's declared inputs are what it reads); `verify.py --full` rebuilds from them |

## 3. Derivation (A4)

**Time to finish.** Let a run of total length T be cut off at random
times with rate h > 0 (a stopped container), and in addition never last
longer than L (a job limit). Under S0 every cut-off loses the whole run.
With L < T it never finishes: the grade 4 case, T ≈ 2.5 h and L = 2 h.
Without a hard limit, the expected time to finish is (e^{hT} − 1)/h.
Under S1 and S2 a cut-off loses only the unit in progress. With n equal
units of length T/n, the expected time is n(e^{hT/n} − 1)/h, which is
less than S0's for every n > 1 and h > 0 (the function x ↦ (e^{x} − 1)/x
increases). With only a hard limit L at least as long as one unit, the
stage finishes in at most ⌈T/L⌉ + 1 runs. So S1 and S2 strictly dominate S0 on
time whenever runs can be cut off, which the record shows they are, and
they tie with S0 when nothing is ever cut off.

**Correctness.** A unit kept by S1 is the output the same tool computes
from the same declared inputs (the stamp is their digest), so by the
determinism input it equals what a full rerun would compute. The ledger's
record is unchanged in meaning: it still binds the stage's outputs to its
inputs' hashes. If a tool reads a file it does not declare, a kept unit
can be stale; that is the same defect S0 already has for any stage, and
`verify.py --full` finds it in both. A declared input changed while the
run reads it, even one put back before the run ends, would let a unit be
stamped with the start digest but computed from the changed file. The
run therefore passes each input's start stat (mtime, ctime, size, inode),
and that of every directory a glob input scans (so a file added and
removed there counts; a directory that also receives the stage's outputs
is left out, and there only the matched set is compared), with the
digest, and the helper stamps a unit only while every input
still has its start stat: a unit computed after a change began is
written unstamped and recomputed by the next run, whether this run
finishes or is cut off, while the digest stays a function of the inputs,
so repeated cut-off runs keep their progress. At the end of a finished
run, an input whose hash or stat differs leaves the stage stale and its
ledger entry marks that input so it never matches (pipeline reviews 18
and 19).

**Waiting.** Under S0 every thread that would change a file of the
subject's tree waits for the whole run, about T, and the grade 4 thread
could not change its own inputs for that time (note 92 §2.2). Under S2
nothing waits. S2's record stays correct: the inputs are hashed before
the commands run, so if one changes during the run the recorded hash
differs from the current one and the stage shows stale, which is the
truthful state. An output changed by another hand during the run is
still caught: the editor guard refuses the edit, and `verify.py` reports
any output that differs from the ledger. The refusal S0 adds protects
nothing these do not.

**Verdict.** S2 is at least as good as S0 and S1 on every term of I1,
and strictly better whenever a run can be cut off or another thread has
work in the tree. The options are separated, so no ask is sent (A4,
second exit).

## 4. Rule

> **Superseded** by [decisions.md, "2026-12-01. A unit is kept while everything its computation used is unchanged (note 114)"](../decisions.md#2026-12-01-a-unit-is-kept-while-everything-its-computation-used-is-unchanged-note-114) (2026-12-01): R2 is replaced by note 114 R2 (a unit is kept while its recorded trace holds, not while one digest of every declared input holds). R1 stands, with note 114 R1's fresh bytecode cache added.

**R1.** `pipeline.py run` hashes a stage's declared inputs before its
commands run, records those hashes, passes their digest to the commands
as `PIPELINE_INPUTS_DIGEST`, lists (and does not refuse or undo) changes
to files the stage does not own, and says when an input changed during
the run (by hash or by stat, so a change put back before the end counts),
which leaves the stage stale. It also passes each input's start stat.

**R2.** A stage tool that works unit by unit writes each unit's output
atomically with the digest it was given, stamped only while every input
still has its start stat, and skips a unit whose output
carries the current digest. Run outside the pipeline (no digest), it
skips nothing and stamps nothing, so a scratch run never passes for a
pipeline run. A shared helper, `procedure/resume.py`, does both.

## 5. How it is applied

The pipeline tool's builder (`procedure/owners.json`) implements R1 and
the helper of R2, with tests: a cut-off unit-by-unit run resumes and
recomputes only the missing units; a changed input recomputes all; an
input changed during a run leaves the stage stale; other changes are
listed and the run is recorded. A worked implementation of both, with
those tests passing, is in the project folder at
`patches/note92-workflow-wip.patch` (`procedure/pipeline.py`,
`procedure/resume.py`, `procedure/tests/test_pipeline.py`; the rest of
that patch is withdrawn and not part of this rule). Grade 4's builder
then wraps `tools/certify.py`'s family loop with the helper. Until both
land, S0 runs.

## 6. Residual

A tool that reads an undeclared file can keep a stale unit; `verify.py
--full` (a clean rebuild) shows it, as it does for any stage today.
