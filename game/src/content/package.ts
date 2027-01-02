// One subject's content package, assembled the same way for every subject, the stub included: its DAG
// (content/<subject>/dag.json; the stub's is game/test-fixtures/stub/dag.json), its skills' problems
// (content/<subject>/problems/<skill id>.json), the components they are played on (interfaces/src/library/index.ts), its
// puzzles (interfaces/src/<subject>/puzzles.ts), its players, its facts' words, the drawings some facts are asked with (content/<subject>/figures.json) and its town files (game/content/<subject>/, authored;
// game/TOWN.md) and its coin schedule (game/content/<subject>/coin-schedule.json). Nothing here names a subject.

import type { CoinSchedule } from "../core/coin-schedule";
import { minutesOf } from "../core/pace";
import { deadlocked, onBoard, skillsTaken, type BoardSet, type ProblemSet } from "../../../interfaces/src/library/problems";
import type { Puzzle } from "../../../interfaces/src/library/puzzle";
import type { Kinds } from "../../../interfaces/src/library/table";
import type { CardWords, ContentPackage, DagFile, Lesson, Players, TownFiles } from "./schema";
import { townOf } from "./town";
import { monumentNeeds } from "./monuments";
import { normalize } from "./schema";
import { deckOf } from "../core/cards";

/** What a subject brings besides its DAG and town. */
export type SubjectParts = {
  /** Its skills' problems, one set a skill. */
  problems?: (ProblemSet | BoardSet)[];
  kinds?: Kinds;
  players?: Players;
  cards?: CardWords;
  figures?: ContentPackage["figures"];
  puzzles?: Record<string, Puzzle>;
};

/** Each skill's problems with what the game works out from them. */
export function lessonsOf(dag: DagFile, parts: SubjectParts): Record<string, Lesson> {
  const nodes = new Map(dag.nodes.map((n) => [n.id, n])), kinds = parts.kinds ?? {};
  const before = (id: string, out = new Set<string>()): Set<string> => {
    for (const p of nodes.get(id)?.prereqs ?? []) if (!out.has(p)) { out.add(p); before(p, out); }
    return out;
  };
  const out: Record<string, Lesson> = {};
  for (const set of parts.problems ?? []) {
    if (!nodes.has(set.skill)) throw new Error(`there are problems for ${set.skill}, which is no skill of the DAG`);
    if (!set.pool.length) throw new Error(`${set.skill}: it has no hard problems, so it can't be tested`);
    if (!parts.players) throw new Error(`${dag.subject}: its players.json is missing, so no problem's time can be predicted (game/README.md)`);
    const known = before(set.skill).add(set.skill);
    out[set.skill] = { set, after: (onBoard(set) ? set.after ?? [] : skillsTaken(kinds, set)).filter((s) => !known.has(s)), minutes: minutesOf(set, parts.players.wordsPerMinute) };
  }
  return out;
}

export function assemble(subject: string, dag: DagFile, parts: SubjectParts, town?: TownFiles, schedule?: CoinSchedule & { subject?: string }, label?: string): { pkg: ContentPackage; notes: string[] } {
  const pkg: ContentPackage = {
    dag, lessons: lessonsOf(dag, parts), kinds: parts.kinds ?? {}, players: parts.players, cards: parts.cards, figures: parts.figures, puzzles: parts.puzzles ?? {},
    // A schedule built for another DAG's subject is not this one's (game review 19 F2: never computed at load).
    schedule: schedule && schedule.subject === dag.subject ? schedule : undefined,
    town,
    label: label ?? `${dag.subject ?? subject}, build ${String(dag.built ?? dag.build ?? "?").slice(0, 10)}`,
  };
  const notes: string[] = [];
  // Every skill has a plot, or the town refuses (src/content/town.ts); a monument whose puzzle is missing, or uses
  // what is no skill of this subject, refuses here too, before the town is drawn.
  const nodes = normalize(pkg), t = townOf(nodes, pkg.town ?? {});
  for (const m of t.monuments) monumentNeeds(m, pkg.puzzles!, nodes);
  // deckOf refuses a fact with no words; and a fact with no place in the town could never be learned
  const placed = new Set(Object.values(t.cards).flatMap((p) => Object.keys(p.at)));
  const homeless = deckOf(pkg).filter((c) => !placed.has(c.id)).map((c) => c.id);
  if (homeless.length) throw new Error(`town layout.json has no place for ${homeless.length} card(s): ${homeless.slice(0, 5).join(", ")}`);
  // A skill with no problems can't be taught yet, and is not offered.
  const taught = nodes.filter((n) => n.taught).length;
  if (taught < nodes.length) notes.push(`${taught} of ${nodes.length} skills have problems so far.`);
  // Skills that wait for each other never come up; the rest of the course is played without them.
  const stuck = deadlocked(Object.fromEntries(nodes.map((n) => [n.id, [...n.prereqs, ...n.after]])));
  if (stuck.length) notes.push(`These skills can't unlock, because their problems need each other's skills or later ones: ${stuck.join(", ")}.`);
  // The game reports how many buildings are still placeholders (game/TOWN.md "Placeholders").
  const placeholders = nodes.filter((n) => !pkg.town?.art?.[`buildings/${n.id}/building`]).length;
  if (placeholders) notes.push(`${placeholders} of ${nodes.length} buildings are still placeholders.`);
  if (!pkg.schedule) notes.push(`No monument prices are derived for ${subject} yet (docs/theory/161): its monuments are not for sale.`);
  return { pkg, notes };
}
