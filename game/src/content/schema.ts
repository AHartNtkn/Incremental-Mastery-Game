// The content contract "mastery-dag/1", agreed with the DAG thread
// (content/grade4/README.md documents the producer side). The game reads a
// DAG file in this shape plus item modules on the interfaces engine; it
// hard-codes no subject content.

import type { Catalog } from "../../../interfaces/src/engine/session";
import type { Item } from "../../../interfaces/src/engine/types";
import type { CoinSchedule } from "../core/coin-schedule";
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
};

export type DagNode = {
  id: string;
  title: string;
  /** One of the subject's topics; nodes of a topic share a quarter of the town. */
  topic?: string;
  role?: string;
  /** The one unit this node's lesson introduces (null for a composition-only node). */
  newUnit?: string | null;
  new_unit?: string | null;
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
  units?: Record<string, UnitDecl>;
  topics?: unknown;
  nodes: DagNode[];
  items?: Record<string, DagItem>;
  capstone?: unknown;
};

/** A level's flourish: its icon and name in the shop, and the sprite drawn on the town (the icon when none). */
export type Flourish = { icon: string; name: string; sprite?: string };
export type Point = { x: number; y: number };

/** A piece of the town's art. `svg` is an SVG fragment drawn with its origin at the anchor (a plot, the hall);
 *  `image` an image URL (a file under game/public/ is served from the site root) drawn at (x, y) with the given size. `tile` makes it a repeating tile of that size
 *  (the ground). Colours may be CSS custom properties: the theme's (style.css) and a plot's `paint`. */
export type Sprite = { svg?: string; image?: string; x?: number; y?: number; width?: number; height?: number; tile?: [number, number] };

/** Which sprite draws each part of the town that is not a building. */
export type Scenery = {
  /** The ground everything stands on, tiled. */
  ground?: string;
  hall?: string;
  wonder?: string;
  wonderOpen?: string;
  monument?: string;
  /** Drawn under every built building, unscaled: what it stands on. */
  foundation?: string;
  /** A plot offered but not started, and one laid out (stakes). */
  site?: string;
  siteLaid?: string;
  /** Buildings the stopgap picks from (by topic) for a plot that names none. */
  buildings?: string[];
};

/** A building's look: its sprite at each coin level, indexed from level 0 (built, workshop not yet open; the
 *  last entry holds for every higher level), and the CSS custom properties its sprites read. */
export type Look = { building: string[]; paint: Record<string, string> };

/** An authored plot: where it stands, and optionally its sprite (one, or one per coin level) and paint. */
export type Plot = Point & { building?: string | string[]; paint?: Record<string, string> };

/** The town file "mastery-town/1": game/content/<subject>/town.json, authored for one subject's DAG (decision
 *  2026-11-23 "Fixed, authored town layout"; decision 2026-11-24 "Prototype scope": a separate adapter maps the
 *  content onto the game). It is a chosen input, the town's art, never derived from learner data. Every field is
 *  optional: what it leaves out comes from game/content/town-defaults.json, and a plot from the stopgap of
 *  game/README.md choice 1 (game/src/content/town.ts). */
export type TownFile = {
  schema: string;
  subject: string;
  /** Where the town hall and the wonder stand. */
  hall?: Point;
  wonder?: Point;
  /** Each node's plot, keyed by node id: where it stands and how its building looks. */
  plots?: Record<string, Plot>;
  /** The art, by sprite id. A subject's sprites add to and replace the defaults'. */
  art?: Record<string, Sprite>;
  /** Which sprites draw the ground, the hall, the wonder, monuments and unbuilt plots. */
  scenery?: Scenery;
  /** How a building grows with its research: drawn at scale base + step × growth. */
  growth?: { base: number; step: number };
  /** Each building's line of levels (note 88 §4b): level 1 opens the workshop (the first entry), every later
   *  level is one flourish the player picks in any order. ℓ_max is its length. */
  flourishes?: Flourish[];
  /** Where the flourishes sit around a house, in the order they are bought. */
  flourishSpots?: Point[];
  /** The monuments, each the diegetic place of exactly one puzzle (note 88 §4c), bought with coins. */
  monuments?: Monument[];
};

/** A monument and its one puzzle. The puzzle is a chosen input (note 76 §4 item 5); what the schedule needs
 *  from it is only its move set, as move kinds of the subject's catalog. The units those moves use, and so
 *  when the monument opens, are derived from them (src/content/monuments.ts), never written here. */
export type Monument = Point & { id: string; puzzle: { id: string; moves: string[] } };

/** What the game needs from a content package. */
export type ContentPackage = {
  dag: DagFile;
  catalog: Catalog<any>;
  items: Record<string, Item<any>>;
  /** The coin schedule computed for this content at build time (the game pipeline's coin-schedule stage,
   *  coinSchedule on the reference path and ℓ_max = flourishes.length). Absent until it is built; then only
   *  workshop openings are offered. */
  schedule?: CoinSchedule;
  /** The subject's town file (game/content/<subject>/town.json), if one is authored. */
  town?: TownFile;
  /** Plain-text rendering of an item's state, for the generic view. */
  show?: (itemId: string, s: any) => string;
  /** Placeholder items for DAG items whose module hasn't landed (content/fallback.ts). */
  fallback?: { catalog: Catalog<any>; items: Record<string, Item<any>> };
  label: string;
};

/** The item and the catalog it runs on, real module first, then placeholder. */
export function resolveItem(pkg: ContentPackage, id: string | undefined): { item: Item<any>; catalog: Catalog<any>; placeholder: boolean } | undefined {
  if (!id) return undefined;
  if (pkg.items[id]) return { item: pkg.items[id], catalog: pkg.catalog, placeholder: false };
  if (pkg.fallback?.items[id]) return { item: pkg.fallback.items[id], catalog: pkg.fallback.catalog, placeholder: true };
  return undefined;
}

/** The normalized node the game uses. */
export type Node = {
  id: string;
  title: string;
  topic: string;
  unit: string;
  prereqs: string[];
  components: string[];
  lessonItems: string[];
  gateItems: string[];
  reviewItems: string[];
  /** Standard minutes: τ = U from procedure/durations.py (theory/44); the simulator's formula only when the DAG gives none. */
  lessonMin: number;
  reviewMin: number;
};

export function normalize(pkg: ContentPackage): Node[] {
  const { dag } = pkg;
  const items = dag.items ?? {};
  const itemsOf = (node: string, kind: DagItem["kind"]) => Object.entries(items).filter(([, it]) => it.node === node && it.kind === kind).map(([id]) => id);
  const nodes = dag.nodes.map((n): Node => {
    const unit = (n.newUnit ?? n.new_unit ?? n.id) as string;
    const gate = Array.isArray(n.gate) ? n.gate : itemsOf(n.id, "gate");
    const lesson = n.lesson ?? itemsOf(n.id, "lesson");
    const review = n.review ?? itemsOf(n.id, "review");
    const comps = n.components?.length ? n.components : [unit];
    const m = n.minutes ?? n.est_minutes ?? {};
    return {
      id: n.id, title: n.title, topic: n.topic ?? n.id, unit, prereqs: n.prereqs ?? [], components: comps,
      lessonItems: lesson.length ? lesson : gate, gateItems: gate, reviewItems: review.length ? review : gate,
      // Defaults are the simulator's standard durations (sim/mastery_sim.py).
      lessonMin: m.lesson ?? STUB_LESSON_MIN + STUB_MIN_PER_UNIT * comps.length,
      reviewMin: m.review ?? STUB_REVIEW_MIN + STUB_MIN_PER_UNIT * comps.length,
    };
  });
  const ids = new Set(nodes.map((n) => n.id));
  for (const n of nodes) {
    for (const p of n.prereqs) if (!ids.has(p)) throw new Error(`node ${n.id}: unknown prerequisite ${p}`);
    for (const it of [...n.gateItems, ...n.lessonItems, ...n.reviewItems]) if (!resolveItem(pkg, it)) console.warn(`node ${n.id}: item ${it} has no module yet`);
  }
  return nodes;
}
