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

A trace step (§7.16 rules 1, 8–12):

```json
{"id": "s2", "rule": "u.write_ones", "inputs": ["step:s1"], "result": 2,
 "reason": "only the ones of 12 stay in the ones column"}
```

- `inputs` are `given:<name>`, `step:<earlier id>`, `read:<reader>:<given>`
  (a declared free reading, rule 9) or, inside a call's expansion,
  `arg:<k>` (the call's k-th input).
- `rule` is one registered production (rule 12); the check runs it on the
  recorded inputs and fails on a wrong result or out-of-bounds inputs.
- `kind: "decision"` adds `options` (at least two) and `feature` (what
  settles the choice); the result must be one of the options.
- `kind: "call"` adds `node` (the callee) and `expansion` (the callee's
  trace on these inputs); the call's result must equal the expansion's last
  result (rule 8).

## The checks

- `python3 procedure/check.py content/<subject>`: the base rule (B is
  exactly the direct gesture primitives, note 15 §7.15 item 6 and note 43
  Q1), steps 1–4 above, plus
  every unit named in the subject's `dag.json` must be an atom produced by
  step 3. Unit ids that no stored trace uses (for example, units taken from
  topic names) fail. Tests with planted violations:
  `python3 -m unittest discover procedure/tests`.
- `procedure/guard.py`: every DAG builder calls `require_procedure_p(...)`
  first and refuses to run when the check fails.
- Gate **P** and gate **G10** in `interfaces/scripts/gates.ts`. P runs the
  check above. G10 (`interfaces/src/engine/conformance.ts`) requires each
  item to name its bank problem (`Item.problem`) and each move spec to
  report its result (`MoveSpec.result`). It then matches every admitted
  route to a stored trace and every trace to a route (§7.16 rules 5, 8, 10
  and 11).

## What these checks do not establish

They show that the units come from stored, step-checked worked solutions
and that the interfaces pose exactly those solutions. They do not show that
a trace is the one a careful teacher would write (the reviewer question of
§7.16 rule 2 stays a human review). The additional checks for translating
a sampled family into a hands-on item are specified in the [resolution of problem 38](../docs/theory/38-hands-on-task-resolution.md).
