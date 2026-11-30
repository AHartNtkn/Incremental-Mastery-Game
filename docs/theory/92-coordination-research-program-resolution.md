# 92. Research program: how content work is coordinated

**Status:** program index (Claude, 2026-11-30); open. Governs: the program of questions on coordinating content work across Claude threads: its decisions, their order, the inputs the asks cite (objective, measured record, model class), and each ask's status. Update the status table (§5) whenever an ask is sent, answered or applied.

2026-11-30. Claude, as the program's orchestrator. Procedure only.
Opened from Anthony's messages of 2026-11-30 00:25 to 00:35 UTC
([his words](../vision/anthony-in-his-own-words.md#how-the-work-is-coordinated)):
the workflow is mostly post-hoc checks and permission sequences, it is
inefficient, and correcting it failure by failure will never settle "a
design that we should actually believe in". The design is to be settled
by research: every decision or ambiguity a well-defined question can clear
up goes to the outside researchers as an open-problem note, built by
[`research-asks.md`](../research-asks.md) A1–A9, and the answers are
applied by their outcome tables.

This note is not a design. It is the index of the program: the decisions
the design rests on, the inputs every ask will cite, the order in which
the asks can be built, and their status. Nothing here changes the
workflow. Until an ask's answer is applied, the status quo of that
decision runs (A6's no-decision row).

## 1. How the program runs

1. **Decompose.** §3 lists the decisions a coordination design rests on.
   Each is a pending decision in the sense of A1: it has a landing place,
   options and a status quo.
2. **Inputs first.** An ask can be built only when every input it uses
   has a source (A2). The shared inputs are in §2. An input that is a
   measurement is measured and recorded here, by Claude (a measurement is
   not a design choice). An input that is a choice between options is
   itself a decision of §3.
3. **Derive before asking.** For each decision, Claude evaluates the
   options first (A4). If the derivation separates them, the decision is
   taken by a Claude research note and no ask is sent. Only the comparisons
   left unseparated become unknowns and questions.
4. **Build, review, send.** Each ask is built with `procedure/ask.py`.
   Its draft (`docs/ask-drafts/<slug>.json`) is committed and read by an
   independent thread before `ask.py send`, because sending freezes it.
5. **Apply and follow up.** An answer is located in its outcome table and
   applied (A9). A partial answer lands in the no-decision row, and the
   rest of the question goes out again as a follow-up note, recorded
   in §5.

## 2. Shared inputs

### 2.1 The objective (I1)

<a id="objective"></a>
From Anthony's statement of what the process is for (his words of
2026-11-30, cited above) and the binding standard of done (CLAUDE.md rule
3, decision 2026-11-25 "Done means the governing procedure produced the
work"):

> **I1.** Maximise the rate at which correct work is accepted: the
> expected number of artefacts accepted as done that are correct on their
> governing questions, per unit of agent time spent producing, reviewing,
> fixing and waiting. An artefact accepted with a defect counts zero, and
> the time later spent finding and redoing it, and the work built on it,
> counts as time spent.

The reading that an accepted defect counts zero is the conservative one:
rule 3 does not count it as done work. It leaves one quantity open, the
time an accepted defect costs later (I4 below). Every ask of this program
cites I1 as its objective row.

### 2.2 The measured record (I2)

<a id="measured-record"></a>
Measured on main at `ac099fd` (full history, 887 commits) from commit
timestamps and the review files. Rounds count review files; a finding is
a labelled finding in a review file (`F1`, `R3-1`, `AB1` and the like).

**Output.** Six days after the restart under procedure P (2026-11-24),
no item of either subject is compiled and no DAG is built
(`docs/status.md`: grade 4 is current through `types`, with `certify`
not run; Book I is current through `check`, with `types` stale and
`translate` without a tool).

**Theory notes 75–91 under "fail on any finding, re-review the whole
note".** For the 12 notes that reached a pass:

| Note | Rounds to the first pass | Findings in round 1 |
|---|---|---|
| 75 | 2 | 8 |
| 77 | 6 | 7 |
| 78 | 6 | 7 |
| 79 | 9 | 5 |
| 80 | 3 | 4 |
| 81 | 2 | 3 |
| 82 | 3 | 7 |
| 85 | 5 | 6 |
| 86 | 4 | 7 |
| 87 | 2 | 10 |
| 88 | 4 | 6 |
| 90 | 2 | 1 |

Mean rounds to the first pass 4.0; mean round-1 findings 5.9. Findings per
round fall but level off above zero: note 79 reported 2 findings in each
of rounds 3 to 7, and note 85 reported 6, 7, 5, 6 in rounds 1 to 4. Notes 79 and 88 failed again after a pass (79 review 10; 88 reviews 6, 9
and 11), each on text added after the pass, so the record does not yet
show whether defects survive a passing round (M3). Each round took 1 to 7
minutes of review and 0 to 5 minutes of fixing (notes 77, 78, 79, 85 and
86, commit to commit).

**Trace reviews.** Grade 4: 21 rounds from 2026-11-25 20:55 to
2026-11-26 00:57 (about 4 hours, about 11 minutes a round), then
translation reviews 22 to 24 over the next 8 hours. Book I: 16 rounds from
2026-11-26 02:18 to 22:31 (about 20 hours, 25 to 90 minutes a round).
Rounds 1 to 14 of Book I failed, mostly on findings outside the review's
question; once the review answered only its declared question (decision
2026-11-26 "A review answers its declared question"), rounds 15 and 16
converged.

**Tool reviews.** 68 commits touch tool reviews. `book1-translate` has
failed 3 of 3 (2026-11-27 00:50, 2026-11-29 23:21 and 23:40).

**Stalls.** Grade 4's `certify` stage enumerates 108 families in one run
of about 2.5 hours and keeps nothing between runs. Two runs (2026-11-26
and 2026-11-27) were cut off, by a 2-hour job limit and by a stopped
container, and lost all progress. While a stage runs, `pipeline.py run`
refuses the run if any other file in the tree changes, so the thread that
owns grade 4's tools could not change its own inputs. Its outputs were
still not recorded on 2026-11-30.

**Permissions.** 185 entries in `docs/decisions.md`, 81 with a
**Licenses:** line (written so a kernel file could change); 61 kernel
files; 16 tools in `procedure/owners.json`, each changeable by one named
thread.

### 2.3 The review model class (I3)

<a id="review-model"></a>
The asks about review need a model of what a review round does. This is
the smallest model that can express the record of §2.2. It is the model
the asks quantify over, with its parameters restricted to the values the
record allows:

- An artefact enters review with D₀ defects on its declared question (a
  defect is a part the governing documents make wrong, shown by
  measurement: workflow-correction.md W1, note 87 R1).
- In each round of review of the whole artefact, each present defect is
  reported independently with probability d, and N findings that are not
  defects are reported, N independent of the defects with mean λ. The
  author cannot tell the two kinds apart without measuring (W1).
- Fixing a reported item removes it if it is a defect, and introduces a
  new defect with probability ι, whatever the item was.
- A review round of the whole artefact takes time t_r, fixing one item
  t_f, producing the artefact t_p.

The record does not separate λ from ι. A tail of about two findings per
round (note 79, note 85) is what a reviewer that reports about two
non-defects a round produces (λ ≈ 2, ι small), and also what fixes that
keep introducing defects produce (λ ≈ 0, ι large). The first calls for
stopping early, the second for continuing. §4 shows that the options of
the first decision are not separated across that range, so the
measurement M1 that separates λ from ι comes first.

### 2.4 Open inputs (measurements)

| Id | Input | Why it is needed | How it is measured | Status |
|---|---|---|---|---|
| M1 | For each finding in the stored theory, trace and tool reviews: was it a defect (W1, note 87 R1), and was the defect present at the first review or introduced by a fix | Separates λ, d and ι (I3); without it no review ask has a finite answer at the operating point. Also attributes each defect to the commit that introduced it and whether that commit's author built the tool (C4) | Read each finding against the reviewed revision and the fix commit; one row per finding | To commission |
| M2 | t_p, t_r and t_f for each artefact kind (theory note, trace bank, tool change) | The time terms of I1 | Session event times of the producing and reviewing threads, and commit times | Theory-note t_r and t_f measured above; t_p and the other kinds open |
| M3 | I4: the time an accepted defect costs later, and how often a later stage finds one | The value of a defect against review time in I1 | Defects found after a pass (79 review 10; 88 reviews 6, 9, 11; others in later reviews and logs), traced to the time spent redoing the artefact and the work built on it | To commission |
| M4 | How often two threads changed the same file in the same hour, and how long work waited on another tool's builder | The inputs of C4 | `git log` per file; thread messages asking a builder for a change, and the time to the change | Measured at ce0885c7: [`92-measurements/m4-waits.json`](92-measurements/m4-waits.json), summary printed by `python3 docs/theory/92-measurements/m4.py` |

## 3. The decisions

Each decision is stated as A1 asks: what is decided, where it lands, the
options and the status quo. "Route" says whether it is expected to need
an ask or to be settled by Claude's derivation; the construction decides
in the end (A4).

**C1. When a review stops.** Lands in `docs/workflow-correction.md` W8,
`procedure/pipeline.py` (`review`, `review-tool`), decision 2026-11-26 "A
review answers its declared question". Options: re-review the whole
artefact until a round reports nothing (status quo); at most K rounds of
the whole artefact, then accept after the last fixes, for K = 1, 2, 3, …;
rules that stop on the observed history of findings. Route: ask, after
M1, M2, M3. Depends on I1, I3.

**C2. What gets reviewed.** Lands in CLAUDE.md rule 3 and the reviews of
each `pipeline.json`. Options: every artefact reviewed in full (status
quo); every artefact's mechanical checks plus an independent review of a
random sample, with the sampling rate moved by the defects found (an
acceptance-sampling switching rule); review only where a mechanical check
cannot decide. Depends on C1 and on the reading of rule 3 (whether
"checked against the governing documents" is met by a sampled review),
which Claude settles from the decision's text before the ask (CLAUDE.md
"How to settle an open question" step 2). Route: ask.

**C3. Construction against inspection.** When a kind of defect recurs,
is it removed by building a constructor, template or generator that
cannot produce it (cost paid once), or by reviewing for it (cost paid
every time)? Lands in `docs/workflow-correction.md` W5 and W6 and note
56. Options: inspect until a defect has recurred n times, then construct,
for n = 1, 2, …; construct before first production; never construct
(status quo in practice: most effort went to review, §2.2). Depends on
M1 (recurrence by kind), M2. Route: ask.

**C4. Who may change a tool.** Lands in `procedure/owners.json`,
`docs/workflow-correction.md` W8. Options: one builder thread per tool,
others ask it (status quo); any thread changes any tool and conflicts are
merged; a short lease per change. Depends on M4, and on M1's attribution of each
defect to the change that introduced it (a builder's change or another
thread's), which is the quality term of I1 for this decision. Route: ask (a
waiting time against a conflict and defect cost), unless M4 and M1
separate the options.

**C5. What one thread holds.** Which work shares one context and which is
split across threads, and what a hand-off carries. Lands in the
coordinator's briefs and CLAUDE.md "When briefing a thread". Options: one
thread per tool and per subject (status quo); one thread per coupled
chain of stages; split only for independent reading. Depends on M4 and on
a measure of coupling between stages. Route: ask, after C4.

**C6. How a long stage runs.** Lands in `procedure/pipeline.py run` and
each unit-by-unit stage tool. Options: one run of all units, refused if
anything else changes in the tree (status quo); units kept as they finish,
stamped with the stage's input hash, and a rerun skips finished units;
the same, with other files free to change during the run (the ledger
records the inputs as read at the start). Route: expected to be settled
by Claude's derivation (A4 second exit: the expected lost work under a
session-stop hazard is lower for kept units at any hazard above zero, and
other work no longer waits), which a Claude note records. Answers
Anthony's "a way to set it up so the session length doesn't matter".

**C7. What a change to a tool or rule must carry.** Lands in
`procedure/kernel.json`, `pipeline.py bless`, `verify.py` `check_kernel`,
CLAUDE.md rules 12–14. Options: a new `decisions.md` entry and a blessing
per change (status quo); the commit message names the rule and the tool's
tests pass; the former only for changes that alter a rule's text. Depends
on C1 (the same trade of checking time against escaped defects) and M3.
Route: ask, after C1.

**C8. Where an open question goes.** Decided by Anthony on 2026-11-30
(decision 2026-11-30 "A question a well-defined question can settle goes
to the researchers"): a decision or ambiguity that a well-defined
question can clear goes to the outside researchers as an open-problem
note, not to Anthony and not to improvisation.

## 4. What is already derived for C1

On the model of §2.3, the policies "at most K rounds" were evaluated
exactly (a Markov chain on the defect count) at points matching the
theory-note record (round-1 findings d·E[D₀] + λ = 5.6), with t_p = 3t_r
and t_f = 0.2t_r as a placeholder for M2. The rate of I1 (correct
acceptances per unit time, with an accepted defect counting zero and no
later cost yet, M3) is, for K = 1, 2, 3, 5 and ∞:

| λ | d | ι | K = 1 | 2 | 3 | 5 | ∞ (status quo) |
|---|---|---|---|---|---|---|---|
| 0 | 0.9 | 0 | 0.105 | 0.151 | 0.144 | 0.144 | 0.144 |
| 0 | 0.9 | 0.5 | 0.006 | 0.023 | 0.043 | 0.071 | 0.082 |
| 2 | 0.9 | 0 | 0.131 | 0.146 | 0.126 | 0.100 | 0.062 |
| 2 | 0.6 | 0 | 0.018 | 0.056 | 0.081 | 0.084 | 0.052 |
| 3 | 0.6 | 0.2 | 0.011 | 0.018 | 0.021 | 0.021 | 0.007 |
| 1 | 0.9 | 0.5 | 0.007 | 0.014 | 0.020 | 0.027 | 0.035 |

The best K moves from 2 to ∞ across points the record allows, and the
status quo is best at some and worst at others. So C1 is not separated by
derivation on the record as it stands (A4's third exit), and the ask can
be built once M1 to M3 give the operating point.

## 5. Status

| Decision | Inputs | Ask | Status |
|---|---|---|---|
| C1 when a review stops | I1, I3, M1, M2, M3 | — | Unseparated on the record (§4); waiting on M1–M3 |
| C2 what gets reviewed | C1, rule 3 reading | — | After C1 |
| C3 construction against inspection | M1, M2 | — | Waiting on M1, M2 |
| C4 who may change a tool | M4, M1 | — | M4 measured (waits on builders and same-file changes). A4 also needs the defect rate of changes by a tool's builder against changes by other threads, added to M1; then A4 |
| C5 what one thread holds | C4, M4 | — | After C4 |
| C6 how a long stage runs | I1, I2 | none (separated) | Decided by [note 93](93-long-stage-runs-resolution.md); implementation with the pipeline builder |
| C7 what a change must carry | C1, M3 | — | After C1 |
| C8 where an open question goes | — | — | Decided 2026-11-30 |
