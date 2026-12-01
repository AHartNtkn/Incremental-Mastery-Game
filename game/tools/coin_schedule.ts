// The coin schedule of note 85 (Rules S, B) and note 88 §4 (Rule M″, §4d), computed at build time.
//
//   npx tsx tools/coin_schedule.ts      (writes game/content/<subject>/coin-schedule.json for every subject with
//                                         a DAG, tools/subjects.ts)
//
// Its two inputs are the ones coinSchedule declares (CoinInputs): the reference path, read from the
// reference-path stage's output game/content/<subject>/reference.json (`path`, note 90 Rule R), and ℓ_max, the
// levels each building has, which is content: the length of `levels` in the subject's
// game/content/<subject>/town/upgrades.json (note 88 §4b). A subject with no upgrades file has no levels, and coinSchedule
// offers the openings only and names what is missing. Nothing here is a chosen number; the calculation is
// game/src/core/coin-schedule.ts's coinSchedule, the one function that implements it.

import { existsSync, readFileSync, writeFileSync } from "node:fs";
import { join } from "node:path";
import { coinSchedule } from "../src/core/coin-schedule";
import type { DagFile, Upgrades } from "../src/content/schema";
import { subjects } from "./subjects";

if (process.argv[1] && process.argv[1].endsWith("coin_schedule.ts")) {
  for (const { dag, dir } of subjects()) {
    const { subject } = JSON.parse(readFileSync(dag, "utf8")) as DagFile;
    const ref = JSON.parse(readFileSync(join(dir, "reference.json"), "utf8"));
    const upgradesFile = join(dir, "town", "upgrades.json");
    const upgrades = existsSync(upgradesFile) ? (JSON.parse(readFileSync(upgradesFile, "utf8")) as Upgrades) : undefined;
    const schedule = coinSchedule({ path: ref.path, levels: upgrades?.levels?.length });
    writeFileSync(join(dir, "coin-schedule.json"), JSON.stringify({
      about: "Written by `python3 procedure/pipeline.py run game coin-schedule` (game/tools/coin_schedule.ts calling coinSchedule of game/src/core/coin-schedule.ts on the reference-path stage's `path` and ℓ_max = the levels of the subject's town/upgrades.json); do not edit.",
      subject,
      ...schedule,
    }, null, 1) + "\n");
  }
}
