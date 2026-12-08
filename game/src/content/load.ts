// Content selection. A subject is any folder content/<subject>/ whose pipeline has written
// content/<subject>/dag.json (the dag stage, procedure/dag.py); its item modules are the interfaces
// stage's output interfaces/src/<subject>/index.ts, exporting CATALOG, ITEMS and show; its town is the files of
// game/content/<subject>/town/ (game/TOWN.md) and its coin schedule game/content/<subject>/coin-schedule.json
// (src/content/package.ts). Nothing here names a subject: a new subject is picked up when its dag.json exists.
//   ?content=<subject>  runs that subject.
//   no ?content         runs the only subject with a DAG; with several, the first by name, and says so.
// There is no built-in fallback course: grade 4 is the demo DAG, and a subject that fails to load says why.

import type { DagFile, TownFiles } from "./schema";
import type { CoinSchedule } from "../core/coin-schedule";
import { assemble, type ItemModule } from "./package";
import { artOf, type PngFile } from "./art";
import type { ContentPackage } from "./schema";

type Loader = () => Promise<unknown>;

/** The folder name a path sits in, two levels up from the file: content/<subject>/dag.json -> subject. */
const subjectOf = (path: string) => path.split("/").slice(-2, -1)[0];

const bySubject = (files: Record<string, Loader>) =>
  Object.fromEntries(Object.entries(files).map(([path, load]) => [subjectOf(path), load]));

const DAGS: Record<string, Loader> = bySubject(import.meta.glob("../../../content/*/dag.json", { import: "default" }));
const MODULES: Record<string, Loader> = bySubject(import.meta.glob("../../../interfaces/src/*/index.ts"));
const PUZZLES: Record<string, Loader> = bySubject(import.meta.glob("../../../interfaces/src/*/puzzles.ts"));
// Each subject's town folder, game/content/<subject>/town/ (game/TOWN.md): its JSON files (layout.json, monuments.json,
// buildings/<node>/building.json) and its PNG images, read only for the subject that runs.
const TOWN_JSON = import.meta.glob(["../../content/*/town/*.json", "../../content/*/town/buildings/*/building.json"], { import: "default" });
const TOWN_PNG = import.meta.glob("../../content/*/town/**/*.png", { query: "?sprite", import: "default" });
const townSubject = (path: string) => path.split("/town/")[0].split("/").at(-1)!;
const TOWNS: Record<string, Loader> = {};
for (const path of [...Object.keys(TOWN_JSON), ...Object.keys(TOWN_PNG)]) {
  const subject = townSubject(path);
  TOWNS[subject] ??= async () => {
    const mine = <T,>(files: Record<string, () => Promise<T>>) => Promise.all(Object.entries(files).filter(([p]) => townSubject(p) === subject).map(async ([p, load]) => [p, await load()] as const));
    const json = await mine(TOWN_JSON), png = await mine(TOWN_PNG);
    const top = json.filter(([p]) => !p.includes("/town/buildings/")), buildings = json.filter(([p]) => p.includes("/town/buildings/"));
    return {
      ...Object.fromEntries(top.map(([p, v]) => [p.split("/").at(-1)!.replace(/\.json$/, ""), v])),
      buildings: Object.fromEntries(buildings.map(([p, v]) => [p.split("/").at(-2)!, v])),
      art: artOf(Object.fromEntries(png) as Record<string, PngFile>),
    };
  };
}

const SCHEDULES: Record<string, Loader> = bySubject(import.meta.glob("../../content/*/coin-schedule.json", { import: "default" }));

/** The subjects that have a DAG, sorted by name. */
export const subjects = (): string[] => Object.keys(DAGS).sort();

/** Which subject to run: the one asked for, else the first with a DAG; undefined when there is none to run. */
export function chooseSubject(want: string | null, have: string[]): { subject?: string; note?: string } {
  if (want) return have.includes(want) ? { subject: want } : { note: `No DAG for "${want}" (content/${want}/dag.json).` };
  if (have.length === 0) return { note: "No subject has a DAG yet (content/<subject>/dag.json, the dag stage)." };
  const note = have.length > 1 ? `Running ${have[0]}; also built: ${have.slice(1).join(", ")} (choose with ?content=<subject>).` : undefined;
  return { subject: have[0], note };
}

async function loadSubject(subject: string, dag: Loader, mod: () => Promise<ItemModule>, label?: string) {
  const [d, m, town, schedule] = await Promise.all([
    dag(), mod(), TOWNS[subject]?.(), SCHEDULES[subject]?.(),
  ]);
  return assemble(subject, d as DagFile, m, town as TownFiles | undefined, schedule as (CoinSchedule & { subject?: string }) | undefined, label);
}

const joined = (...parts: (string | undefined)[]) => parts.filter(Boolean).join(" ") || undefined;

export async function loadContent(): Promise<{ pkg: ContentPackage; note?: string }> {
  const { subject, note: chosen } = chooseSubject(new URLSearchParams(location.search).get("content"), subjects());
  if (!subject) throw new Error(chosen);
  const { pkg, notes } = await loadSubject(subject, DAGS[subject], async () => ({
    ...(MODULES[subject] ? ((await MODULES[subject]()) as ItemModule) : {}),
    ...(PUZZLES[subject] ? { PUZZLES: ((await PUZZLES[subject]()) as ItemModule).PUZZLES } : {}),
  }));
  return { pkg, note: joined(chosen, ...notes) };
}
