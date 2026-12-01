# Audit: which workflows have a tool, and which still need one

2026-11-26. Measured at `07b537d` (main). Asked by the coordinator after
Anthony's message of 14:16 UTC: sweep the project for every kind of
artefact the governing procedures produce, say whether a tool is the only
write path for it today ([note 66](theory/66-tools-as-the-only-write-path-resolution.md)),
name who writes it now, and propose one tool per gap, sized so each can go
to its own builder thread. Read-only: no tool, stage or kernel file was
changed to write this.

> **Amended by [note 115](theory/115-staleness-without-byte-checks-resolution.md)** (decision 2026-12-01 "No byte-for-byte checks"). `verify --full` and every byte-for-byte reproduction this audit mentions are removed; read those cells as history.

How to use it. Ownership is assigned in
[`procedure/owners.json`](../procedure/owners.json) by the coordinator
([`workflow-correction.md`](workflow-correction.md) W8). §4 below is the
list to assign from. Each proposed tool names the `owners.json` entry it
fills or adds, its governing documents, what it writes, and when it counts
as done under W3 (the current work goes through it). The open gaps of
[`audit-research-vs-workflow.md`](audit-research-vs-workflow.md) are about
rules not yet enforced; this audit is about write paths, and it cites that
audit where the two meet.

## 1. Method

Read:

- `CLAUDE.md`, note 66, `workflow-correction.md`, `owners.json`,
  `kernel.json`, both subjects' `pipeline.json` and `ledger.json`;
- `procedure/*.py` and the guard;
- `interfaces/scripts/`, `interfaces/src/engine/`, `game/src/core/`,
  `game/src/content/`;
- every directory under `content/`, `docs/`, `sim/`, `prototypes/`;
- `git log` since 2026-11-25, by path and author;
- the project's thread list and the three active build threads' latest
  checklists.

Ran `pipeline.py status` for both subjects and `verify.py` (0 errors, 8
warnings, all "never run through the pipeline" or "no review recorded").

A write path counts as **tool-only** when all three hold:

1. a declared stage writes the file;
2. the guard refuses a hand edit;
3. `verify.py` reports a stored file that differs from the stage's last
   run.

**Partial** means a tool exists but one of the three is missing.
**None** means the file is written by hand or by an undeclared script.

## 2. Inventory

### 2.1 Subject pipelines (procedure P, order of work)

| # | Artefact | Governing | Write path today | Writer now | Gap |
|---|---|---|---|---|---|
| 1 | Grade 4 domain sample (`domain/sources.csv`, `items.csv`, `tools/mapping.py`) | Note 39; `content/grade4/DOMAIN.md` | Chosen input by design (note 66 §3) | 4th-grade thread | None for the sample. `domain/extend.json` is written by `tools/extend.py` from arguments nobody stores, so it is treated as a chosen input (note 66 §6 item 5). |
| 2 | Book I domain sample | Note 39, note 50; `content/euclid-book1/DOMAIN.md` | **None.** `pipeline.json` lists `sources.csv` and `items.csv` as chosen inputs, but `domain/build.py` derives both from `domain/forms.json`. The edition search writes `domain/search/*.tsv`, `hits.csv` and `matches.tsv` from `search/*.py` | Book I thread | Undeclared derived files with no stage: a hand edit of `items.csv` passes the guard and verify. |
| 3 | Traces (bank) | §7.16 rules 1–3, 8–12 | Tool-only, both subjects (stage `trace`) | Grade 4: 4th-grade thread; Book I: Book I thread | Grade 4's `teacher.py` mixes the step builder (kernel-grade) with taught methods (chosen input) (§6 item 7). |
| 4 | Split and anchors | §7.3 steps 3–4; `construct.split`, `anchor_order` | Grade 4: tool-only. Book I: **refused** (the stage would write `domain/families.json`, which it does not own) | Same | Book I's anchor families need a file of their own; `check.py` must read it (§6 item 4). That is a `procedure-p` change, and `procedure-p` has no builder. |
| 5 | Translation types | §7.18 rules 6–9 | Grade 4: tool-only (`types` current). Book I: **no tool** | Grade 4: 4th-grade thread | `book1-translate` is `missing` with no builder. |
| 6 | Parameter certificates | §7.18 rule 12; `content/grade4/TRANSLATE.md` | Grade 4: tool declared, not yet run through the pipeline; declared non-reproducible because certificates record seconds (§6 item 6) | 4th-grade thread | `verify --full` cannot compare them. |
| 7 | Translation record | §7.18 rules 11, 14 | Grade 4: declared, not yet run | 4th-grade thread | Grade 4 thread's next step. |
| 8 | Proof files for certificate cells (`content/grade4/proofs/*.md`) | §7.18 rule 12 | Chosen input (judgment) | 4th-grade thread | None. Their content is a judgment, not a tool output (`audit-research-vs-workflow.md`, "still procedure text only"). |
| 9 | Durations (τ, H per node) | Note 44; decision "Lesson offers, pass rules, the base and standard durations follow notes 41–44" | **None.** `procedure/durations.py` computes them from `procedure/durations.json` (box, speed, tasks), but neither subject has a `durations.json` and no stage runs it. The game reads τ from `dag.json` (game README choice 10) | Nobody | No stage, no declared input, no output file. The DAG builder needs this. |
| 10 | Compiled items | Note 56 §4; §7.16 rules 4–6; note 66 §6 item 1 | **No tool.** `compileItem` exists; no command writes a subject's items | Grade 4 and Book I threads both list "interfaces" as their next step | Owners entry `item-compiler`, `missing`, no builder. Both subject threads plan to build it (§3 O1). |
| 11 | Subject kits (template error models, views) | Resolution of problem 38 §3; `compile.ts` header | None declared. Book I's `interfaces/src/euclid/kit/`, `ui/`, `catalog.ts` are outside every stage (the Book I `interfaces` stage owns only `skills/*`) | Book I thread (legacy, blocked) | A kit is a chosen input. Today it is neither declared as one nor protected. |
| 12 | Gate results (G1–G16, P, G10, G11) | Brainstorm 08 §§2–5; note 15 §7.16 rule 5 | **Partial at best.** `npm run gates` is not a pipeline stage. `scripts/gates.ts` is hard-wired to Book I's legacy modules (`SLICE_ITEMS`) and to `src/euclid/registry.json`. It writes `content/euclid-book1/derived/{routes.json,gates_report.md}`, which no stage declares | Nobody (legacy) | `owners.json` lists `gates` as `built`. By W3 it is not: no compiled item goes through it, and neither pipeline declares a gate stage between `interfaces` and `dag`. |
| 13 | DAG (`content/<s>/dag.json`, schema `mastery-dag/1`) | §7.13; `guard.py`; note 66 §6 item 2 | **No tool** | Both subject threads plan to build it (§3 O2) | Owners entry `dag-builder`, `missing`, no builder. |
| 14 | Book I legacy build (`content/euclid-book1/*.py`, `*_report.md`, `traces.py`, `derived/`; `interfaces/scripts/export_registry.py`, `src/euclid/registry.json`, `src/euclid/skills/*`) | Decision 2026-11-25 "Skills come only from procedure P"; Book I README | Blocked (builders refuse), but only `skills/*` is protected. `npm run registry` still regenerates `registry.json` from the legacy `traces.py` | Nobody | Undeclared files that look derived. Either declare them frozen or remove them under a decision (Book I thread's call, since it owns that build). |
| 15 | Reviews (trace, translation, domain) | §7.16 rule 2; brainstorm 08 §5 | `pipeline.py review` binds a verdict to output hashes. **No review recorded in either ledger**, although grade 4 has 24 review files and Book I 11 trace reviews plus 3 domain reviews. Book I's domain reviews have no declared review | Reviewer threads | Recording is the subject threads' next step. Declaring a `domain-review` is a `pipeline.json` change (subject kernel). |

### 2.2 Project-wide records

| # | Artefact | Governing | Write path today | Writer now | Gap |
|---|---|---|---|---|---|
| 16 | Research asks (`NN-open-problem-*.md`) | `research-asks.md`; note 66 §5 | Tool-only (`ask.py`; the guard refuses other creation) | Any thread, via `ask.py` | `ask.py send` does not write the snapshot to the project folder, though CLAUDE.md says that folder holds the documents as sent to researchers. |
| 17 | Grading an answered ask (`reviews/research-question-quality.md`) and amending the step that let it through | CLAUDE.md rule 11; decision "Research asks are constructed, not checked" | **None** (hand-written rows) | Whoever applies an answer | Nothing ties the grade to the ask or requires the amended step in the same commit. |
| 18 | Theory notes (resolutions, reviews), their numbers and index rows | CLAUDE.md "How to settle an open question" steps 3–4; `docs/theory/README.md` | **None.** Only `ask.py send` reads "Next free number". Resolution notes take numbers by hand | All threads | **A live collision:** the Book I thread's checklist names its new notes "66" and "67", but note 66 is already on main (told that thread at 14:20 UTC). Paired numbers (38, 41–44, 48, 49: open problem plus resolution) are legitimate. Nothing distinguishes them from a collision. |
| 19 | Decisions (`docs/decisions.md`) and the banners on superseded text | CLAUDE.md "Repo conventions" (date, who, why; strike or banner the old text in the same commit) | **None.** `bless` checks only that a heading was added | All threads and Anthony's research commits | Three heading formats are in use (`2026-11-26:`, `2026-11-26.`, `2026-11-26 —`). Entries from research commits name no decider. No check that a superseded text carries a banner pointing at its replacement. |
| 20 | Scheduler and planner certificates (`docs/theory/certificates/*.py`, `*.jl`, `*.txt[.gz]`) | Notes 41, 48, 49; decision "The scheduler is derived" | **None.** Scripts and their outputs are committed together, with no stage or ledger | Anthony's commits (research results; 20 commits to `49-course-bounds.py` since 2026-11-25) | Outputs are not tied to the script run that made them. |
| 21 | Game constants derived from research (`hold-certificate.ts`: 8935 reviews, 24 success bits; `memory.ts`: FSRS constants; `lesson.ts`: P*, scored items; `value.ts`: δ, cells; `review.ts`: limits; `economy.ts`) | Rule 12 (a value the procedure determines is computed, never typed); game README "choices made here"; notes 13, 41–44, 48, 49 | **None.** Typed by hand, with comments citing the derivation | Anthony's commits (`5aa2a1f`); the done "Build the dev prototype" thread | Derived values and labelled stopgaps sit side by side, and nothing separates them. `hold-certificate.ts` restates a certificate's result by hand. |
| 22 | Simulation results (`sim/results/`) | Notes 10, 12–14 | **None** (script outputs committed by hand) | Historical; no active writer | Historical only. Low priority unless a note cites a result as current. |
| 23 | Game content consumption (`game/src/content/load.ts`) | Game README "Content contract" | Hand-written; loads only `content/grade4/dag.json` and `interfaces/src/grade4/index.ts` | No owner | Not a derived artefact. A Book I DAG would not load. Belongs to whoever owns the game (no `owners.json` entry). |
| 24 | `CLAUDE.md` "Status of the work" | CLAUDE.md ("keep this current") | Hand-written | All threads | Already behind main: it says Book I has "trace reviews 1–10 applied; review 11 next", while `b4e27fa` is trace review 11. `pipeline.py status` already holds this. |
| 25 | Tool reviews (W8: a separate thread reviews each tool) | `workflow-correction.md` W8, procedure step 7 | **None.** `owners.json` has `reviewer: null` everywhere, and no command records a tool review against the blessed hashes | — | A review of a tool is not bound to what it reviewed, the way `pipeline.py review` binds a content review. |
| 26 | Files outside every declaration | Note 66 §3; W4 ("a new derived file gets its stage in the same commit") | **None.** `verify.py` sees only declared outputs, the kernel and ledgers | — | Items 2, 11, 12 and 14 were found by hand. Nothing reports a file under `content/`, `interfaces/src/`, `game/content/` or `docs/theory/certificates/` that no stage, chosen-input list or kernel entry claims. |

### 2.3 Not tool gaps

These are judgment, chosen inputs or open questions. A tool would add
nothing here, or would settle a question by invention.

- **Vision, principles, brainstorms** (`docs/vision/`, `docs/principles.md`,
  `docs/brainstorm/`): Anthony's words and exploration.
- **Player-facing text in the game UI.** Governed by the writing-style
  references. Item prompts are compiled and gated (G11), so they are
  covered by items 10 and 12.
- **Content judgments.** Review verdicts, proof files and certificate
  cells, and A4 derivations in an ask stay judgment (note 66 §5;
  `audit-research-vs-workflow.md`).
- **The wonder's capstone problems.** No governing procedure exists. The
  thread "Design the wonder's capstone problems" is blocked on a design
  question. This is a research question, not a tool gap.
- **Placement** (note 43 Q3, optional) and **ungameable pacing** (note 14,
  unposed until a playtest). Both are open, and there is nothing to build.
- **`prototypes/dragging`**: exploration, outside the workflow.

## 3. Who writes what now, and where two threads would overlap

The active threads that write to the repo:

- **4th-grade thread:** "Build the 4th-grade skill DAG". It owns
  `content/grade4/**` and runs the grade 4 stages. It is re-certifying
  through the pipeline now, then review 25. Its checklist then lists
  interfaces, gates and the DAG builder.
- **Book I thread:** "Build teaching interfaces for each skill". Despite
  the title, it is Book I's whole build: it owns `content/euclid-book1/**`
  and Book I's theory notes. It is applying trace review 11 now, then
  review 12. Its checklist then lists split and anchor, translate,
  interfaces and the DAG.
- **Pipeline thread:** "Build tools that make right work easy". It builds
  `pipeline`, `ask-builder` and `owners.json`.
- **Anthony's own commits:** research results in
  `docs/theory/certificates/`, `decisions.md` entries, note 49, and
  `game/src/core/`.
- **This thread:** this audit only.

Overlaps to settle by assignment before any builder starts:

- **O1. Item compiler.** Both subject threads plan "interfaces" next.
  `compile.ts` is one shared kernel file. Two subject-specific compile
  commands would give two write paths for one rule. Assign one builder
  for the stage command (§4, T1). The subject threads keep their kits as
  declared chosen inputs.
- **O2. DAG builder.** Both subject threads plan to write one.
  Containment (§7.13) is computed the same way for every subject: from
  units on trace steps and the routes. So one constructor with a
  subject's routes as input fits the rule better than two builders.
  Note 66 §6 item 2 says "for each subject"; the proposal keeps a
  per-subject stage and shares the constructor. Assign one builder
  (T3).
- **O3. `procedure-p` has no builder.** Both subjects need changes in it:
  - Book I: `check.py` reading the anchor-family file (item 4);
  - grade 4: moving the step builder into `procedure/` (item 3).

  Until a builder is named, each subject thread has to go through the
  coordinator. Assign one.
- **O4. Theory note numbers.** A live collision (item 18). T5 removes the
  race.
- **O5. `decisions.md` and `CLAUDE.md`.** Every thread and Anthony's
  research commits append to them. Merges work. The risk is in format and
  supersession, not in overwrites (T6, T12).
- **O6. Research outputs consumed by tools.** `docs/theory/certificates/`
  and `game/src/core/` are written by Anthony's research commits. A tool
  for items 20 and 21 must take those scripts as inputs and never rewrite
  them (T7, T8).

## 4. Proposed tools, one per gap

They are listed in the order the work needs them. The first three unblock
both subjects' remaining stages.

**Size** is a rough guide:

- **S:** under a day for one thread;
- **M:** one thread's main job for a day or two;
- **L:** needs its own design note first.

**Proposed builder** is a suggestion for the coordinator. "New" means a
new builder thread. Every tool needs a reviewer from a different thread
(W8).

| Id | Fills | Tool | Governing | Writes | Done when (W3) | Size | Proposed builder | Depends on |
|---|---|---|---|---|---|---|---|---|
| T1 | `item-compiler` (existing, missing); items 10, 11 | A stage command, e.g. `interfaces/scripts/compile_items.ts <subject>`. It reads the bank, `translation.json` and the subject's kit, calls `compileItem` for every bank problem, and writes `interfaces/src/<subject>/` (items plus `index.ts` with `CATALOG` and `ITEMS`, the game's contract). Each subject's kit is declared as a chosen input of the stage | Note 56 §4, §5 item 7; §7.16 rules 4–6; §7.18; note 66 §6 item 1 | `interfaces/src/<subject>/**` | Grade 4's `interfaces` stage runs through `pipeline.py run` and the ledger records it. `status` shows it current. The guard refuses hand edits of the outputs | M | New | Grade 4 `record` stage current (4th-grade thread's next step) |
| T2 | `gates` (listed as built; by W3 not on the path); item 12 | Make `scripts/gates.ts` take a subject and read the compiled items, the translation record and the DAG candidates instead of `SLICE_ITEMS` and `registry.json`. Declare a `gates` stage (`gate: true`) in both pipelines between `interfaces` and `dag`. Move the report out of `content/euclid-book1/derived/` into a declared output | Brainstorm 08 §§2–5; §7.16 rule 5; note 56 §2 | `content/<s>/procedure/gates/` (report) | Grade 4's compiled items pass or fail through `pipeline.py run grade4 gates`. Nothing reads the legacy registry | M | New (or T1's builder after T1) | T1 |
| T3 | `dag-builder` (existing, missing); item 13 | A shared constructor, e.g. `procedure/dag.py`. It takes atoms from `construct.split` and routes from the compiled items, computes containment edges and their reduction (§7.13), checks one new unit per lesson, calls `guard.require_procedure_p` first, and writes `dag.json` in `mastery-dag/1` with each node's durations. Each subject declares a `dag` stage that calls it | §7.13–7.15; note 66 §6 item 2; `game/src/content/schema.ts` | `content/<s>/dag.json` | The grade 4 DAG is written by `pipeline.py run grade4 dag`, and the game loads it without the stub | M–L | New | T1, T2, T4 |
| T4 | New `durations`; item 9 | Declare `procedure/durations.json` per subject as a chosen input (box, speed). Derive the task list from the compiled items, not by hand. Add a `durations` stage that runs `durations.py` and writes its output for T3 | Note 44; decision on standard durations | `content/<s>/procedure/durations.out.json` (name to fix) | The stage is current for grade 4, and T3 reads its output | S | T3's builder | T1 |
| T5 | New `theory-notes`; item 18 | `procedure/note.py new <slug> --kind resolution\|review\|note --governs …`. It takes "Next free number", writes the note's skeleton and its index row, and moves the counter, as `ask.py send` already does. It refuses a number in use unless the pair is open problem plus resolution of the same problem. `ask.py send` calls the same allocator. The guard refuses creating `docs/theory/NN-*.md` any other way. Verify reports an index row with no file, a file with no row, or a duplicate number | CLAUDE.md "How to settle an open question" steps 3–4; theory README | `docs/theory/NN-*.md` (skeleton), README row | Every new note after the change is created by it. Existing notes are adopted (index and files agree) | S | Pipeline thread (it owns `ask.py` and the guard) | — |
| T6 | New `decisions`; item 19 | `procedure/decide.py add`. It takes the fields date, decided by, why, governs, supersedes (file and anchor list) and writes the entry in one heading format. For each superseded target it writes the strike or banner with a pointer back, in the same commit. `bless --because` resolves against these headings. Verify reports a supersedes target without its banner | CLAUDE.md "Repo conventions"; rule 13 (bless); W7 | `docs/decisions.md` entries; banners in the superseded files | New entries come only from it, and existing headings are left as they are. Anthony's research commits can use it, or are adopted on the next pull | S–M | New | — |
| T7 | New `research-certificates`; items 20, 22 | A research pipeline (`docs/theory/certificates/pipeline.json`, same `pipeline.py`) that declares each certificate script as a stage, with its inputs and its output files, and records them in a ledger. It is reproducible where the script is deterministic, and labelled as long-running where not. `sim/` declares its result files the same way, or is marked historical | Notes 41, 48, 49; decision "The scheduler is derived"; note 66 §3 | Certificate outputs (`*.txt`, `*.txt.gz`) | Each certificate output is tied to the script run that made it. `verify` reports one that differs. Anthony's scripts are inputs, untouched | M | New | Pipeline thread agreeing that `pipeline.py` serves a non-subject pipeline (a `pipeline` change, its builder's call) |
| T8 | New `game-constants`; item 21 | A generated `game/src/core/constants.generated.ts`, written by a stage from two sources. Derived values come from the certificate outputs (T7) and from functions that implement their notes. Stopgaps are listed with the game README choice they come from and marked provisional (δ). Core code imports constants only from it, and the guard refuses a hand edit | Rule 12; game README "choices made here"; notes 13, 41–44, 48, 49 | `game/src/core/constants.generated.ts` | `hold-certificate.ts` and the core modules read no typed literal that a note determines. `npm test` passes | M | New | T7 |
| T9 | `pipeline` (pipeline thread); item 26 | Coverage in `verify.py`: every file under `content/`, `interfaces/src/`, `game/content/` and `docs/theory/certificates/` must be claimed by a stage output, a declared chosen input (a new `inputs` list on the `sample` stage and the kit declarations), the kernel, a document glob, or a declared `frozen` list (legacy). An unclaimed file is a warning, and an error once items 2, 11 and 14 are declared | Note 66 §3; W4 | — (verifier) | `verify.py` lists zero unclaimed files on main | S | Pipeline thread | S1, S6 (to reach zero) |
| T10 | `pipeline` (pipeline thread); item 25 | `pipeline.py review-tool <tool-id> --verdict --file`. It binds a tool reviewer's verdict to the blessed hashes of the tool's files in `owners.json`. `status` shows a tool whose files changed since its last review | W8; procedure step 7 | `owners.json` review records, or a review ledger | Each `built` tool shows a review covering its current hashes | S | Pipeline thread | — |
| T11 | `ask-builder` (pipeline thread); items 16, 17 | `ask.py send` also writes the project-folder snapshot. `ask.py grade <note> --grade A–D --amends <step>` writes the row in `research-question-quality.md`. It refuses a C or D grade without an `--amends` naming a changed step of `research-asks.md` or `ask.py` in the same commit (rule 11) | CLAUDE.md rule 11; `research-asks.md` | Snapshot; grade row | The next answered ask is graded by it | S | Pipeline thread | — |
| T12 | `pipeline` (pipeline thread); item 24 | `pipeline.py status --all --markdown` writes a generated block between markers in `CLAUDE.md` "Status of the work". The guard refuses hand edits inside the markers. Prose outside them stays hand-written | CLAUDE.md ("keep this current") | The marked block | The block matches `status` on main | S | Pipeline thread | — |

### 4.1 Gaps inside existing subject tools

Each item stays with its subject thread, the builder of that subject's tools
in `owners.json`.

| Id | Item | Owner | Note |
|---|---|---|---|
| S1 | Declare Book I's `domain/build.py` as the `sample` stage's tool, with `forms.json` as its chosen input and `sources.csv`/`items.csv` as outputs. Declare the edition search outputs, or mark them as recorded evidence (inventory item 2) | Book I thread | `pipeline.json` is subject kernel: bless it with a decision or review |
| S2 | Book I anchor families in their own file (note 66 §6 item 4) | Book I thread, plus the `procedure-p` builder for `check.py` | Blocks `split-anchor`, and so everything after it |
| S3 | Book I translate tools (`book1-translate`, `missing`) | Book I thread after S2, unless the coordinator splits it off | Grade 4's `translate.py`, `certify.py` and `prove.py` are subject-specific. Only `construct.select` and `construct.param_domain` are shared |
| S4 | Store `extend.py`'s arguments and make extend a stage (note 66 §6 item 5) | 4th-grade thread | — |
| S5 | Move timings out of certificates so `certify` is reproducible (note 66 §6 item 6) | 4th-grade thread | Then `--full` compares them |
| S6 | Book I legacy build: declare it `frozen` (T9) or remove it under a decision (inventory item 14), and retire `npm run registry` | Book I thread | Do this before T2 drops the gate runner's legacy inputs |
| S7 | Move the step builder out of `teacher.py` into `procedure/` (note 66 §6 item 7; note 56 §5 item 1) | `procedure-p` builder, with the 4th-grade thread | Needs a `procedure-p` builder (O3) |
| S8 | Record the existing review verdicts with `pipeline.py review`. Add a `domain-review` declaration for Book I | Both subject threads | Clears four of verify's eight warnings once reviews pass |

### 4.2 Entries to add to `owners.json`

New tool ids, for the coordinator to assign: `durations` (T4),
`theory-notes` (T5), `decisions` (T6), `research-certificates` (T7),
`game-constants` (T8).

Existing entries:

- `procedure-p` needs a builder (O3).
- `gates` should read `partial` until T2 lands (W3).
- `item-compiler` and `dag-builder` need builders (T1, T3).
- Every entry needs a reviewer.

The game (`game/src/**`) has no entry. It should get one before T3 hands
it a DAG.
