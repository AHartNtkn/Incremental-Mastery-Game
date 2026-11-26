# Procedure P: required artefacts and checks

Subject-free. This folder makes procedure P (note 15 §7.3, in the order of
work of §7.16) something a build is forced through, not only something it is
told to follow. Decision 2026-11-25: skills come only from procedure P run
on stored worked solutions, and done means the governing procedure produced
the work.

## What every subject must store

Under `content/<subject>/procedure/`:

| Path | P step | What it holds |
|---|---|---|
| `domain/sources.csv`, `domain/items.csv`, `domain/families.json` | 1 Sample | The stored domain of note 39 S4: one row per source, one row per item (with `in_scope` and `family` columns), and each family's `givens`, `requested`, `params` (declared ranges) and `checker` (the name of its ✓ in `productions.py`). |
| `productions.py` | 2 Trace | The published signature as code: `PRODUCTIONS` (each with `role`, `arity`, and `run` or `check`, optional `in_bounds`, and `gesture` for a primitive the player performs directly), `BASE` (production ids that are base: exactly those with a `gesture`, note 43 Q1), `READERS` (declared free readers, §7.12 item 8) and `CHECKERS` (one ✓ per family). |
| `bank/<problem>.json` | 2 Trace | One sampled bank problem: `id`, `family`, `params`, `givens`, and `traces`, one per admitted method (§7.16 rule 11), each a list of steps. |
| `split.json` | 3 Split | `atoms`: each atom's step types (production ids), with a `certificate` when it merges several. |
| `anchors.json` | 4 Anchor | `order` of the atoms and an anchor problem per atom. |
| `translation.json` | 5 Translate | The build record of note 15 §7.18 rule 14: `conventions` (the published instrument: `carriers`, `readers`, `drag_templates`, `field_templates`, `canvas`, `error_model`, `able_law`, `blind_law`, `bounds`), `media` (declared transports, §7.18 rule 2), `types` (per step type used in the traces: `mode` drag or entry, `template`, `min_evidence` = least e = 1 − s − g over its required contexts), `families` (per in-scope family: `layout`, `layout_id`, and `support` with `status: "certified"` and either `method: "enumerated"` with `thetas` listing every parameter, or `method: "cells"` with `cells`, each `{id, box: {param: [lo, hi]}, representative, proof}`; a restricted scope adds `restricted`, `lost`, `lost_mass`, `lost_thetas`), `candidates` (the menu searched, for the joint selection of §7.18 rule 11: `types` per step type, each `{mode, template, e}`, and `layouts` per family, each `{id, requires: {type: template}, medium_commits, sentences, cert_cost, auxiliary_families}`) and `columns` (each gate node's E_v, §7.18 rule 4). Family `params` in `families.json` must be machine-readable (`{"values": [...]}` or `{"range": [lo, hi]}`) so a certificate can cover them. The entry set 𝒯 is read off `types`; it is never declared. |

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

## The checks

- `python3 procedure/check.py content/<subject>`: the base rule (B is
  exactly the direct gesture primitives, note 15 §7.15 item 6 and note 43
  Q1), steps 1–4 above, plus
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
- Gate **P**, gate **G10** and gate **G11** in `interfaces/scripts/gates.ts`.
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
