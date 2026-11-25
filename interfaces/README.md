# Teaching interfaces

The engine, subject kits and skill modules described in
[`docs/brainstorm/08-building-teaching-interfaces.md`](../docs/brainstorm/08-building-teaching-interfaces.md).

| Path | What it holds |
|---|---|
| `src/engine/` | Subject-free: the skill-module contract, sessions (moves never depend on the mode), the guide, route enumeration, the gates |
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
