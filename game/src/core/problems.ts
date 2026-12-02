// Which stored problem of an item's family to pose next (note 129 §3). An item poses its family's bank
// problem (seed 0) and its stored instances (seeds 1..stored; interfaces/src/engine/compile.ts posedFamily),
// all built ahead and gated; nothing is generated during play. A problem the player has not met is posed
// first, drawn at random (Anthony, 2026-12-02 03:00: "I don't think a retry should repeat the same problem");
// once every one has been met, the one the player is least likely to recall now, by the game's memory model
// applied to each problem (Anthony, 14:27: "if the last time a player saw a problem was a month ago, it's
// highly unlikely that they remember that problem"; 14:28: "We're literally modeling forgetting curves").
import { recall, type UnitMem } from "./memory";
import { MAX_GUESS } from "../../../interfaces/src/engine/presentation";

export function pickSeed(stored: number | undefined, met: Readonly<Record<number, UnitMem>>, t: number, random: () => number = Math.random): number {
  const all = Array.from({ length: (stored ?? 0) + 1 }, (_, k) => k);
  const fresh = all.filter((s) => !met[s]);
  if (fresh.length) return fresh[Math.floor(random() * fresh.length)];
  let best = 0, low = Infinity;
  for (const s of all) {
    const r = recall(met[s].s, t - met[s].last);
    if (r < low) { low = r; best = s; }
  }
  return best;
}

/** The seeds of one scored posing (theory/129 §3): the least-recalled problem, and while the product of the
 *  recalls of those taken exceeds `bound`, the next least-recalled. An unmet problem (recall 0) ends it, so
 *  while one is left a single problem is posed. A pass needs every one, and recalling one problem does not
 *  recall another, so a player passes them all from memory with the product of their recalls. */
export function scoredSeeds(stored: number | undefined, met: Readonly<Record<number, UnitMem>>, t: number, bound: number, random: () => number = Math.random): number[] {
  const left: Record<number, UnitMem> = { ...met }, out: number[] = [];
  let product = 1;
  for (let k = 0; k <= (stored ?? 0); k++) {
    const s = pickSeed(stored, left, t, random);
    if (out.includes(s)) break;
    out.push(s);
    product *= left[s] ? recall(left[s].s, t - left[s].last) : 0;
    if (product <= bound) break;
    left[s] = { s: Number.MAX_VALUE, last: t };
  }
  return out;
}

/** How many stored problems a scored posing of an item needs now (scoredSeeds at MAX_GUESS): 1 while an unmet
 *  problem is left or for an item with no stored problems. */
export const groupSize = (stored: number | undefined, met: Readonly<Record<number, UnitMem>> | undefined, t: number): number =>
  stored ? scoredSeeds(stored, met ?? {}, t, MAX_GUESS, () => 0).length : 1;
