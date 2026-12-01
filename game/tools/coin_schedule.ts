// The coin schedule of note 85 (Rules S, B) and note 88 §4 (Rule M″, §4d), computed at build time.
//
//   npx tsx tools/coin_schedule.ts      (writes game/content/<subject>/coin-schedule.json for every subject with
//                                         a DAG, tools/subjects.ts)
//
// Its two inputs are the ones coinSchedule declares (CoinInputs): the reference path, read from the
// reference-path stage's output game/content/<subject>/reference.json (`path`, note 90 Rule R), and ℓ_max, the
// levels each building has, which is content: the number of upgrades each building has in its
// game/content/<subject>/town/buildings/<node>/building.json, or in game/content/town-defaults/building.json for a
// building with none (note 88 §4b); every building must have the same number. A subject with no building files has no levels, and coinSchedule
// offers the openings only and names what is missing. Nothing here is a chosen number; the calculation is
// game/src/core/coin-schedule.ts's coinSchedule, the one function that implements it.

import { existsSync, readFileSync, writeFileSync } from "node:fs";
import { join } from "node:path";
import { coinSchedule } from "../src/core/coin-schedule";
import type { BuildingFile, DagFile } from "../src/content/schema";
import { subjects } from "./subjects";

/** ℓ_max: the number of upgrades every building of the subject has, or undefined when no building file is authored. */
function levelsPerBuilding(dag: string, dir: string, subject: string): number | undefined {
  const nodes = (JSON.parse(readFileSync(dag, "utf8")) as DagFile).nodes.map((n) => n.id);
  const read = (p: string) => (existsSync(p) ? (JSON.parse(readFileSync(p, "utf8")) as BuildingFile) : undefined);
  const fallback = read(join(import.meta.dirname, "..", "content", "town-defaults", "building.json"));
  const own = nodes.map((id) => read(join(dir, "town", "buildings", id, "building.json")));
  if (!own.some(Boolean)) return undefined;
  const counts = new Set(own.map((b) => (b ?? fallback)?.upgrades?.length ?? 0));
  if (counts.size > 1) throw new Error(`${subject}: buildings have different numbers of upgrades (${[...counts].join(", ")}); every building has ℓ_max (note 88 §4b)`);
  return [...counts][0];
}

if (process.argv[1] && process.argv[1].endsWith("coin_schedule.ts")) {
  for (const { dag, dir } of subjects()) {
    const { subject } = JSON.parse(readFileSync(dag, "utf8")) as DagFile;
    const ref = JSON.parse(readFileSync(join(dir, "reference.json"), "utf8"));
    const schedule = coinSchedule({ path: ref.path, levels: levelsPerBuilding(dag, dir, subject) });
    writeFileSync(join(dir, "coin-schedule.json"), JSON.stringify({
      about: "Written by `python3 procedure/pipeline.py run game coin-schedule` (game/tools/coin_schedule.ts calling coinSchedule of game/src/core/coin-schedule.ts on the reference-path stage's `path` and ℓ_max = the upgrades each building's town/buildings/<node>/building.json lists); do not edit.",
      subject,
      ...schedule,
    }, null, 1) + "\n");
  }
}
