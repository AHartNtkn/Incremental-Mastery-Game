// Content selection. A subject is any folder content/<subject>/ with a dag.json (procedure/decompose.py); its problems are
// the files of content/<subject>/problems/, played on its components in the library (interfaces/src/library/index.ts);
// its players, its town and its coin schedule are the files of game/content/<subject>/ (src/content/package.ts;
// game/TOWN.md). Nothing here names a subject: a new subject is picked up when its dag.json exists, and a new skill's
// problems when their file does.
//   ?content=<subject>  runs that subject.
//   no ?content         runs the only subject with a DAG; with several, the first by name, and says so.
// There is no built-in fallback course: grade 4 is the demo DAG, and a subject that fails to load says why.

import type { CardWords, DagFile, Players, Sprite, TownFiles } from "./schema";
import type { CoinSchedule } from "../core/coin-schedule";
import { assemble, type SubjectParts } from "./package";
import { artOf } from "./art";
import type { ContentPackage } from "./schema";
import { KINDS } from "../../../interfaces/src/library/index";
import PROBLEMS from "virtual:problems";

type Loader = () => Promise<unknown>;

/** The folder name a path sits in, two levels up from the file: content/<subject>/dag.json -> subject. */
const subjectOf = (path: string) => path.split("/").slice(-2, -1)[0];

const bySubject = (files: Record<string, Loader>) =>
  Object.fromEntries(Object.entries(files).map(([path, load]) => [subjectOf(path), load]));

const DAGS: Record<string, Loader> = bySubject(import.meta.glob("../../../content/*/dag.json", { import: "default" }));
const PUZZLES: Record<string, Loader> = bySubject(import.meta.glob("../../../interfaces/src/*/puzzles.ts"));
const PLAYERS: Record<string, Loader> = bySubject(import.meta.glob("../../content/*/players.json", { import: "default" }));
const CARDS: Record<string, Loader> = bySubject(import.meta.glob("../../content/*/cards.json", { import: "default" }));
const FIGURES: Record<string, Loader> = bySubject(import.meta.glob("../../../content/*/figures.json", { import: "default" }));
// Each subject's town folder, game/content/<subject>/town/ (game/TOWN.md): its JSON files (layout.json, monuments.json,
// buildings/<node>/building.json), its PNG images and its residents' life (life/), read only for the subject that runs.
const TOWN_JSON = import.meta.glob(["../../content/*/town/*.json", "../../content/*/town/buildings/*/building.json"], { import: "default" });
const TOWN_PNG = import.meta.glob("../../content/*/town/**/*.png", { query: "?sprite", import: "default" });
const TOWN_LIFE = import.meta.glob("../../content/*/town/life/{kinds,acts,wild}/*.ts", { import: "default" });
const townSubject = (path: string) => path.split("/town/")[0].split("/").at(-1)!;
const TOWNS: Record<string, Loader> = {};
for (const path of [...Object.keys(TOWN_JSON), ...Object.keys(TOWN_PNG)]) {
  const subject = townSubject(path);
  TOWNS[subject] ??= async () => {
    const mine = <T,>(files: Record<string, () => Promise<T>>) => Promise.all(Object.entries(files).filter(([p]) => townSubject(p) === subject).map(async ([p, load]) => [p, await load()] as const));
    const json = await mine(TOWN_JSON), png = await mine(TOWN_PNG), life = await mine(TOWN_LIFE);
    const named = (folder: string) => Object.fromEntries(life.filter(([p]) => p.includes(`/life/${folder}/`)).map(([p, v]) => [p.split("/").at(-1)!.replace(/\.ts$/, ""), v]));
    const top = json.filter(([p]) => !p.includes("/town/buildings/")), buildings = json.filter(([p]) => p.includes("/town/buildings/"));
    return {
      ...Object.fromEntries(top.map(([p, v]) => [p.split("/").at(-1)!.replace(/\.json$/, ""), v])),
      buildings: Object.fromEntries(buildings.map(([p, v]) => [p.split("/").at(-2)!, v])),
      art: artOf(Object.fromEntries(png) as Record<string, Sprite>),
      life: { kinds: named("kinds"), acts: named("acts"), wild: named("wild") },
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

const joined = (...parts: (string | undefined)[]) => parts.filter(Boolean).join(" ") || undefined;

export async function loadContent(want: string | null): Promise<{ pkg: ContentPackage; note?: string }> {
  const { subject, note: chosen } = chooseSubject(want, subjects());
  if (!subject) throw new Error(chosen);
  const [dag, problems, players, puzzles, town, schedule, cards, figures] = await Promise.all([
    DAGS[subject](), PROBLEMS[subject]?.().then((m) => m.default), PLAYERS[subject]?.(), PUZZLES[subject]?.(), TOWNS[subject]?.(), SCHEDULES[subject]?.(), CARDS[subject]?.(), FIGURES[subject]?.(),
  ]);
  const parts: SubjectParts = {
    problems, kinds: KINDS[subject], players: players as Players | undefined, cards: cards as CardWords | undefined, figures: figures as SubjectParts["figures"],
    puzzles: (puzzles as { PUZZLES?: SubjectParts["puzzles"] } | undefined)?.PUZZLES,
  };
  const { pkg, notes } = assemble(subject, dag as DagFile, parts, town as TownFiles | undefined, schedule as (CoinSchedule & { subject?: string }) | undefined);
  return { pkg, note: joined(chosen, ...notes) };
}
