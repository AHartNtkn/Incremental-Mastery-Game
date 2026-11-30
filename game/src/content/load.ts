// Content selection. A subject is any folder content/<subject>/ whose pipeline has written
// content/<subject>/dag.json (the dag stage, procedure/dag.py); its item modules are the interfaces
// stage's output interfaces/src/<subject>/index.ts, exporting CATALOG, ITEMS and show. Nothing here
// names a subject: a new subject is picked up when its dag.json exists.
//   ?content=<subject>  runs that subject; ?content=stub runs the built-in stub.
//   no ?content         runs the only subject with a DAG; with several, the first by name, and says so.

import type { ContentPackage, DagFile } from "./schema";
import { STUB } from "./stub";
import { fallbackItems } from "./fallback";

type Loader = () => Promise<unknown>;
type ItemModule = { CATALOG?: ContentPackage["catalog"]; ITEMS?: ContentPackage["items"]; show?: ContentPackage["show"] };

/** The folder name a path sits in, two levels up from the file: content/<subject>/dag.json -> subject. */
const subjectOf = (path: string) => path.split("/").slice(-2, -1)[0];

const bySubject = (files: Record<string, Loader>) =>
  Object.fromEntries(Object.entries(files).map(([path, load]) => [subjectOf(path), load]));

const DAGS: Record<string, Loader> = bySubject(import.meta.glob("../../../content/*/dag.json", { import: "default" }));
const MODULES: Record<string, Loader> = bySubject(import.meta.glob("../../../interfaces/src/*/index.ts"));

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

export async function loadContent(): Promise<{ pkg: ContentPackage; note?: string }> {
  const { subject, note: chosen } = chooseSubject(new URLSearchParams(location.search).get("content"), subjects());
  if (!subject) return { pkg: STUB, note: chosen };
  try {
    const dag = (await DAGS[subject]()) as DagFile;
    const mod = MODULES[subject] ? ((await MODULES[subject]()) as ItemModule) : {};
    const items = mod.ITEMS ?? {};
    const fallback = fallbackItems(dag, (id) => !!items[id]);
    const total = Object.keys(dag.items ?? {}).length, placeholders = Object.keys(fallback.items).length;
    const pkg: ContentPackage = {
      dag, catalog: mod.CATALOG ?? fallback.catalog, items, show: mod.show, fallback,
      label: `${dag.subject ?? subject}, build ${String(dag.built ?? dag.build ?? "?").slice(0, 10)}`,
    };
    const missing = placeholders
      ? `${placeholders} of ${total} problem types are placeholders (a fixed typed example) until their interfaces land.`
      : undefined;
    const note = [chosen, missing].filter(Boolean).join(" ") || undefined;
    return { pkg, note };
  } catch (e) {
    return { pkg: STUB, note: `Couldn't load ${subject} (${(e as Error).message}); running the stub.` };
  }
}
