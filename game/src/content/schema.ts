// The content contract "mastery-dag/1", agreed with the DAG thread
// (content/grade4/README.md documents the producer side). The game reads a
// DAG file in this shape plus item modules on the interfaces engine; it
// hard-codes no subject content.

import type { Catalog } from "../../../interfaces/src/engine/session";
import type { Item } from "../../../interfaces/src/engine/types";
import { least, opening } from "../../../interfaces/src/engine/skillfree";
import type { Puzzle } from "../../../interfaces/src/engine/puzzle";
import type { CoinSchedule } from "../core/coin-schedule";
import type { Instrument } from "../../../interfaces/src/render/ItemView";
import { STUB_LESSON_MIN, STUB_MIN_PER_UNIT, STUB_REVIEW_MIN } from "../core/constants.generated";

export type UnitDecl = { title: string; role?: string };

export type DagItem = {
  node: string;
  kind: "lesson" | "gate" | "review";
  /** Widget / interface id: selects the view the game draws the item with. */
  format?: string;
  widget?: string;
  params?: Record<string, unknown>;
  status?: "certified" | "provisional";
  /** The item's par in minutes (procedure/durations.py item_par; src/core/pace.ts). */
  par?: { fast: number; careful: number; read?: [number, number]; commit?: Record<string, [number, number]> };
};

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
  lesson?: string[];
  gate?: string[] | Record<string, unknown>;
  review?: string[];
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
  items?: Record<string, DagItem>;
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

/** buildings/<node>/building.json: the building's own upgrades, in level order (note 88 §4b: level 1 opens the
 *  workshop, the first entry, and every later level is one upgrade the player picks in any order; every building
 *  has the same number, ℓ_max), and where an upgrade with no image shows its icon, in the order bought. */
export type BuildingFile = { upgrades?: Flourish[]; spots?: Point[] };

/** A subject's town (game/TOWN.md): layout.json, monuments.json and each building's building.json (by node id)
 *  from game/content/<subject>/town/, each optional, and its PNG images by path under town/ without ".png"
 *  (scenery/<part>, buildings/<node>/building and buildings/<node>/<upgrade id>, monuments/<id>). Art it leaves out comes from game/content/town-defaults/;
 *  every skill needs a plot in layout.json (game/tools/place_plots.py). Chosen inputs, the town's art (decision 2026-11-23
 *  design.md "Philosophy: the player's screen"), never derived from learner data. */
export type TownFiles = { layout?: Layout; buildings?: Record<string, BuildingFile>; monuments?: Monument[]; art?: Record<string, Sprite> };

/** A monument and its one puzzle (note 88 §4c), named by id. The puzzle is a chosen input (note 76 §4 item 5),
 *  written as a module of the subject (interfaces/src/<subject>/puzzles.ts) that declares its move set. The
 *  units those moves use, and so when the monument opens, are derived from them (src/content/monuments.ts),
 *  never written here. */
export type Monument = Point & { id: string; puzzle: string };

/** What the game needs from a content package. */
export type ContentPackage = {
  dag: DagFile;
  catalog: Catalog<any>;
  items: Record<string, Item<any>>;
  /** The coin schedule computed for this content at build time (the game pipeline's coin-schedule stage,
   *  coinSchedule on the reference path and ℓ_max = flourishes.length). Absent until it is built; then only
   *  workshop openings are offered. */
  schedule?: CoinSchedule;
  /** The subject's town (game/content/<subject>/town/), if any of it is authored. */
  town?: TownFiles;
  /** The subject's compiled instrument (its pick and drop laws, boards, fields): compiled items are drawn with
   *  the interfaces' own renderer, ItemView, when it is present. */
  instrument?: Instrument;
  /** Plain-text rendering of an item's state, for the generic view. */
  show?: (itemId: string, s: any) => string;
  /** The subject's puzzles by id (interfaces/src/<subject>/puzzles.ts, PUZZLES), each held by one monument. */
  puzzles?: Record<string, Puzzle<any>>;
  label: string;
};

/** The item and the catalog it runs on. */
export function resolveItem(pkg: ContentPackage, id: string | undefined): { item: Item<any>; catalog: Catalog<any> } | undefined {
  if (!id || !pkg.items[id]) return undefined;
  return { item: pkg.items[id], catalog: pkg.catalog };
}

/** The normalized node the game uses. */
export type Node = {
  id: string;
  title: string;
  unit: string;
  prereqs: string[];
  components: string[];
  lessonItems: string[];
  gateItems: string[];
  reviewItems: string[];
  /** Where none of the lesson's problems can be posed with the skill's prerequisites alone (a choice whose
   *  every problem serves some other step, design.md A5): the sets of skills one of which must also be learned
   *  before the lesson opens, from its problems' own prerequisites (engine/skillfree.ts opening). */
  opens?: string[][];
  /** Standard minutes: τ = U from procedure/durations.py (theory/44); the simulator's formula only when the DAG gives none. */
  lessonMin: number;
  reviewMin: number;
};

export function normalize(pkg: ContentPackage): Node[] {
  const { dag } = pkg;
  const items = dag.items ?? {};
  const itemsOf = (node: string, kind: DagItem["kind"]) => Object.entries(items).filter(([, it]) => it.node === node && it.kind === kind).map(([id]) => id);
  const nodes = dag.nodes.map((n): Node => {
    const unit = n.newUnit;
    // a skill whose DAG lists no items is served by the item its module compiles under the skill's own id
    // (one item per skill, posing the skill's problems: interfaces/scripts/package_items.ts)
    const own = pkg.items[n.id] ? [n.id] : [];
    const listed = Array.isArray(n.gate) ? n.gate : itemsOf(n.id, "gate");
    const gate = listed.length ? listed : own;
    const lesson = n.lesson ?? itemsOf(n.id, "lesson");
    const review = n.review ?? itemsOf(n.id, "review");
    const comps = n.components?.length ? n.components : [unit];
    const m = n.minutes ?? n.est_minutes ?? {};
    // the lesson poses its lesson item and its scored item, so it opens once a problem of each is posable
    const lessonItems = lesson.length ? lesson : gate;
    const ways = [...new Set([lessonItems[0], gate[0]].filter(Boolean))].map((id) => opening(pkg.items[id]?.draw)).filter((x): x is string[][] => !!x);
    const opens = ways.length ? least(ways.reduce((a, b) => a.flatMap((x) => b.map((y) => [...new Set([...x, ...y])].sort())))) : undefined;
    return {
      id: n.id, title: n.title, unit, prereqs: n.prereqs ?? [], components: comps,
      lessonItems, gateItems: gate, reviewItems: review.length ? review : gate, ...(opens ? { opens } : {}),
      // Defaults are the simulator's standard durations (archive/sim/mastery_sim.py).
      lessonMin: m.lesson ?? STUB_LESSON_MIN + STUB_MIN_PER_UNIT * comps.length,
      reviewMin: m.review ?? STUB_REVIEW_MIN + STUB_MIN_PER_UNIT * comps.length,
    };
  });
  const ids = new Set(nodes.map((n) => n.id));
  for (const n of nodes) {
    for (const p of n.prereqs) if (!ids.has(p)) throw new Error(`node ${n.id}: unknown prerequisite ${p}`);
    for (const p of (n.opens ?? []).flat()) if (!ids.has(p)) throw new Error(`node ${n.id}: a problem needs unknown skill ${p}`);
    for (const it of [...n.gateItems, ...n.lessonItems, ...n.reviewItems]) if (!resolveItem(pkg, it)) console.warn(`node ${n.id}: item ${it} has no module yet`);
  }
  return nodes;
}
