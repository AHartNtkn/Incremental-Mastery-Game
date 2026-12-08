# 66. Tools as the only write path: making the right work easy and the wrong work hard

> **Withdrawn in part 2026-12-01** (decision "Process has to earn its place"): the ledger, edit guard,
> kernel list and licensing, commit and push gates, verifier and tool reviews are removed. What stays:
> derived files are written by the script that derives them, run through `procedure/pipeline.py run`.

**Status:** resolution (Claude, 2026-11-26). Carried into
the decisions log (removed 2026-12-08; see git history)` (removed 2026-12-08; see git history) ("Tools are the only write path"),
rules 12 and 13 of [`CLAUDE.md`](../../CLAUDE.md),
[`procedure/pipeline.py`](../../procedure/pipeline.py),
`procedure/verify.py`,
`procedure/kernel.json`,
[`procedure/hooks/protect.py`](../../procedure/hooks/protect.py),
`procedure/ask.py` and each subject's
`procedure/pipeline.json`.

> **Amended by note 115** (decision 2026-12-01 "No byte-for-byte checks"). Where this note records hashes of inputs and outputs, reproduction byte for byte, `verify.py --full` or adoption by rebuild, those are gone: staleness and reuse are decided by git's record of what changed and the form that affects results, and nothing rebuilds a stage to compare it with what is stored. The tools-as-write-path rules stand.

**The question.** The project lead, 2026-11-26, offered as advice and explicitly not
as a ruling: a good design should at once make doing the right thing easy
and doing the wrong thing hard. A unit test, done well, does the second
and never the first. He suspected that rule 12 ("construct, don't check",
[note 56](56-correct-by-construction.md)) did neither, but was
not sure. Which mechanisms in other fields have had both effects at once,
and how do they carry over here? One proposal he named: a tool for each
thing that must be done, shaped so the wrong result is hard or impossible
to produce and using the tool is the easy path, with the tools mandated.

This note checks the suspicion against the repository, looks at the
precedents, derives a design, and says what the design cannot do.

## 1. Audit: what rule 12 changed, and how work is produced now

Measured at `98fcf74` (main, 2026-11-26 13:48 UTC).

**What the rule 12 commit was.** Commit `93cb0d5` added 717 lines: note 56
(263), a decisions entry (50), the CLAUDE.md rule (33), the item compiler
`interfaces/src/engine/compile.ts` (216) and its test (108). The commit
before it, `58801f8`, moved the split, anchor-order, joint-selection and
support computations out of `check.py` into `procedure/construct.py`, and
made both subjects' tools call them. That move is a real construction. The
step builders that make each trace step by running its production
(grade 4 `tools/teacher.py`, Book I `tools/trace.py`) are also real
constructions, and both existed before rule 12.

**What is produced by tools.**
- The grade 4 bank, `split.json`, `anchors.json` and `families.json` are
  reproduced byte for byte by running `tools/build.py` then
  `tools/split_anchor.py` (checked for this note).
- The Book I bank is reproduced byte for byte by `tools/solve.py`, in about
  two minutes (checked for this note).

So worked solutions and the split are already made by tools and not by
hand-editing. That part of the suspicion is wrong.

**What is not.**
- **The compiler is unused.** `compileItem` is called only by its own test.
  No grade 4 item exists. Book I's 18 interface modules
  (`interfaces/src/euclid/skills/`) are hand-written and gated, as before.
- **Nothing says which tool to run, or in what order.** The order lived in
  docstrings ("after build.py"), and some tools run only from one folder
  ("Run from content/grade4/procedure"). Each independent review rebuilt
  the outputs by hand in a clean export to see whether they were what the
  tools make (review 24 lists the commands it ran).
- **A stale derived file is on main.** `translation_types.json` at
  `98fcf74` is not what `tools/translate.py` makes from the committed bank:
  context counts differ (22 stored, 20 made, and others). No check compares
  them. `check.py --stage translate` fails on main for other reasons, so it
  would not have shown this either. Nothing stops a hand edit of any derived
  file, and nothing reports one.
- **The kernel moves with the content.** Of the 59 commits since rule 12, 14
  changed a subject's `productions.py` (the inference rules, and the
  checkers that act as each family's oracle), and 17 changed subject tools.
  `check.py` changed once (`a5182b8`, a relaxation for note 61 F2). It came
  with a decisions entry, as rule 12 asks. Nothing would have noticed if it
  had not.
- **Research asks are hand-written Markdown with a structure check.**
  `check_ask.py` confirms the headings and table shapes of a note written
  by hand. A1–A9 are prose. No ask has been written since.

**Verdict.** The project lead's suspicion is mostly right about rule 12 itself.
Rule 12 is a statement about checks, plus one new constructor that nothing
uses. Its distinctive clause ("changing a constructor or check needs a
the decisions log (removed 2026-12-08; see git history) entry") is a norm that nothing enforces. At the point of
work it made nothing easier: no tool shows the next step. It made nothing
harder: a hand edit or a stale derived file goes unnoticed, as main shows.
The constructions that do exist (step builders, `construct.py`) came from
other commits, and they show the approach works where it is applied.

## 2. Precedents: one object that both guides and blocks

In each of these, the same physical or logical object shows the correct
sequence and makes the wrong one impossible or conspicuous. Where the two
jobs are split between separate objects, only one of them gets done.

| Mechanism | Makes the right thing easy | Makes the wrong thing hard | Carried over as |
|---|---|---|---|
| **Railway interlocking lever frame** (Saxby, 1856; made mandatory on British passenger lines by the Regulation of Railways Act 1889 after Armagh) | The levers are laid out in working order, and pulling them in sequence sets the route | Mechanical locking makes it physically impossible to pull a conflicting lever, or to clear a signal before its points are set | `pipeline.py`: stages in declared order, `status` shows the next lever, a stage reruns its stale predecessors first |
| **Machining jig** | The part goes in only one way and the tool is guided to the right place | A wrong position is not reachable | Each stage's tool is the only thing that writes its outputs. The edit guard refuses a hand edit |
| **Poka-yoke** (Shingo): control type, as opposed to warning type | The fixture is the work method | The process stops on a wrong part. Shingo preferred control to warning because a warning can be ignored | The run refuses when a tool writes outside its declared outputs, and the guard refuses an edit at the moment it is tried |
| **Pin Index Safety System** (medical gas cylinders; diameter-index connectors) | The right regulator fits | A wrong gas cannot be connected | The edit guard: a derived file accepts no connection except its stage |
| **LCF** (Milner 1972; Gordon, Milner & Wadsworth 1979) and the **de Bruijn criterion** | Tactics are free and powerful | Theorems are an abstract type made only by the kernel's rules. A small, independent checker can recheck any proof | Step builders and `construct.py` are the kernel. `verify.py` is the small checker, independent of the subject tools |
| **Double-entry bookkeeping** (Pacioli 1494) | Each transaction is written by one routine | It is written twice, so an entry made without its counterpart shows in the trial balance | The ledger records each stage's inputs and outputs. A file changed outside a stage does not balance |
| **Hermetic and reproducible builds** (Make; Bazel's declared inputs and outputs; Debian Reproducible Builds) | One command builds anything from its sources | Undeclared writes fail, and anyone can rebuild and compare | `run` refuses undeclared writes. `verify.py --full` rebuilds in a clean export and compares, which reviewers did by hand |
| **Two-person rule; change control** (separation of duties) | Routine work needs no sign-off | Changing the control system itself takes a second, recorded act | Kernel blessing: a procedure file's hash is accepted only with a decisions entry added in that commit. HEAD's verifier judges the change |

Two near-misses show why both jobs have to sit in the same object.
- **Checklists** (aviation; Gawande 2009) guide but do not block. A1–A9 as
  prose and CLAUDE.md's order of work are checklists of this kind.
- **Unit tests** block but do not guide (the project lead's point). `check.py`, the
  gates and `check_ask.py` are tests of this kind.

Rule 12 tried to fix the second by building more constructors. It did not
connect them into one path that a worker is walked along and cannot step
off.

## 3. The design

**One write path per derived artefact.** Each subject declares its
pipeline in `content/<subject>/procedure/pipeline.json`. A stage lists:
- the commands that make it, run from the subject's procedure folder;
- the files it reads;
- the files it alone writes;
- the governing text.

A stage with no tool yet is still declared, with its outputs, so its
outputs are protected before the tool exists. Gates such as `check.py` are
stages with no outputs, so they sit in the order too.

`python3 procedure/pipeline.py`:
- **`status`** prints the order of work, each stage's state, the reviews,
  and the next command with the text to read first. This is the lever
  frame.
- **`run`** runs a stage, rerunning stale stages before it. It refuses a
  run that wrote outside the stage's outputs. It records every input and
  output hash in `ledger.json`.
- **`adopt`** records outputs that already exist, but only when a clean
  rebuild reproduces them byte for byte.
- **`review`** binds a reviewer's verdict to the exact output hashes. When
  the outputs change, the pass no longer covers them.
- **`bless`** records a kernel change (§4).

**The guard at the moment of the wrong act.** `procedure/hooks/protect.py`
is a Claude Code PreToolUse hook, configured in `.claude/settings.json`,
so it binds every session working in the repository. It does three
things:
- It refuses an editor-tool edit to any declared output, to the ledger or
  to `kernel.json`. The message names the stage that owns the file and the
  inputs where a change belongs.
- It refuses creating a research ask other than through `ask.py`.
- On `git commit`, it runs HEAD's `verify.py --commit` and refuses the
  commit on any error.

**The small checker.** `procedure/verify.py` (about 270 lines, standard
library only) knows the pipeline declarations, the ledgers, the kernel and
git. It implements no rule of procedure P, so it cannot drift from one.

Errors:
- an output that differs from its stage's last run;
- a kernel file whose current hash was not blessed;
- a blessing that does not resolve;
- at commit, a procedure-class change blessed by a decision that was
  already in HEAD.

Warnings:
- a stale stage;
- a stage never run through the pipeline;
- a review that does not cover the current outputs.

`--full` rebuilds every recorded reproducible stage in a clean export and
compares. `pipeline.py` imports `verify.py`'s definition of what a stage
owns, so the maker and the checker share one implementation (note 56 §1,
defect 1).

**Per artefact kind:**

| Artefact | Who writes it | How it is guided | How the wrong result is blocked |
|---|---|---|---|
| Domain sample (sources, items, family declarations) | The author, from sources: a chosen input | `status` names it as stage 1 with note 39 | Judgment (domain review). It is a chosen input, and the guard does not block it |
| Worked solutions (bank) | Stage `trace`: the step builders | `run <s> trace` | An answer-only step cannot be built (LCF-style). Hand edits are refused by the guard and reported by verify. `check.py` replays every step |
| Split and anchors | Stage `trace` (grade 4) or `split-anchor` (Book I): `construct.split` and `anchor_order` | Next lever after `trace` | As above, plus verify's reproduction |
| Translation (types, certificates, record) | Stages `types`, `certify`, `record`: the subject's translate tools and `construct.select` | `status` order; the `check-translate` gate | Guard; ledger; check |
| Interfaces | Stage `interfaces`: no tool yet (§6) | `status` shows the gap | Hand-written items are refused now. Book I's legacy modules are frozen |
| DAG | Stage `dag`: no tool yet | — | Guard; `guard.py` now also refuses unless every stage with a tool is current in the ledger |
| Reviews | The independent reviewer: judgment | `review` declarations in the pipeline | A verdict binds to output hashes, and stops covering them once they change |
| Research asks | `procedure/ask.py` (§5) | `next` prints each step's text and the shape of its artefact | Out-of-order steps, unsourced inputs, underived cuts and free text in questions cannot be stored. The not-determined row and the question text are generated, not written |
| Kernel (constructors, checks, gates, productions, pipelines, guard, verifier) | Edited by hand, then blessed | `bless` says what the blessing needs | Verify refuses an unblessed hash. The commit is judged by HEAD's verifier |

## 4. The residual problem: the tools are editable

No mechanism inside the repository can stop an agent with write access
from changing the mechanism. A hook that refused such edits would itself
be editable (note 56 §6). The design does not pretend otherwise. It
limits what has to be trusted and makes changing it a separate, recorded
act.

1. **A small kernel, listed.** `procedure/kernel.json` names the files
   whose edits change what counts as correct, in two classes:
   - procedure: `procedure/*.py`, the hook, its settings, the tests, and
     the compiler and gates;
   - subject: each subject's `productions.py` and `pipeline.json`.

   Everything else is a tactic or a chosen input. Whatever a tactic
   produces is replayed through the kernel. The subject tools (162 KB of
   `solve.py`, for example) need no trust.
2. **Every kernel hash is tied to governing text.** A procedure-class
   change is blessed only with a the decisions log (removed 2026-12-08; see git history) heading added in the same
   commit (rule 12's clause, now enforced). A subject-class change needs a
   decision or a governing file, such as a review or a note.
3. **The verifier before the change judges the change.** The commit hook
   runs `git show HEAD:procedure/verify.py`, not the working copy. To
   weaken the verifier you must first commit the weakening, and that
   commit is judged by the unweakened verifier, which requires the
   blessing. This is the two-key arrangement: the change and its record
   cannot be made in one silent step.
4. **Git is the external, append-only record.**
   `git log -p -- procedure/kernel.json` lists every kernel change with
   its reason. A reviewer reads that list, short by design, instead of
   every tool diff.

What this does not do:
- It does not stop a determined agent from writing a bad decision entry,
  or from writing a file with a shell command and blessing it.
- The editor guard is not a security boundary. A shell write gets past
  it, and the ledger mismatch is caught at commit.
- Hooks bind only Claude Code sessions started after this commit, in this
  repository.

**Amended 2026-11-26 (pipeline review 1, F1–F2).** The last two points were
wrong as stated: thread sessions in this project start outside the
repository, so `.claude/settings.json` never loads and neither the editor
guard nor the commit check ran; five commits on main failed their HEAD's
verifier. The commit check is now a set of git hooks
(`procedure/githooks`, `procedure/hooks/git_gate.py`) that every procedure
tool installs by setting `core.hooksPath`: pre-commit and pre-merge-commit
verify the staged tree with HEAD's verifier, pre-push verifies the pushed
commit with the remote's verifier, which also covers cherry-pick, revert and
rebase. What remains: `--no-verify` skips the hooks; a clone where no
procedure tool has run has none; a pushed range is verified at its tip only;
the editor guard still binds only sessions started in the repository, so
its refusals that verify does not repeat (the grade rows, the counter's
value, a hand-edited status block, which verify only warns about) hold only
there.

What it does: every departure from the declared path becomes a deliberate
act with a written reason, at the moment it is taken. It is no longer an
incidental edit discovered, if at all, by a reviewer. That is the most a
system that edits its own tools can get. The rest is review.

## 5. Research asks: a tool for A1–A7

`procedure/ask.py` keeps a draft in `docs/ask-drafts/<slug>.json` and
accepts the steps only in order. Storing a step drops every later step,
because those were built from the old artefact. Each step's artefact is
parsed against what the construction says it must hold:
- A1's status quo is one of its options.
- A2 stops while any input has no source that resolves to a decisions
  heading or a repository file.
- A3 needs the simplest and the operating-point instances.
- A4's verdict ends the ask at its two exits.
- A5 has exactly one unknown per comparison A4 left unseparated, each with
  a cut derived from the status quo, the free guarantee or a named input.
- A6 takes only which option each side of each cut selects. The
  not-determined row, mapped to the status quo and labelled no-decision,
  is built by the tool.
- A7 is generated from the unknown, the domain, the inputs and the cut.
  The author picks only the answer form and the fallbacks.

`send` takes the number from the theory index, writes the note and its
index row, and runs `check_ask.py` as a reproduction. The guard refuses
any other way of creating an ask. The parts of the construction that
are judgment remain judgment:
- the derivation in A4;
- the completeness of the constraint search;
- whether a source supports its row.

Everything else is made by the tool.

## 6. Not yet built

1. **The interface stage's tool.** A command that compiles every bank
   problem's item from the bank, the translation record and a subject kit
   (`compileItem`), as a pipeline stage. Until then the stage refuses
   hand-written items, and Book I's legacy modules are frozen.
2. **The DAG builder** for each subject. It takes atoms from
   `construct.split` and edges from the compiled routes, and calls
   `guard.require_procedure_p`, which now includes provenance.
3. **Grade 4's translation stages** (`types`, `certify`, `record`) have not
   run through the pipeline. The stored `translation_types.json` is stale
   (§1). The grade 4 thread runs them.
4. **Book I's `anchors.py`** appends anchor families to
   `domain/families.json`, a chosen input it does not own, so the pipeline
   refuses that run. The anchor families should move to their own file.
5. **`extend.py`'s arguments** (the family and type pairs) are not stored,
   so `domain/extend.json` is treated as a chosen input. Store the pairs
   and make extend a stage.
6. **Certificates record their run time**, so they are not byte-reproducible
   and `--full` cannot compare them. Move timings out of the certificate.
7. **`teacher.py` mixes the step builder with the taught methods.** Moving
   the builder into `procedure/` (note 56 §5 item 1) would let the builder
   join the kernel without blessing every method change.
