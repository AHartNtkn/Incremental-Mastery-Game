// Content selection. A subject is any folder content/<subject>/ whose pipeline has written
// content/<subject>/dag.json (the dag stage, procedure/dag.py); its item modules are the interfaces
// stage's output interfaces/src/<subject>/index.ts, exporting CATALOG, ITEMS and show; its town is
// game/content/<subject>/town.json and its coin schedule game/content/<subject>/coin-schedule.json
// (src/content/package.ts). Nothing here names a subject: a new subject is picked up when its dag.json exists.
//   ?content=<subject>  runs that subject; ?content=stub runs the built-in stub.
//   no ?content         runs the only subject with a DAG; with several, the first by name, and says so.

import type { DagFile, TownFile } from "./schema";
import type { CoinSchedule } from "../core/coin-schedule";
import { STUB_MODULE, STUB_LABEL } from "./stub";
import { assemble, type ItemModule } from "./package";
import type { ContentPackage } from "./schema";

type Loader = () => Promise<unknown>;

/** The folder name a path sits in, two levels up from the file: content/<subject>/dag.json -> subject. */
const subjectOf = (path: string) => path.split("/").slice(-2, -1)[0];

const bySubject = (files: Record<string, Loader>) =>
  Object.fromEntries(Object.entries(files).map(([path, load]) => [subjectOf(path), load]));

const DAGS: Record<string, Loader> = bySubject(import.meta.glob("../../../content/*/dag.json", { import: "default" }));
const MODULES: Record<string, Loader> = bySubject(import.meta.glob("../../../interfaces/src/*/index.ts"));
const STUB_DAG: Loader = () => import("../../content/stub/dag.json").then((m) => m.default);
const TOWNS: Record<string, Loader> = bySubject(import.meta.glob("../../content/*/town.json", { import: "default" }));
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
  return assemble(subject, d as DagFile, m, town as TownFile | undefined, schedule as (CoinSchedule & { subject?: string }) | undefined, label);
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
