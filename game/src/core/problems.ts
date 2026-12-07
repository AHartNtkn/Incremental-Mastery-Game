// Which stored problem of an item's family to pose next (note 129 §3). An item poses its family's bank
// problem (seed 0) and its stored instances (seeds 1..stored; interfaces/src/engine/compile.ts posedFamily),
// all built ahead and gated; nothing is generated during play. A problem the player has not met is posed
// first, drawn at random (the project lead, 2026-12-02 03:00: "I don't think a retry should repeat the same problem");
// once every one has been met, the one the player is least likely to recall now, by the game's memory model
// applied to each problem (the project lead, 14:27: "if the last time a player saw a problem was a month ago, it's
// highly unlikely that they remember that problem"; 14:28: "We're literally modeling forgetting curves").
// Only problems the player can be posed are drawn from: one with prerequisites of its own waits until the
// player has learned all of them (P, locked, "Made for this skill"; engine/skillfree.ts posable). Each
// function takes the posable seeds as `open`.
import { recall, type UnitMem } from "./memory";
import { MAX_GUESS } from "./constants.generated";
import { memberRate, type Draw } from "../../../interfaces/src/engine/skillfree";

export function pickSeed(stored: number | undefined, met: Readonly<Record<number, UnitMem>>, t: number, open: (seed: number) => boolean, random: () => number = Math.random): number {
  const all = Array.from({ length: (stored ?? 0) + 1 }, (_, k) => k).filter(open);
  const fresh = all.filter((s) => !met[s]);
  if (fresh.length) return fresh[Math.floor(random() * fresh.length)];
  let best = 0, low = Infinity;
  for (const s of all) {
    const r = recall(met[s].s, Math.max(0, t - met[s].last));
    if (r < low) { low = r; best = s; }
  }
  return best;
}

/** The seeds of one posing of an item drawn from its stored problems (theory/136). Each member's answer class
 *  is drawn uniformly from the classes with a problem not yet in the posing, and the member is that class's
 *  least-recalled problem (an unmet one first, at random among them). A player without the skill passes a
 *  member by recalling it (r, the game's memory model, note 129 §3) or else with at most the skill-free rate
 *  of one member (engine/skillfree.ts memberRate: an answer chosen without the skill, or random play), so
 *  members are added until the product of r + (1 − r)·rate is at most `bound`. */
export function scoredSeeds(draw: Draw, met: Readonly<Record<number, UnitMem>>, t: number, bound: number, open: (seed: number) => boolean, random: () => number = Math.random): number[] {
  const out: number[] = [];
  // a step with a declared finite domain is posed whole: every input, each `repeat` times (theory/145 §3), in
  // the order stored, round after round, so the page is the same every time it is posed: nothing is put
  // together during play
  if (draw.whole) {
    const seeds = draw.classes.map((_, s) => s).filter(open);
    for (let k = 0; k < (draw.repeat ?? 1); k++) out.push(...seeds);
    return out;
  }
  let product = 1;
  const r = (s: number) => (met[s] ? recall(met[s].s, Math.max(0, t - met[s].last)) : 0);
  while (product > bound) {
    const avail = [...new Set(draw.classes.filter((_, s) => open(s) && !out.includes(s)))].sort((a, b) => a - b);
    if (!avail.length) break;
    const c = avail[Math.floor(random() * avail.length)];
    const left = draw.classes.map((x, s) => s).filter((s) => draw.classes[s] === c && open(s) && !out.includes(s));
    const low = Math.min(...left.map(r));
    const tied = left.filter((s) => r(s) === low);
    const s = tied[Math.floor(random() * tied.length)];
    const rate = memberRate(draw, avail);
    out.push(s);
    product *= low + (1 - low) * rate;
  }
  return out;
}

/** How many stored problems a scored posing of an item needs now, for the day's minutes (game.ts withGroups):
 *  scoredSeeds' rule with its members taken least-recalled first, whatever their class, as the draw takes
 *  them when its classes fall on the least-recalled problems. */
export function groupSize(draw: Draw | undefined, met: Readonly<Record<number, UnitMem>> | undefined, t: number, open: (seed: number) => boolean): number {
  if (!draw) return 1;
  const seeds = draw.classes.map((_, s) => s).filter(open);
  if (draw.whole) return seeds.length * (draw.repeat ?? 1);
  const r = (s: number) => (met?.[s] ? recall(met[s].s, Math.max(0, t - met[s].last)) : 0);
  const order = seeds.sort((a, b) => r(a) - r(b) || a - b);
  let product = 1, n = 0;
  for (const s of order) {
    if (product <= MAX_GUESS) break;
    const avail = [...new Set(order.slice(n).map((k) => draw.classes[k]))];
    product *= r(s) + (1 - r(s)) * memberRate(draw, avail);
    n++;
  }
  return n;
}
