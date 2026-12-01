// The stub's content package, assembled synchronously like any subject's (src/content/package.ts) from its
// item module (stub.ts) and its data in game/content/stub/. The core tests read it.

import dag from "../../content/stub/dag.json";
import layout from "../../content/stub/town/layout.json";
import schedule from "../../content/stub/coin-schedule.json";
import type { ContentPackage, DagFile, TownFiles } from "./schema";
import { assemble } from "./package";
import { artOf } from "./art";
import { STUB_LABEL, STUB_MODULE } from "./stub";

export const STUB: ContentPackage = assemble("stub", dag as unknown as DagFile, STUB_MODULE, { layout, buildings: Object.fromEntries(Object.entries(import.meta.glob("../../content/stub/town/buildings/*/building.json", { import: "default", eager: true })).map(([p, v]) => [p.split("/").at(-2)!, v])), art: artOf(import.meta.glob("../../content/stub/town/**/*.svg", { query: "?raw", import: "default", eager: true }) as Record<string, string>) } as TownFiles, schedule as never, STUB_LABEL).pkg;
