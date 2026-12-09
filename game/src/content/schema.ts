// The content contract "mastery-dag/1": a subject's DAG file (content/<subject>/dag.json, the dag stage) and
// its items, each skill's problems posed on its library component (interfaces/src/<subject>/items.json, the
// interfaces stage; interfaces/src/library). The game hard-codes no subject content.

import type { Rules } from "../../../interfaces/src/engine/rules";
import { opening } from "../../../interfaces/src/engine/skillfree";
import type { SkillItem } from "../../../interfaces/src/library/item";
import type { Puzzle } from "../../../interfaces/src/library/puzzle";
import type { CoinSchedule } from "../core/coin-schedule";
import type { ItemPar } from "../core/pace";

export type UnitDecl = { title: string; role?: string };

export type DagNode = {
  id: string;
  title: string;
  role?: string;
  /** The skill's own memory unit: its step's unit, or for a composite skill its own id. */
  newUnit: string;
  composite?: boolean;
  /** Covering edges only. */
  prereqs: string[];
  /** K(node): every unit its gate exercises on every route, including the new one. */
  components: string[];
  /** The checker the skill's result is judged by (the step library's own name). */
  produces?: string;
  minutes?: { lesson?: number; review?: number };
  est_minutes?: { lesson?: number; review?: number };
};

export type DagFile = {
  schema: string;
  subject: string;
  built?: string;
  build?: string;
  base?: unknown;
  /** Steps that are no unit (procedure/dag.py; theory/137): committed where they occur, introduced by no node. */
  local?: string[];
  units?: Record<string, UnitDecl>;
  nodes: DagNode[];
  capstone?: unknown;
};

/** One of a building's upgrades (buildings/<node>/building.json): its id, which names its image beside it
 *  (buildings/<node>/<id>.png), and its icon and name in the shop. */
export type Flourish = { id: string; icon: string; name: string };
export type Point = { x: number; y: number };

/** A sprite: one PNG image (its URL) and its width and height in town units (src/content/art.ts), drawn with its
 *  centre at its anchor (a plot, the hall); the ground repeats as a tile of that size. */
export type Sprite = { src: string; width: number; height: number };

/** layout.json: where the hall and each node's plot stand (plots keyed by node id), and how a
 *  building grows with its research (drawn at scale base + step × growth). */
export type Layout = { hall?: Point; plots?: Record<string, Point>; growth?: { base: number; step: number } };

/** buildings/<node>/building.json: the building's own upgrades (design.md A8: twelve, which the player buys in
 *  any order; every building has the same number), and where an upgrade with no image shows its icon, in the
 *  order bought. */
export type BuildingFile = { upgrades?: Flourish[]; spots?: Point[] };

/** A subject's town (game/TOWN.md): layout.json, monuments.json and each building's building.json (by node id)
 *  from game/content/<subject>/town/, each optional, and its PNG images by path under town/ without ".png"
 *  (scenery/<part>, buildings/<node>/building and buildings/<node>/<upgrade id>, monuments/<id>). Art it leaves out comes from game/content/town-defaults/;
 *  every skill needs a plot in layout.json (game/tools/place_plots.py). Chosen inputs, the town's art (design.md "The town is
 *  the screen": the layout and the art are ours), never derived from learner data. */
export type TownFiles = { layout?: Layout; buildings?: Record<string, BuildingFile>; monuments?: Monument[]; art?: Record<string, Sprite> };

/** A monument and its one puzzle (note 88 §4c), named by id. The puzzle is a chosen input (note 76 §4 item 5),
 *  written as a module of the subject (interfaces/src/<subject>/puzzles.ts) that declares its move set. The
 *  units those moves use, and so when the monument opens, are derived from them (src/content/monuments.ts),
 *  never written here. */
export type Monument = Point & { id: string; puzzle: string };

/** What the game needs from a content package. */
export type ContentPackage = {
  dag: DagFile;
  /** Each skill's item, by skill id: its problems posed on its library component. */
  items: Record<string, SkillItem>;
  /** The subject's rules, which judge every attempt; present whenever there are items. */
  rules?: Rules;
  /** Each item's par (procedure/durations.py item_par, durations.out.json), by skill id. */
  par?: Record<string, ItemPar>;
  /** The coin schedule calculated for this content (core/coin-schedule.ts; docs/theory/161). Absent until
   *  it is; then no coin side is shown. */
  schedule?: CoinSchedule;
  /** The subject's town (game/content/<subject>/town/), if any of it is authored. */
  town?: TownFiles;
  /** The subject's puzzles by id (interfaces/src/<subject>/puzzles.ts, PUZZLES), each held by one monument. */
  puzzles?: Record<string, Puzzle<any>>;
  label: string;
};

/** The normalized node the game uses. */
export type Node = {
  id: string;
  title: string;
  unit: string;
  prereqs: string[];
  components: string[];
  /** The skill's item, when it has one: its lesson and its reviews pose that item's problems. A skill with no
   *  item yet can't be taught, and is not offered. */
  item?: string;
  /** Where none of the item's problems can be posed with the skill's prerequisites alone (a choice whose every
   *  problem serves some other step, design.md A5): the sets of skills one of which must also be learned before
   *  the lesson opens, from its problems' own prerequisites (engine/skillfree.ts opening). */
  opens?: string[][];
  /** The skill's lesson and review in standard minutes (the DAG's `minutes`, from the durations stage), when the
   *  course gives both: what skill prices are computed from (core/economy.ts). */
  minutes?: { lesson: number; review: number };
};

export function normalize(pkg: ContentPackage): Node[] {
  const nodes = pkg.dag.nodes.map((n): Node => {
    const item = pkg.items[n.id] ? n.id : undefined;
    const opens = item ? opening(pkg.items[item].draw) : undefined;
    return {
      id: n.id, title: n.title, unit: n.newUnit, prereqs: n.prereqs ?? [], components: n.components?.length ? n.components : [n.newUnit],
      ...(item ? { item } : {}), ...(opens ? { opens } : {}),
      ...(n.minutes?.lesson && n.minutes?.review ? { minutes: { lesson: n.minutes.lesson, review: n.minutes.review } } : {}),
    };
  });
  const ids = new Set(nodes.map((n) => n.id));
  for (const n of nodes) {
    for (const p of n.prereqs) if (!ids.has(p)) throw new Error(`node ${n.id}: unknown prerequisite ${p}`);
    for (const p of (n.opens ?? []).flat()) if (!ids.has(p)) throw new Error(`node ${n.id}: a problem needs unknown skill ${p}`);
  }
  return nodes;
}
