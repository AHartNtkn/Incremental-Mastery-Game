# Procedure P: required artefacts, constructions and checks

Subject-free. This folder makes procedure P (P §7.3, in the order of
work of §7.16) something a build is forced through, not only something it is
told to follow. Decision 2026-11-25: skills come only from procedure P run
on stored worked solutions, and done means the governing procedure produced
the work.

## What every subject must store

Under `content/<subject>/procedure/`:

| Path | P step | What it holds |
|---|---|---|
| `domain/sources.csv`, `domain/items.csv`, `domain/families.json` | 1 Sample | The stored domain of note 39 S4: one row per source, one row per item (with `in_scope` and `family` columns), and each family's `givens`, `requested`, `params` (declared ranges) and `checker` (the name of its ✓ in `productions.py`). |
| `productions.py` | 2 Trace | The published signature as code: `PRODUCTIONS` (each with `role`, `arity`, and `run` or `check`, optional `in_bounds`, and `gesture` for a primitive the player performs directly), `BASE` (derived, never listed: `construct.signature` computes it as the productions with a `gesture`, note 43 Q1, and refuses a different declared set), `READERS` (declared free readers, §7.12 item 8) and `CHECKERS` (one ✓ per family). |
| `bank/<problem>.json` | 2 Trace | One sampled bank problem: `id`, `family`, `params`, `givens`, and `traces`, one per admitted method (§7.16 rule 11), each a list of steps. |
| `split.json` | 3 Split | Written by `construct.split`: one atom per step type, named by it, plus merges supplied with a `certificate`. |
| `anchors.json` | 4 Anchor | Written by `construct.anchor_order`: the `order` of the atoms and an anchor problem per atom. Written anchors are bank problems marked `written_anchor: <atom>`. |
| `translation.json` | 5 Translate | The build record of P §7.18 rule 14: `conventions` (the published instrument: `carriers`, `readers`, `drag_templates`, `field_templates`, `canvas`, `error_model`, `able_law`, `blind_law`, `bounds`), `media` (declared transports, §7.18 rule 2), `types` (per step type used in the traces: `mode` drag or entry, `template`, `min_evidence` = least e = 1 − s − g over its required commits, null when it has none, and `free_commits`, the sites of its free commits, note 91 rule 1), `families` (per in-scope family: `layout`, `layout_id`, and `support` with `status: "certified"` and either `method: "enumerated"` with `thetas` listing every parameter, or `method: "cells"` with `cells`, each `{id, box: {param: [lo, hi]}, representative, proof}`, plus `upper_open` listing the real parameters whose upper end the cell excludes; a restricted scope adds `restricted`, `lost`, `lost_mass`, `lost_thetas`), `candidates` (the menu searched, for the joint selection of §7.18 rule 11: `types` per step type, each `{mode, template, e}`, and `layouts` per family, each `{id, requires: {type: template}, medium_commits, sentences, cert_cost, auxiliary_families}`) and `columns` (each gate node's E_v, §7.18 rule 4). Family `params` in `families.json` must be machine-readable (`{"values": [...]}`, `{"range": [lo, hi]}` for the integers in [lo, hi], or `{"range": [lo, hi], "real": true}` for the reals, which the family's generator must then draw) so a certificate can cover them; an integer range with a non-integer endpoint is refused, and a real range is certified by cells (`construct.cells_from_cuts`: [lo, c1), …, [ck, hi]). The entry set 𝒯 is read off `types`; it is never declared. |

A trace step (§7.16 rules 1, 8–12):

```json
{"id": "s2", "rule": "u.write_ones", "inputs": ["step:s1"], "result": 2,
 "reason": "only the ones of 12 stay in the ones column"}
```

- `inputs` are `given:<name>`, `step:<earlier id>`, `read:<reader>:<given>`
  (a declared free reading, rule 9) or, inside a call's expansion,
  `arg:<k>` (the call's k-th input). Any of these may end in `#<k>`: the
  k-th component of a structured value that is on display (a digit in its
  column of a place-value chart, the numerator of a fraction). Reading a
  displayed cell is a free reading (rule 9), so it has no step of its own;
  the step that produced the structure (writing the number into the chart)
  is on the trace.
- `rule` is one registered production (rule 12); the check runs it on the
  recorded inputs and fails on a wrong result or out-of-bounds inputs.
- `kind: "decision"` adds `options` (at least two) and `feature` (what
  settles the choice); the result must be one of the options.
- `pick: {goal, menu}` on an inference, recognition or taught construction
  step ([note 54](../docs/theory/54-choices-at-inference-sites-resolution.md)):
  the step is also a choice, because its menu (the palette's productions
  with a binding at that point concluding a statement of the same kind)
  holds a rival. `goal` is that kind, `menu` the computed menu with the
  step's rule in it; the choice is the step type `pick:<goal>:<rule>`. A
  choice of method is a `decision` whose options are the methods.
- `free` (optional, any step): the step commits a free pick among
  equivalent witnesses (§7.12 item 3: no decision), and names the class,
  e.g. "either diagonal". Conformance (§7.16 rule 11) matches a route that
  picks another member of the class to this trace, with the letters
  exchanged, instead of counting it as an untraced method.
- `kind: "call"` adds `node` (the callee) and `expansion` (the callee's
  trace on these inputs); the call's result must equal the expansion's last
  result (rule 8).
- `kind: "suppose"` (an indirect proof, [note 51](../docs/theory/51-indirect-proofs-in-traces-resolution.md))
  adds `supposed` (the fact supposed), `figure` (named points at which the
  supposition and the argument's recognitions hold) and `expansion` (the
  argument). Inside it, `arg:0` is the supposed fact, `arg:k` the step's
  k-th input and `fig:<name>` a point of the figure; nothing else from
  outside may be an input. The expansion ends in a production registered
  with `contradiction=True`, and the step's result is `["not", supposed]`.
  When the supposed fact is a position the figure cannot show
  ([note 52](../docs/theory/52-supposing-a-position-resolution.md)), a recognition
  inside may take it as `arg:0` instead of reading the figure; a value of a
  kind in the subject's `POSITIONAL_FACTS` is accepted from no other input.

## The constructions ([note 56](../docs/theory/56-correct-by-construction-resolution.md))

Every value P determines from earlier artefacts is computed, never typed
by hand, by the one function that implements its rule
(`procedure/construct.py`); a subject's tools call it to write their
files, and it refuses inputs that cannot give a valid artefact.

| Value | Construction |
|---|---|
| A step's result, its inputs, decisions, suppositions | the subject's step builder runs the production on references to earlier steps (grade 4 `tools/teacher.py`, Book I `tools/trace.py`); an answer-only step cannot be made |
| B | `construct.base_of` / `signature` |
| Σ_D, rows | `construct.step_types`, `rows` |
| Atoms | `construct.split` (merges only with a certificate, never of executions, inferences or recognitions) |
| Order and anchors | `construct.anchor_order` (the subject supplies only its single-step problem, as a `write(atom, row, step_type)` callback; it may return `None` where no single-step problem exists) |
| Selected mode and template per type, layout per family | `construct.select` / `joint_best` |
| Enumerated support | `construct.enumerated_support` |
| Cells | `construct.cells_from_cuts` (record `cuts` beside `cells`) |
| A hands-on item | `interfaces/src/engine/compile.ts` (`compileItem`) |

A refusal or a failing reproduction is fixed in the inputs or in the tool
that made them. Changing a constructor or a check is a change of procedure
and needs a `docs/decisions.md` entry (rule 12 of `CLAUDE.md`).

## The write path ([note 66](../docs/theory/66-tools-as-the-only-write-path-resolution.md))

Each subject declares its stages in `content/<subject>/procedure/pipeline.json`
(commands, the files each reads, the files it alone writes, the governing text).
Pipelines that are not a subject's (research certificates, the game) are folders
named in `pipelines.json`. A stage may declare `"stdout": "<output>"` (its one
command's output is written there) and `"requires": ["<program>"]`.

| Command | What it does |
|---|---|
| `python3 procedure/pipeline.py status [subject]` | The order of work, each stage's state (current, stale, not run, no tool), the reviews, the next command |
| `python3 procedure/pipeline.py run <subject> <stage>\|all` | Runs the stage from the subject's procedure folder, rerunning stale stages before it; refuses a run that writes outside the stage's outputs; records in `ledger.json` the commit it ran on, its matched inputs and its outputs; a stage is stale once git reports an input changed since by what affects results (note 115 R4) |
| `python3 procedure/pipeline.py review <subject> <review> --verdict pass\|fail --file <review>` | Binds a reviewer's verdict to the reviewed outputs at the commit it was made at; it covers them while git reports no change to them since, by what affects results (note 115 R5) |
| `Licensed-by: <heading>` in a commit message | Licenses a changed kernel file (`kernel.json` lists them) by an existing `decisions.md` entry that already names it; otherwise the commit adds an entry naming it (`decide.py add --licenses`). The commit-msg hook and the push gate check it; nothing is stamped (note 115 R7) |
| `python3 procedure/verify.py [--commit]` | The small checker: each stage's and review's state, and, at commit-msg and push, every kernel change licensed by its decision; nothing is hashed (note 115) |
| `python3 procedure/pipeline.py tools` | Each tool of `owners.json`: status, builder, reviewer, whether its review covers its current files |
| `python3 procedure/pipeline.py review-tool <tool> --verdict pass\|fail --file <review> --by '<reviewer>'` | Binds the named reviewer's verdict to the tool's files at the commit it was made at (W8; note 115 R5) |
| `python3 procedure/pipeline.py status --write` | Regenerates docs/status.md, the status of every pipeline and tool (run and reviews also do; note 87 R6) |
| `python3 procedure/pipeline.py classify <class> <glob> --because '<new heading>'` | Adds a glob to a kernel class |
| `python3 procedure/ask.py new\|next\|set\|render\|send\|grade` | Builds a research ask by A1–A7 of `docs/research-asks.md`; `send` also writes the researchers' snapshot; `grade` files an answered ask in the grade table (C and D need the amended step) |
| `python3 procedure/note.py new <slug> --title … --section … --governs … [--kind …\|--resolves NN]` | The one allocator of theory-note numbers: skeleton, index row, counter |
| `python3 procedure/decide.py add --title … --who … --what … --why … [--supersedes <file#heading>]` | Writes a decisions.md entry in one format and the banner on each superseded text |

`owners.json` names each tool's single builder thread and its separate reviewer
(`docs/workflow-correction.md` W8); `status` prints them and `verify.py` parses it.

`hooks/protect.py`, wired in `.claude/settings.json`, refuses editor edits of
declared outputs, ledgers, `kernel.json`, `tool-reviews.json` and ask drafts;
refuses creating a numbered theory note other than by `note.py` or `ask.py
send`; refuses hand changes to the index counter, a decisions.md heading, the
grade table's rows and docs/status.md's status block. It binds only sessions
started in the repository. The commit gate is git's own: `githooks/`
(installed by every procedure tool through `core.hooksPath`) runs
`hooks/git_gate.py`, which verifies the staged tree at commit and merge with
HEAD's `verify.py --commit`, verifies the pushed commit at push with the
remote's verifier, and writes a sent ask's snapshot to the project folder
after the commit on main. `verify.py` also re-derives the
theory index, checks every Supersedes target has its banner, and warns about
files nothing claims (`coverage.json`), stale status blocks and built tools
without a covering review.

## The checks

- `python3 procedure/check.py content/<subject>`: reproduces the
  constructions above from the stored sources and compares (B, the split,
  the anchors, the selection, the supports), replays every trace step
  through its production (the step builder's construction), and checks the
  last result against the family's ✓ (an independent oracle, note 56 §3).
  It covers steps 1–4 above, plus
  every unit named in the subject's `dag.json` must be an atom produced by
  step 3. Unit ids that no stored trace uses (for example, units taken
  from topic names) fail. With `--stage translate` it also checks
  `translation.json` (step 5): published conventions with no list of typed
  types, media that are not choices, tests or inferences, one mode and one
  published template per step type, positive evidence, and a layout and
  certified parameter support for every in-scope family, the joint
  selection (the built tuple must be the least of the recorded candidates
  under §7.18 rule 11's order and tie rule), and each family's parameter
  certificate against its declared parameter set. It prints 𝒯.
  Tests with planted violations:
  `python3 -m unittest discover procedure/tests`.
- `procedure/guard.py`: every DAG builder calls `require_procedure_p(...)`
  first and refuses to run when the check fails.
- Gate **P**, gate **G10** and gate **G11** in `interfaces/scripts/run_gates.ts` (the `gates` stage).
- `python3 procedure/check_ask.py [draft]`: not part of P. It shows
  whether a research ask carries the trail of the construction in
  [`docs/research-asks.md`](../docs/research-asks.md): its sections in
  order, a source for every input, a derived cut for every unknown, one
  unknown per question, a not-determined row, and the freeze of a
  committed ask. It cannot judge the steps. With no argument it checks
  every ask numbered 54 and above.
  P runs the check above with `--stage translate`. G10
  (`interfaces/src/engine/conformance.ts`) requires each item to name its
  bank problem (`Item.problem`) and each move spec to report its result
  (`MoveSpec.result`). It then matches every admitted route to a stored
  trace and every trace to a route (§7.16 rules 5, 8, 10 and 11). G11
  (`g11Presentation` in `interfaces/src/engine/gates.ts`) checks each
  move's declared mode and template (`MoveSpec.mode`, `MoveSpec.template`)
  against `translation.json` and the two-sentence prompt (§7.18 rule 13).
  G12–G16 (`interfaces/src/engine/presentation.ts`; one call,
  `presentationGates`, for any subject's runner) check carrier binding,
  display timing, per-commit and whole-item guess-rate counts, gate
  columns against the record and the DAG, and replay over the recorded
  parameter support. They need each item to give `display`, `family` and
  `givensAt`, and each move spec `operands`, `productCarrier` and, if it
  previews, `preview`.

## Standard durations

`python3 procedure/durations.py content/<subject>` computes each task's
standard duration from its stored traces (note 44): τ = U, the longest
payable execution at the declared upper cost box, which the harvest
credits; H, the longest execution of any attempt, which the day budget
charges; and L, the shortest payable time, so the worst pay spread max U/L
is reported. The subject declares the cost box and speed range in
`procedure/durations.json`; the tool supplies no default numbers. Lessons
follow the note 42 profile (example, practice, two or three scored items).

## What these checks do not establish

They show that the units come from stored, step-checked worked solutions
and that the interfaces pose exactly those solutions. They do not show that
a trace is the one a careful teacher would write (the reviewer question of
§7.16 rule 2 stays a human review). For the translation they check the
record and replay the interfaces against it. What they cannot check is
listed in `docs/audit-research-vs-workflow.md`: the medium/competence
declarations themselves, the content of a cell's proof, whether the
candidate menu was complete, and the separation and anchor comparison of
§7.18 rule 4 for a translation of an existing graph.
