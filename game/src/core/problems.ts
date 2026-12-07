// Which stored problem of an item to pose next (note 129 §3). A posing is one stored problem, exactly as it was
// made and looked at: nothing is put together during play (P, "A finite set we have seen"; "one problem, one
// result", "The problem writer is free"). An item poses its family's bank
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
