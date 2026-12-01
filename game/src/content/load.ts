// Content selection. A subject is any folder content/<subject>/ whose pipeline has written
// content/<subject>/dag.json (the dag stage, procedure/dag.py); its item modules are the interfaces
// stage's output interfaces/src/<subject>/index.ts, exporting CATALOG, ITEMS and show; its town is the files of
// game/content/<subject>/town/ (game/TOWN.md) and its coin schedule game/content/<subject>/coin-schedule.json
// (src/content/package.ts). Nothing here names a subject: a new subject is picked up when its dag.json exists.
//   ?content=<subject>  runs that subject; ?content=stub runs the built-in stub.
//   no ?content         runs the only subject with a DAG; with several, the first by name, and says so.

import type { DagFile, TownFiles } from "./schema";
import type { CoinSchedule } from "../core/coin-schedule";
import { STUB_MODULE, STUB_LABEL } from "./stub";
import { assemble, type ItemModule } from "./package";
import { artOf } from "./art";
import type { ContentPackage } from "./schema";

type Loader = () => Promise<unknown>;

/** The folder name a path sits in, two levels up from the file: content/<subject>/dag.json -> subject. */
const subjectOf = (path: string) => path.split("/").slice(-2, -1)[0];

const bySubject = (files: Record<string, Loader>) =>
  Object.fromEntries(Object.entries(files).map(([path, load]) => [subjectOf(path), load]));

const DAGS: Record<string, Loader> = bySubject(import.meta.glob("../../../content/*/dag.json", { import: "default" }));
const MODULES: Record<string, Loader> = bySubject(import.meta.glob("../../../interfaces/src/*/index.ts"));
const STUB_DAG: Loader = () => import("../../content/stub/dag.json").then((m) => m.default);
// Each subject's town folder, game/content/<subject>/town/ (game/TOWN.md): its JSON files (layout.json, monuments.json,
// buildings/<node>/building.json) and its SVG files, read only for the subject that runs.
const TOWN_JSON = import.meta.glob(["../../content/*/town/*.json", "../../content/*/town/buildings/*/building.json"], { import: "default" });
const TOWN_SVG = import.meta.glob("../../content/*/town/**/*.svg", { query: "?raw", import: "default" });
const townSubject = (path: string) => path.split("/town/")[0].split("/").at(-1)!;
const TOWNS: Record<string, Loader> = {};
for (const path of [...Object.keys(TOWN_JSON), ...Object.keys(TOWN_SVG)]) {
  const subject = townSubject(path);
  TOWNS[subject] ??= async () => {
    const mine = <T,>(files: Record<string, () => Promise<T>>) => Promise.all(Object.entries(files).filter(([p]) => townSubject(p) === subject).map(async ([p, load]) => [p, await load()] as const));
    const json = await mine(TOWN_JSON), svg = await mine(TOWN_SVG);
    const top = json.filter(([p]) => !p.includes("/town/buildings/")), buildings = json.filter(([p]) => p.includes("/town/buildings/"));
    return {
      ...Object.fromEntries(top.map(([p, v]) => [p.split("/").at(-1)!.replace(/\.json$/, ""), v])),
      buildings: Object.fromEntries(buildings.map(([p, v]) => [p.split("/").at(-2)!, v])),
      art: artOf(Object.fromEntries(svg) as Record<string, string>),
    };
  };
}

const SCHEDULES: Record<string, Loader> = bySubject(import.meta.glob("../../content/*/coin-schedule.json", { import: "default" }));

/** The subjects that have a DAG, sorted by name. */
export const subjects = (): string[] => Object.keys(DAGS).sort();

/** Which subject to run: the one asked for, else the first with a DAG; undefined runs the stub. */
export function chooseSubject(want: string | null, have: string[]): { subject?: string; note?: string } {
  if (want === "stub") return {};
  if (want) return have.includes(want) ? { subject: want } : { note: `No DAG for "${want}" (content/${want}/dag.json); running the stub.` };
  if (have.length === 0) return {};
  const note = have.length > 1 ? `Running ${have[0]}; also built: ${have.slice(1).join(", ")} (choose with ?content=<subject>).` : undefined;
  return { subject: have[0], note };
}

async function loadSubject(subject: string, dag: Loader, mod: () => Promise<ItemModule>, label?: string) {
  const [d, m, town, schedule] = await Promise.all([
    dag(), mod(), TOWNS[subject]?.(), SCHEDULES[subject]?.(),
  ]);
  return assemble(subject, d as DagFile, m, town as TownFiles | undefined, schedule as (CoinSchedule & { subject?: string }) | undefined, label);
}

const loadStub = () => loadSubject("stub", STUB_DAG, async () => STUB_MODULE, STUB_LABEL);

const joined = (...parts: (string | undefined)[]) => parts.filter(Boolean).join(" ") || undefined;

export async function loadContent(): Promise<{ pkg: ContentPackage; note?: string }> {
  const { subject, note: chosen } = chooseSubject(new URLSearchParams(location.search).get("content"), subjects());
  if (!subject) {
    const { pkg } = await loadStub();
    return { pkg, note: chosen };
  }
  try {
    const { pkg, notes } = await loadSubject(subject, DAGS[subject], async () => (MODULES[subject] ? ((await MODULES[subject]()) as ItemModule) : {}));
    return { pkg, note: joined(chosen, ...notes) };
  } catch (e) {
    const { pkg } = await loadStub();
    return { pkg, note: `Couldn't load ${subject} (${(e as Error).message}); running the stub.` };
  }
}
