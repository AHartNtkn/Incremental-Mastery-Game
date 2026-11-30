// Note 88 §4e probe: N returns (daily, m̄ = 1), a building every `every` days from day 0, a monument (one puzzle each)
// on days pEvery, 2·pEvery, … ≤ N/2, ℓ_max = lmax. Prints the coin schedule's k, budget F_max, d and any refusal.
// Run from the repo root: npx tsx docs/theory/88-measurements/course-length.ts <N> <every> <pEvery> <lmax>
// (written against game/src/core/coin-schedule.ts at bca7f02)
import { coinSchedule, type ReferencePath } from "../../../game/src/core/coin-schedule";
const [N, every, pEvery, lmax] = process.argv.slice(2).map(Number);
const returns = Array.from({ length: N }, (_, j) => ({ mbar: 1, L: j * j }));
const buildings = Array.from({ length: Math.floor((N - 2) / every) + 1 }, (_, i) => ({ id: "b" + i, at: i * every }));
const monuments: { id: string; opens: number }[] = [], puzzles: any[] = [];
for (let t = pEvery; t <= N / 2; t += pEvery) { monuments.push({ id: "m" + t, opens: t }); puzzles.push({ id: "p" + t, monument: "m" + t }); }
const path: ReferencePath = { returns, buildings, monuments, puzzles } as any;
const t0 = Date.now();
const s: any = coinSchedule({ path, levels: lmax } as any);
console.log(JSON.stringify({ N, every, pEvery, lmax, nb: buildings.length, nm: monuments.length, k: s.k, F: s.budget, d: s.spacing, missing: s.missing, notes: s.notes, sec: (Date.now() - t0) / 1000 }));
