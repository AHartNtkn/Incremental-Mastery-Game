// The coin schedule of note 85 (Rules S, B) and note 88 §4 (Rule M″, §4d), computed at build time.
//
//   npx tsx tools/coin_schedule.ts      (writes game/content/<subject>/coin-schedule.json for every subject with
//                                         a DAG, tools/subjects.ts)
//
// Its two inputs are the ones coinSchedule declares (CoinInputs): the reference path, read from the
// reference-path stage's output game/content/<subject>/reference.json (`path`, note 90 Rule R), and ℓ_max, the
// levels each building has, which is content: the length of the town file's `flourishes`
// (game/content/<subject>/town.json, note 88 §4b). A subject with no town file has no levels, and coinSchedule
// offers the openings only and names what is missing. Nothing here is a chosen number; the calculation is
// game/src/core/coin-schedule.ts's coinSchedule, the one function that implements it.

import { existsSync, readFileSync, writeFileSync } from "node:fs";
import { join } from "node:path";
import { coinSchedule } from "../src/core/coin-schedule";
import type { DagFile, TownFile } from "../src/content/schema";
import { subjects } from "./subjects";

if (process.argv[1] && process.argv[1].endsWith("coin_schedule.ts")) {
  for (const { dag, dir } of subjects()) {
    const { subject } = JSON.parse(readFileSync(dag, "utf8")) as DagFile;
    const ref = JSON.parse(readFileSync(join(dir, "reference.json"), "utf8"));
    const townFile = join(dir, "town.json");
    const town = existsSync(townFile) ? (JSON.parse(readFileSync(townFile, "utf8")) as TownFile) : undefined;
    const schedule = coinSchedule({ path: ref.path, levels: town?.flourishes?.length });
    writeFileSync(join(dir, "coin-schedule.json"), JSON.stringify({
      about: "Written by `python3 procedure/pipeline.py run game coin-schedule` (game/tools/coin_schedule.ts calling coinSchedule of game/src/core/coin-schedule.ts on the reference-path stage's `path` and ℓ_max = the town file's flourishes); do not edit.",
      subject,
      ...schedule,
    }, null, 1) + "\n");
  }
}
