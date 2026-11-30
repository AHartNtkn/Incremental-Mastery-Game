# Theory review 13 of note 88: §4e (course length and the monument refusal)

**Reviewer:** Review the pipeline and records tools (independent, at the coordinator's request)
**Reviewed:** note 88 §4e at 7320c2d, against `game/src/core/coin-schedule.ts` (unchanged since bca7f02)
**Governing:** note 88 §4b (Rule S, d), §4c (Rule M″ and its refusal d·F_ref(o_j) < δ₋), §4a (rule (b)'s feasibility); research-asks.md A4; note 87 R1
**Verdict:** fail

## Reproduction

I ran the builder's `coinSchedule` on flat paths, using the probe below:

- returns with m̄ = 1;
- buildings every 1/b days from day 0;
- ℓ_max = 12;
- each monument holds one puzzle.

The note's rows reproduce when the two monuments are placed at days 10 and 20 for the 41-day course, and at days 20 and 40 for the 81-day course:

| Course | b | Monuments | d (note) | d (mine) | "F_ref" (note) | F_max (mine) |
|---|---|---|---|---|---|---|
| 41 | 1 | 10, 20 | 0.180 | 0.1800 | 2.267 | 2.2670 |
| 41 | 1/2 | 10, 20 | 0.383 | 0.3829 | 2.218 | 2.2180 |
| 81 | 1/2 | 20, 40 | 0.431 | 0.4305 | 1.447 | 1.4472 |
| 81 | 1 | 10, 20 | 0.214 | 0.2056 | 1.452 | 1.3830 |

The last row does not match with monuments at days 10 and 20. It presumably used other positions, which the note does not state.

The scale argument for d (Prop. 8) is consistent with these values: halving b roughly doubles d.

## E1. With the puzzles growing with the course, the refusal does depend on its length (Prop. 8 covers only d)

**Why d is not enough.** The refusal is d·F_ref(o_j) < δ₋. Prop. 8 shows that d scales with 1/(b·ℓ_max), but it says nothing about F_ref(o_j). F_ref(o_j) is 1 plus the bonuses of the puzzles already open at that monument's opening.

**What the table holds fixed.** Every course in §4e's table has exactly two puzzles, so a longer course there has fewer puzzles per day. Puzzles are content like buildings (§4c: a monument per puzzle, opening when its units are learned). A longer course with the same density of puzzles has more of them, and later monuments then open with more puzzles counted in F_ref.

**Measured at the density of §4e's own 41-day row** (2 monuments per 40 days), b = 1/2:

| Course | Monuments | Result |
|---|---|---|
| 41 | 10, 20 | passes (the note's row) |
| 81 | 10, 20, 30, 40 | **refused by Rule M″** at monument w3 (day 40): d = 0.475, F_ref(o) = 2.218, d·F_ref = 1.05 ≥ 1 |

Holding the course at 41 days and doubling the puzzles (monuments at 5, 10, 15 and 20) is refused earlier, by rule (b): the leave-one-out shares sum to more than 1 (a ≈ 0.37 to 0.39 each, §4a).

**Consequence.** The claim "course length does not decide the refusal … whatever the course's length" holds on these paths only if the number of puzzles does not grow with the course. The note does not state that premise, and no source fixes it.

"What it does not show" names "puzzles few" as a limit of the paths, but the conclusion and the withdrawal of the flag are stated without it.

**To pass:**

- State the premise.
- Then either:
  - bound F_ref(o_j) as the number of puzzles grows (Prop. 8 for the product d·F_ref rather than d alone); or
  - restrict the withdrawal to a course whose puzzle count is fixed;
- and say what decides the refusal when puzzles scale: the density of puzzles against b·ℓ_max.

## E2. The table's "F_ref" column is the budget F_max, not F_ref(o_j)

The values 2.267, 2.218 and 1.447 equal `coinSchedule`'s `budget` exactly. F_ref(o_j), which Rule M″ uses, is smaller, because only the puzzles open at o_j count. For example, at 41 days and b = 1, it is about 1.59 at the second monument.

So the column is mislabelled, and "d·F_ref" is an upper bound, not the refusal's quantity. The bound is conservative for a pass, but the text reads it as the quantity itself ("F_ref falls with length here").

**To pass:** relabel the column F_max, or report F_ref(o_j) from `run.monumentAt`.

## E3. The measurement cannot be reproduced from the note

"Two monuments each holding one puzzle in the first half" does not fix their days, and the days differ by row: 10 and 20 at 41 days, 20 and 40 at 81 days, and the 81-day b = 1 row with neither. No script is stored.

**To pass:** state each row's monument days, or store the probe that printed the table and name it.

## Probe used

```ts
import { coinSchedule, type ReferencePath } from "/home/user/Incremental-Mastery-Game/game/src/core/coin-schedule";
const [T, step, ...mons] = process.argv.slice(2).map(Number);
const returns = Array.from({ length: T }, (_, j) => ({ mbar: 1, L: j }));
const buildings = [] as { id: string; at: number }[];
for (let a = 0; a < T - 1; a += step) buildings.push({ id: "b" + a, at: Math.round(a) });
const path: ReferencePath = { returns, buildings, monuments: mons.map((o, i) => ({ id: "w" + i, opens: o })), puzzles: mons.map((_, i) => ({ id: "q" + i, monument: "w" + i })) };
const t0 = Date.now(); const s = coinSchedule({ path, levels: 12 });
console.log(JSON.stringify({ T, step, nb: buildings.length, mons, ms: Date.now() - t0, k: s.k, F: s.budget, d: s.spacing, bonuses: s.bonuses, missing: s.missing.map((m) => m.slice(0, 220)) }));
```

Run from `game/` with `npx tsx <file> <T> <1/b> <monument days…>`.
