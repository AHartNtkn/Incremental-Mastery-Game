// The town the game draws, read from the subject's town file (game/content/<subject>/town.json, schema
// "mastery-town/1") over the defaults file (game/content/town-defaults.json). Nothing about where a building
// stands or how anything in the town looks is decided in the drawing code: game/src/ui/Town.tsx draws exactly
// the sprites and places townOf returns.
//
// What the town file does not author is placed by the stopgap of game/README.md choice 1, and only that:
// a node with no plot goes on a spiral outside every authored plot (earlier skills nearer the centre), its
// building picked from the scenery's list and its --hue paint by a hash of its topic; the hall at the origin, the wonder past the last building. A subject whose town is
// not authored yet still plays, and the loader says how many buildings are on the stopgap.

import type { Look, Monument, Node, Point, Scenery, Sprite, TownFile } from "./schema";
import DEFAULTS from "../../content/town-defaults.json";

export const TOWN_SCHEMA = "mastery-town/1";

/** The town as drawn: every node placed, every look and flourish spot fixed. */
export type Town = {
  hall: Point;
  wonder: Point;
  plots: Record<string, Point & Look>;
  flourishes: NonNullable<TownFile["flourishes"]>;
  flourishSpots: Point[];
  /** Every sprite, by id, and which draws each part of the scenery. */
  art: Record<string, Sprite>;
  scenery: Scenery;
  growth: { base: number; step: number };
  /** The monuments the town file places (their puzzles' openings are derived in src/content/monuments.ts). */
  monuments: Monument[];
  /** Node ids the town file does not place (on the stopgap spiral). */
  unplaced: string[];
};

// Stopgap layout (game/README.md choice 1): numbers of the placeholder art, not of the game's rules.
const SPACING = 74;
const spiral = (i: number): Point => {
  const r = SPACING * Math.sqrt(i + 3.2), a = i * 2.39996;
  return { x: r * Math.cos(a), y: r * Math.sin(a) * 0.72 };
};
const hash = (s: string) => [...s].reduce((a, c) => (a * 31 + c.charCodeAt(0)) % 360, 17);
const stopgapLook = (topic: string, buildings: string[]): Look => ({
  building: buildings.length ? [buildings[hash(topic + "s") % buildings.length]] : [],
  paint: { "--hue": String(hash(topic)) },
});
const defaults = DEFAULTS as unknown as TownFile;

/** Nodes by depth in the DAG (longest prerequisite chain), then in file order. */
function byDepth(nodes: Node[]): Node[] {
  const byId = new Map(nodes.map((n) => [n.id, n]));
  const depth = new Map<string, number>();
  const d = (id: string): number => {
    if (!depth.has(id)) depth.set(id, byId.get(id)!.prereqs.length ? 1 + Math.max(...byId.get(id)!.prereqs.map(d)) : 0);
    return depth.get(id)!;
  };
  return nodes.map((n, i) => ({ n, i })).sort((a, b) => d(a.n.id) - d(b.n.id) || a.i - b.i).map(({ n }) => n);
}

/** The town for these nodes: the town file's authoring, and the stopgap for whatever it leaves out. */
export function townOf(nodes: Node[], file?: TownFile, base: TownFile = defaults): Town {
  if (base.schema !== TOWN_SCHEMA) throw new Error(`town defaults: schema ${base.schema}, expected ${TOWN_SCHEMA}`);
  if (file && file.schema !== TOWN_SCHEMA) throw new Error(`town file for ${file.subject}: schema ${file.schema}, expected ${TOWN_SCHEMA}`);
  const authored = file?.plots ?? {};
  const ids = new Set(nodes.map((n) => n.id));
  for (const id of Object.keys(authored)) if (!ids.has(id)) throw new Error(`town file for ${file!.subject}: plot ${id} is not a node of the DAG`);
  const monuments = file?.monuments ?? [];
  const seen = new Set<string>();
  for (const m of monuments) {
    if (seen.has(m.id)) throw new Error(`town file for ${file!.subject}: monument ${m.id} is declared twice`);
    seen.add(m.id);
  }
  const art = { ...base.art, ...file?.art };
  const scenery = { ...base.scenery, ...file?.scenery };
  const buildings = scenery.buildings ?? [];
  const need = (what: string, id?: string) => { if (id !== undefined && !art[id]) throw new Error(`town file for ${file?.subject ?? base.subject}: ${what} names sprite ${id}, which has no art`); };
  for (const [k, id] of Object.entries(scenery)) for (const one of Array.isArray(id) ? id : [id]) need(`scenery ${k}`, one);
  for (const f of file?.flourishes ?? []) need(`flourish ${f.name}`, f.sprite);
  const hall = file?.hall ?? { x: 0, y: 0 };
  const plots: Town["plots"] = {};
  for (const n of nodes) if (authored[n.id]) {
    const p = authored[n.id], look = stopgapLook(n.topic, buildings);
    const building = p.building === undefined ? look.building : Array.isArray(p.building) ? p.building : [p.building];
    for (const id of building) need(`plot ${n.id}`, id);
    plots[n.id] = { x: p.x, y: p.y, building, paint: { ...look.paint, ...p.paint } };
  }
  // The stopgap spiral starts outside every authored place (plots, the wonder, the monuments), so it never lands
  // on one (game review 21 F1).
  const authoredPlaces = [...Object.values(plots), ...(file?.wonder ? [file.wonder] : []), ...monuments];
  const reach = Math.max(0, ...authoredPlaces.map((p) => Math.hypot(p.x - hall.x, (p.y - hall.y) / 0.72)));
  let k = 1;
  while (reach > 0 && SPACING * Math.sqrt(k + 3.2) < reach + SPACING) k++;
  const unplaced = byDepth(nodes).filter((n) => !plots[n.id]);
  for (const n of unplaced) {
    const s = spiral(k++);
    plots[n.id] = { x: hall.x + s.x, y: hall.y + s.y, ...stopgapLook(n.topic, buildings) };
  }
  const far = spiral(k + 3);
  return {
    hall,
    wonder: file?.wonder ?? { x: hall.x + far.x, y: hall.y + far.y },
    plots,
    flourishes: file?.flourishes ?? [],
    flourishSpots: file?.flourishSpots?.length ? file.flourishSpots : base.flourishSpots ?? [],
    art,
    scenery,
    growth: file?.growth ?? base.growth ?? { base: 1, step: 0 },
    monuments,
    unplaced: unplaced.map((n) => n.id),
  };
}
