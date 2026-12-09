// One subject's content package, assembled the same way for every subject, the stub included: its DAG
// (content/<subject>/dag.json, the dag stage; the stub's is game/test-fixtures/stub/dag.json), its items (each
// skill's problems posed on its library component: interfaces/src/<subject>/items.json, the interfaces stage, and
// interfaces/src/library), its rules, its puzzles (interfaces/src/<subject>/puzzles.ts), its items' par
// (content/<subject>/procedure/durations.out.json, the durations stage), its town files (game/content/<subject>/town/,
// authored; game/TOWN.md) and its coin schedule (game/content/<subject>/coin-schedule.json, the game pipeline's
// coin-schedule stage). Nothing here names a subject.

import type { CoinSchedule } from "../core/coin-schedule";
import type { ItemPar } from "../core/pace";
import type { Rules } from "../../../interfaces/src/engine/rules";
import type { AnyDef } from "../../../interfaces/src/library/framework";
import type { ItemRecord, SkillItem } from "../../../interfaces/src/library/item";
import type { Puzzle } from "../../../interfaces/src/library/puzzle";
import type { ContentPackage, DagFile, TownFiles } from "./schema";
import { townOf } from "./town";
import { monumentNeeds } from "./monuments";
import { normalize } from "./schema";

/** What a subject brings besides its DAG and town: its items as the interfaces stage wrote them, its component
 *  library, its rules, its puzzles and its items' par. */
export type SubjectParts = {
  items?: { items?: Record<string, ItemRecord> };
  library?: Record<string, AnyDef>;
  rules?: Rules;
  puzzles?: Record<string, Puzzle<any>>;
  par?: Record<string, ItemPar>;
};

/** Each skill's item, ready to play: its record with its component from the library and its checker from the
 *  DAG. A skill whose component or checker is missing is refused: the interfaces stage only poses a skill on its
 *  component, and the dag stage names every skill's checker. */
export function itemsOf(dag: DagFile, parts: SubjectParts): Record<string, SkillItem> {
  const lib = parts.library ?? {};
  const find = (skill: string) => lib[skill];
  const nodes = new Map(dag.nodes.map((n) => [n.id, n]));
  const out: Record<string, SkillItem> = {};
  for (const [id, r] of Object.entries(parts.items?.items ?? {})) {
    const def = lib[r.component], checker = nodes.get(id)?.produces;
    if (!nodes.has(id)) throw new Error(`item ${id} is for no skill of the DAG`);
    if (!def) throw new Error(`item ${id}: its component ${r.component} is not in the library`);
    if (!checker) throw new Error(`item ${id}: the DAG names no checker (produces) for it`);
    out[id] = { ...r, def, lib: find, checker };
  }
  return out;
}

export function assemble(subject: string, dag: DagFile, parts: SubjectParts, town?: TownFiles, schedule?: CoinSchedule & { subject?: string }, label?: string): { pkg: ContentPackage; notes: string[] } {
  const items = itemsOf(dag, parts);
  if (Object.keys(items).length && !parts.rules) throw new Error(`${subject}: its rules did not load, so no attempt can be judged`);
  const pkg: ContentPackage = {
    dag, items, rules: parts.rules, par: parts.par, puzzles: parts.puzzles ?? {},
    // A schedule built for another DAG's subject is not this one's (game review 19 F2: never computed at load).
    schedule: schedule && schedule.subject === dag.subject ? schedule : undefined,
    town,
    label: label ?? `${dag.subject ?? subject}, build ${String(dag.built ?? dag.build ?? "?").slice(0, 10)}`,
  };
  const notes: string[] = [];
  // Every skill has a plot, or the town refuses (src/content/town.ts); a monument whose puzzle is missing, or whose
  // components are no skill of this subject, refuses here too, before the town is drawn.
  const nodes = normalize(pkg), t = townOf(nodes, pkg.town ?? {});
  for (const m of t.monuments) monumentNeeds(m, pkg.puzzles!, nodes);
  // A skill with no item can't be taught yet, and is not offered (design.md: "A subject isn't finished until every
  // one of its skills has its component in the library").
  const taught = nodes.filter((n) => n.item).length;
  if (taught < nodes.length) notes.push(`${taught} of ${nodes.length} skills have problems on their components so far.`);
  // The game reports how many buildings are still placeholders (game/TOWN.md "Placeholders").
  const placeholders = nodes.filter((n) => !pkg.town?.art?.[`buildings/${n.id}/building`]).length;
  if (placeholders) notes.push(`${placeholders} of ${nodes.length} buildings are still placeholders.`);
  if (!pkg.schedule) notes.push(`No coin prices are derived for ${subject} yet (docs/theory/161): coins are not offered.`);
  return { pkg, notes };
}
