# Teaching interfaces

The engine, subject kits and skill modules described in
[`docs/brainstorm/08-building-teaching-interfaces.md`](../docs/brainstorm/08-building-teaching-interfaces.md).

| Path | What it holds |
|---|---|
| `src/engine/` | Subject-free: the skill-module contract, sessions (moves never depend on the mode), the guide, route enumeration, the gates, and `compile.ts`, which compiles an item from a bank problem's stored traces, the translation record and a template kit ([note 56](../docs/theory/56-correct-by-construction-resolution.md) §4) |
| `src/euclid/` | Book I kit and skill modules. **Subject content**: the learner does not read it (decision 2026-11-25) |
| `scripts/gates.ts` | Runs every gate, starting with gate P (`procedure/check.py`) and including G10 trace conformance (`src/engine/conformance.ts`) G11 presentation and G12–G16 (`src/engine/presentation.ts`) against the subject's `procedure/translation.json` (note 15 §7.18); writes `content/euclid-book1/derived/` |
| `scripts/export_registry.py` | Copies the registry from `content/euclid-book1/traces.py` (owned by the DAG work) |

```
npm install
npm test             # unit tests, including tests that each gate catches a planted violation
npm run gates        # all gates on the slice; exit 1 if any fails
npm run registry     # refresh the registry copy after traces.py changes
npm run dev          # the drag interface
```

**Items are compiled, not hand-written** (decision 2026-11-26, note 56).
A new subject's items come from `compileItem(problem, translation, kit,
opts)`: the subject writes only its template kit (the responses each
published template can produce at a step, and the rendering). For a
compiled item G1, G3, G4, G8 and G10–G13 hold by construction, so the gates
are reproductions and a failure means an item was not compiled or was
edited afterwards. The Book I modules in `src/euclid/` predate this and stay
gated until compiled (calls and suppositions are not compiled yet, note 56
§5).

