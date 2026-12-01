// The stub's content package, assembled synchronously like any subject's (src/content/package.ts) from its
// item module (stub.ts) and its data in game/test-fixtures/stub/. The core tests read it.

import dag from "../../test-fixtures/stub/dag.json";
import layout from "../../test-fixtures/stub/town/layout.json";
import schedule from "../../test-fixtures/stub/coin-schedule.json";
import type { ContentPackage, DagFile, TownFiles } from "./schema";
import { assemble } from "./package";
import { artOf } from "./art";
import { STUB_LABEL, STUB_MODULE } from "./stub";

export const STUB: ContentPackage = assemble("stub", dag as unknown as DagFile, STUB_MODULE, { layout, buildings: Object.fromEntries(Object.entries(import.meta.glob("../../test-fixtures/stub/town/buildings/*/building.json", { import: "default", eager: true })).map(([p, v]) => [p.split("/").at(-2)!, v])), art: artOf(import.meta.glob("../../test-fixtures/stub/town/**/*.svg", { query: "?raw", import: "default", eager: true }) as Record<string, string>) } as TownFiles, schedule as never, STUB_LABEL).pkg;
