// The content contract "mastery-dag/1", agreed with the DAG thread
// (content/grade4/README.md documents the producer side). The game reads a
// DAG file in this shape plus item modules on the interfaces engine; it
// hard-codes no subject content.

import type { Catalog } from "../../../interfaces/src/engine/session";
import type { Item } from "../../../interfaces/src/engine/types";
import type { CoinInputs } from "../core/coin-schedule";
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
  /** Each building's line of levels, authored with the content (note 88 §4b): level 1 opens the workshop (the
   *  first entry), every later level is one flourish the player picks in any order. ℓ_max is its length. */
  flourishes?: Flourish[];
};

export type Flourish = { icon: string; name: string };

/** What the game needs from a content package. */
export type ContentPackage = {
  dag: DagFile;
  catalog: Catalog<any>;
  items: Record<string, Item<any>>;
  /** The inputs of the coin schedule (note 85 Rules S and M, note 88 Rule B′): the planner simulator's
   *  reference path over this content, the level factor k and the monument sizes. Absent until they are
   *  derived; then only workshop openings are offered. */
  coins?: CoinInputs;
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
