// The stub's content package, assembled synchronously like any subject's (src/content/package.ts) from its
// item module (stub.ts) and its data in game/content/stub/. The core tests read it.

import dag from "../../content/stub/dag.json";
import town from "../../content/stub/town.json";
import schedule from "../../content/stub/coin-schedule.json";
import type { ContentPackage, DagFile, TownFile } from "./schema";
import { assemble } from "./package";
import { STUB_LABEL, STUB_MODULE } from "./stub";

export const STUB: ContentPackage = assemble("stub", dag as unknown as DagFile, STUB_MODULE, town as TownFile, schedule as never, STUB_LABEL).pkg;
