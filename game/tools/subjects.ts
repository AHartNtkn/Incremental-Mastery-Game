// The subjects the game's per-subject stages run on (game/pipeline.json reference-path and coin-schedule):
// every content/<subject>/dag.json the dag stage has written, and the stub's game/content/stub/dag.json.
// Each subject's game files are written in game/content/<subject>/. Nothing here names a real subject, so a
// new subject's DAG is picked up by the next run with no change to the game (decision 2026-11-30 "The town is
// a content file per subject, and the coin stages run for every subject with a DAG").

import { existsSync, readdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

export const GAME = join(dirname(fileURLToPath(import.meta.url)), "..");
const REPO = join(GAME, "..");

/** A subject: its DAG, its game folder, and its item module (exporting CATALOG), when it has one. */
export type Subject = { subject: string; dag: string; dir: string; module?: string };

/** Every subject with a DAG, sorted by name, the stub last. */
export function subjects(): Subject[] {
  const real = readdirSync(join(REPO, "content")).filter((s) => s !== "stub" && existsSync(join(REPO, "content", s, "dag.json"))).sort();
  return [
    ...real.map((s) => {
      const module = join(REPO, "interfaces", "src", s, "index.ts");
      return { subject: s, dag: join(REPO, "content", s, "dag.json"), dir: join(GAME, "content", s), module: existsSync(module) ? module : undefined };
    }),
    { subject: "stub", dag: join(GAME, "content", "stub", "dag.json"), dir: join(GAME, "content", "stub"), module: join(GAME, "src", "content", "stub.ts") },
  ];
}
