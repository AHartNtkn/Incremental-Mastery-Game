// The subjects the game's per-subject stages run on (game/pipeline.json reference-path and coin-schedule):
// every content/<subject>/dag.json the dag stage has written.
// Each subject's game files are written in game/content/<subject>/. Nothing here names a real subject, so a
// new subject's DAG is picked up by the next run with no change to the game (design.md A10 "Content is data").

import { existsSync, readdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

export const GAME = join(dirname(fileURLToPath(import.meta.url)), "..");
const REPO = join(GAME, "..");

/** A subject: its DAG, its game folder, its items (the interfaces stage's items.json) and its puzzle module
 *  (exporting PUZZLES), each when it has one. */
export type Subject = { subject: string; dag: string; dir: string; items?: string; puzzles?: string };

/** Every subject with a DAG, sorted by name. */
export function subjects(): Subject[] {
  const real = readdirSync(join(REPO, "content")).filter((s) => existsSync(join(REPO, "content", s, "dag.json"))).sort();
  return real.map((s) => {
    const items = join(REPO, "interfaces", "src", s, "items.json"), puzzles = join(REPO, "interfaces", "src", s, "puzzles.ts");
    return { subject: s, dag: join(REPO, "content", s, "dag.json"), dir: join(GAME, "content", s), items: existsSync(items) ? items : undefined, puzzles: existsSync(puzzles) ? puzzles : undefined };
  });
}
