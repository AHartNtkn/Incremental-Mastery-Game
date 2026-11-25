# 4th-grade skill DAG

The skill DAG for the first prototype's content: the 22-topic 4th-grade
slice of `sim/mastery_sim.py` (decision 2026-11-24, prototype scope). Anthony
knows this subject, so it is the content he play-tests; unlike Euclid Book
I, everything here may be read and reported.

Built with the procedure of note 15 §§7.13–7.15, as run on Book I in
[`content/euclid-book1/`](../euclid-book1/): edges are containment in
execution, the DAG is fixed from content analysis alone and never revised
from learner data (decision 2026-11-25), and each lesson introduces one new
unit (decision 2026-11-25).

| File | What it is |
|---|---|
| `traces.py` | Input: base, units, formats, and every node's gate items with their routes |
| `build.py` | The build. `python3 content/grade4/build.py` from the repo root; exit 1 on any failed check |
| `dag.json` | Output for the game (schema below). Generated; never edit by hand |
| `report.md` | Output for people: checks, levels, nodes, edges, comparison with the toy graph |
| `LOG.md` | Every judgment call, with the reason, so a rebuild under a changed procedure knows what to revisit |
| `derived/routes.json` | Routes enumerated from the real interfaces (`interfaces/src/grade4/`); an exhausted enumeration replaces the hand routes of that item |

The build is deterministic: the same inputs give byte-identical outputs,
and `built` in `dag.json` is a hash of the inputs. To rebuild after the
procedure changes, edit `traces.py` (and the checks in `build.py`), run the
build, and read the diff of `report.md`.

## Declarations (each a design input; override any of them)

| Input | Declared value | Why |
|---|---|---|
| Target | The 22 slice topics, each to its 4th-grade Common Core standard (the node's `target` field) | Prototype scope, 2026-11-24 |
| Base | Operating the interface; reading numerals and fractions; adding and subtracting within 100; comparing whole numbers below 1000; halving and doubling below 200 | The slice's floor is grade 3. Everything not declared base is a unit the DAG accounts for (§7.15 item 6) |
| Formats | Gates are whole problems with no supplied work. Operands arrive written in a line; setting them up in the place-value chart is the player's work | Decision 2026-11-24; LOG item 2 |
| Holes | Compact: a commit whose value needs another unit's result counts as executing that unit (a column product executes a times-table fact) | Brainstorm 07 call trees; LOG item 3 |
| Gate choice | The smallest item family that certifies the unit (no regrouping unless regrouping is the unit) | §7.14 items 1 and 5; LOG item 4 |
| Targets not met by a unit's smallest gate | A composition node whose gate is the target task | §7.15 item 1; LOG item 4 |
| Edge rule | a → b iff a's node is called on every admitted route of some item of b's gate; a commit of a unit is a call of that unit's node | §7.13, §7.15 items 2 and 4; LOG item 5 |

## Current state

**Not procedure-compliant (LOG items 15 and 16).** The units were declared
from topic names, not derived by procedure P from worked solutions, so the
checks below certify a hand-written list. A rebuild is held until the
procedure is settled; the game can keep using this `dag.json` meanwhile.

See `report.md`. In short: 41 nodes (35 one-unit lessons, 6 composition
lessons), 41 covering edges, longest chain 6, width 23. Every node passes
the one-new-unit and lesson-availability checks.

All 43 gate items are realized as headless interfaces in
`interfaces/src/grade4/`. Their routes come from exhaustive enumeration on
25 seeds each, every gate G2–G9 passes (`derived/gates_report.md`, 218
checks), and the enumerated units match the hand traces, so the DAG did
not change. See LOG items 11–13 for what that certifies.

Rebuild everything: `cd interfaces && npm run gates:grade4` (gates and
enumeration, then `build.py`). After editing units in `traces.py`, run
`npm run registry:grade4` first.

## `dag.json` (schema `mastery-dag/1`)

Agreed with the prototype thread on 2026-11-25. A breaking change bumps the
schema version.

```
{
  "schema": "mastery-dag/1",
  "subject": "grade4",
  "built": "<hash of the build inputs>",
  "base": { "<op id>": "<what the player does unaided, never taught>" },
  "units": { "<unit id>": { "title", "role", "caption" } },
  "topics": { "<slice topic>": ["<node id>", ...] },      // grouping, e.g. one building per topic
  "nodes": [ {
      "id": "<node id>",                 // equals newUnit when the node introduces one
      "title": "<player-facing name>",
      "topic": "<slice topic>",
      "newUnit": "<unit id>" | null,     // null: a composition lesson (teaches only a combination)
      "prereqs": ["<node id>", ...],     // covering edges only
      "components": ["<unit id>", ...],  // units executed on every route of the gate: what a review exercises
      "gate": ["<item id>", ...],        // review items default to the gate
      "lesson": [],                      // lesson items: not yet written (the gate's annotated script is the worked example)
      "target": "<standard>" | null
  } ],                                    // ordered by depth, then registry order
  "items": { "<item id>": {
      "node", "kind": "gate", "format": "<interface id>",
      "params": { ...generator parameters... }, "example": { "prompt", "answer" },
      "status": "certified" | "provisional",   // certified = routes from exhaustive enumeration of the real interface
      "routes": { "r1": ["<unit id>", ...] }    // commits in order, holes flattened
  } },
  "edges": [["<a>", "<b>"], ...]          // same as prereqs: a is a prerequisite of b
}
```

Item ids are `<node id>/<item name>`. The TS modules in
`interfaces/src/grade4/` export `CATALOG` and `ITEMS` keyed by these ids.
