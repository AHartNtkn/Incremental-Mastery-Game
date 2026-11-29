// The coin schedule of note 85 (Rules S, B) and note 88 §4 (Rule M″, §4d), computed at build time.
//
//   npx tsx tools/coin_schedule.ts <dag.json> <reference.json>      (writes the schedule as JSON on stdout)
//
// Its two inputs are the ones coinSchedule declares (CoinInputs): the reference path, read from the
// reference-path stage's output (`path`, note 90 Rule R), and ℓ_max, the levels each building has, which is
// content: the length of the DAG file's `flourishes` (note 88 §4b). Nothing here is a chosen number; the
// calculation is game/src/core/coin-schedule.ts's coinSchedule, the one function that implements it.

import { readFileSync } from "node:fs";
import { coinSchedule } from "../src/core/coin-schedule";
import type { DagFile } from "../src/content/schema";

if (process.argv[1] && process.argv[1].endsWith("coin_schedule.ts")) {
  const [dagFile, refFile] = process.argv.slice(2);
  if (!dagFile || !refFile) { console.error("usage: npx tsx tools/coin_schedule.ts <dag.json> <reference.json>"); process.exit(2); }
  const dag = JSON.parse(readFileSync(dagFile, "utf8")) as DagFile;
  const ref = JSON.parse(readFileSync(refFile, "utf8"));
  const schedule = coinSchedule({ path: ref.path, levels: dag.flourishes?.length });
  process.stdout.write(JSON.stringify({
    about: "Written by `python3 procedure/pipeline.py run game coin-schedule` (game/tools/coin_schedule.ts calling coinSchedule of game/src/core/coin-schedule.ts on the reference-path stage's `path` and ℓ_max = the DAG file's flourishes); do not edit.",
    subject: dag.subject,
    ...schedule,
  }, null, 1) + "\n");
}
