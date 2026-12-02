// Which stored instance of an item's family to pose next (Anthony, 2026-12-02 03:00: "I don't think a retry
// should repeat the same problem"). An item poses its family's bank problem (seed 0) and its stored instances
// (seeds 1..stored; interfaces/src/engine/compile.ts posedFamily). The next one is drawn at random from those
// the player has not been shown yet; once every one has been shown, the one shown longest ago comes back.
// `seen` lists the seeds shown so far, oldest first, each once (GameState.seen, recordSeen).

export function pickSeed(stored: number | undefined, seen: readonly number[], random: () => number = Math.random): number {
  const all = Array.from({ length: (stored ?? 0) + 1 }, (_, k) => k);
  const fresh = all.filter((s) => !seen.includes(s));
  if (fresh.length) return fresh[Math.floor(random() * fresh.length)];
  return seen.find((s) => all.includes(s)) ?? 0;
}
