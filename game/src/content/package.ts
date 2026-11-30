// One subject's content package, assembled the same way for every subject, the stub included: its DAG
// (content/<subject>/dag.json, the dag stage; the stub's is game/content/stub/dag.json), its item modules
// (interfaces/src/<subject>/index.ts; the stub's are src/content/stub.ts), its town file
// (game/content/<subject>/town.json, authored) and its coin schedule (game/content/<subject>/coin-schedule.json,
// the game pipeline's coin-schedule stage). Nothing here names a subject.

import type { CoinSchedule } from "../core/coin-schedule";
import type { ContentPackage, DagFile, TownFile } from "./schema";
import { fallbackItems } from "./fallback";
import { townOf } from "./town";
import { monumentNeeds } from "./monuments";
import { normalize } from "./schema";

export type ItemModule = { CATALOG?: ContentPackage["catalog"]; ITEMS?: ContentPackage["items"]; show?: ContentPackage["show"] };

export function assemble(subject: string, dag: DagFile, mod: ItemModule, town?: TownFile, schedule?: CoinSchedule & { subject?: string }, label?: string): { pkg: ContentPackage; notes: string[] } {
  const items = mod.ITEMS ?? {};
  const fallback = fallbackItems(dag, (id) => !!items[id]);
  const pkg: ContentPackage = {
    dag, catalog: mod.CATALOG ?? fallback.catalog, items, show: mod.show, fallback,
    // A schedule built for another DAG's subject is not this one's (game review 19 F2: never computed at load).
    schedule: schedule && schedule.subject === dag.subject ? schedule : undefined,
    town: town && town.subject === dag.subject ? town : undefined,
    label: label ?? `${dag.subject ?? subject}, build ${String(dag.built ?? dag.build ?? "?").slice(0, 10)}`,
  };
  const notes: string[] = [];
  const total = Object.keys(dag.items ?? {}).length, placeholders = Object.keys(fallback.items).length;
  if (placeholders) notes.push(`${placeholders} of ${total} problem types are placeholders (a fixed typed example) until their interfaces land.`);
  if (!pkg.town) notes.push(`No town is authored for ${subject} (game/content/${subject}/town.json): every building is on the stopgap spiral.`);
  else {
    const nodes = normalize(pkg), t = townOf(nodes, pkg.town), off = t.unplaced.length;
    // A monument whose puzzle's moves name no unit of this subject refuses here, before the town is drawn.
    for (const m of t.monuments) monumentNeeds(m, pkg.catalog, nodes);
    if (off) notes.push(`${off} of ${nodes.length} buildings have no place in game/content/${subject}/town.json yet and stand on the stopgap spiral.`);
  }
  if (!pkg.schedule) notes.push(`No coin schedule is built for ${subject} yet (python3 procedure/pipeline.py run game coin-schedule): only workshop openings are offered.`);
  return { pkg, notes };
}
