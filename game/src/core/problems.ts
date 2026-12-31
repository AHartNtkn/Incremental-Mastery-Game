// Which of a skill's hard problems to pose next (design.md A5 "Which problem comes up"; note 129 §3). A posing is one
// problem of its pool, exactly as it was made and looked at (procedure/content-creation.md "A finite set we have seen").
// A problem the player has not met is posed first, drawn at random; once every one has been met, the one the player is
// least likely to recall now, by the game's memory model applied to each problem.
import { recall, type UnitMem } from "./memory";

export function pickProblem(pool: string[], met: Readonly<Record<string, UnitMem>>, t: number, random: () => number = Math.random): string {
  const fresh = pool.filter((id) => !met[id]);
  if (fresh.length) return fresh[Math.floor(random() * fresh.length)];
  let best = pool[0], low = Infinity;
  for (const id of pool) {
    const r = recall(met[id].s, Math.max(0, t - met[id].last));
    if (r < low) { low = r; best = id; }
  }
  return best;
}
