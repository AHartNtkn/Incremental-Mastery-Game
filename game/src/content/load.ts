// Content selection. The real 4th-grade package is picked up automatically
// once content/grade4/dag.json exists; items come from
// interfaces/src/grade4/index.ts as they land, with placeholders for the
// rest. `?content=stub` forces the stub.

import type { ContentPackage, DagFile } from "./schema";
import { STUB } from "./stub";
import { fallbackItems } from "./fallback";

const dagFiles = import.meta.glob("../../../content/grade4/dag.json", { import: "default" });
const modules = import.meta.glob("../../../interfaces/src/grade4/index.ts");

export async function loadContent(): Promise<{ pkg: ContentPackage; note?: string }> {
  const want = new URLSearchParams(location.search).get("content");
  const dagLoader = Object.values(dagFiles)[0];
  const modLoader = Object.values(modules)[0];
  if (want === "stub" || !dagLoader) return { pkg: STUB };
  try {
    const dag = (await dagLoader()) as DagFile;
    const mod = modLoader ? ((await modLoader()) as { CATALOG?: ContentPackage["catalog"]; ITEMS?: ContentPackage["items"]; show?: ContentPackage["show"] }) : {};
    const items = mod.ITEMS ?? {};
    const fallback = fallbackItems(dag, (id) => !!items[id]);
    const total = Object.keys(dag.items ?? {}).length, placeholders = Object.keys(fallback.items).length;
    const pkg: ContentPackage = {
      dag, catalog: mod.CATALOG ?? fallback.catalog, items, show: mod.show, fallback,
      label: `4th grade, build ${String(dag.built ?? dag.build ?? "?").slice(0, 10)}`,
    };
    const note = placeholders
      ? `${placeholders} of ${total} problem types are placeholders (a fixed typed example) until their interfaces land.`
      : undefined;
    return { pkg, note };
  } catch (e) {
    return { pkg: STUB, note: `Couldn't load the 4th-grade content (${(e as Error).message}); running the stub.` };
  }
}
