// The town the game draws, from a subject's town folder game/content/<subject>/town/ (game/TOWN.md): its
// layout.json and monuments.json, and one folder per building with its building.json (its own upgrades) and
// its PNG images, the building's image and one per upgrade. What the folder leaves out comes from game/content/town-defaults/. Nothing about
// where anything stands or how it looks is decided in the drawing code: game/src/ui/Town.tsx draws exactly the
// sprites and places townOf returns.
//
// Every skill must have a plot in layout.json (game/tools/place_plots.py places new ones); a skill without one
// stops the game from loading. Art the folder doesn't have is a placeholder: a node with no building.png gets
// one of the defaults' stopgap houses turned to a hue, both by a hash of its id; an upgrade with no image
// shows its icon at the next spot; the hall stands at the origin. Files for anything the town doesn't draw
// are ignored. A building's images are layers of one canvas (src/content/art.ts), so an upgrade image whose
// size differs from its building's stops the game from loading, naming the file.

import type { Flourish, Monument, Neighborhood, Node, Point, Sprite, TownFiles } from "./schema";
import { PX_PER_UNIT, TOWN_DEFAULTS, type TownDefaults } from "./art";

/** A building as drawn: where it stands, its art, the hue rotation (degrees) a placeholder house is drawn with,
 *  its own upgrades in level order, their art by upgrade id, and where an upgrade with no art shows its icon. */
export type Building = Point & { building?: Sprite; hue?: number; levels: Flourish[]; upgrades: Record<string, Sprite>; spots: Point[] };

/** The parts of the town that are not buildings, each one PNG image of scenery/. */
export const SCENERY = ["ground", "foundation", "site", "site-laid", "hall", "monument"] as const;

/** The town as drawn: every node placed, every sprite chosen. */
export type Town = {
  hall: Point;
  plots: Record<string, Building>;
  /** The neighborhood each plot is in, for the plots that are in one. */
  neighborhoodOf: Record<string, Neighborhood>;
  /** The number of upgrades every building has (design.md A8). */
  levels: number;
  scenery: Partial<Record<(typeof SCENERY)[number], Sprite>>;
  /** Each monument's own art (monuments/<id>.png), or the scenery's monument. */
  monumentArt: Record<string, Sprite | undefined>;
  growth: { base: number; step: number };
  /** The monuments monuments.json places (their puzzles' openings are derived in src/content/monuments.ts). */
  monuments: Monument[];
};

const hash = (s: string) => [...s].reduce((a, c) => (a * 31 + c.charCodeAt(0)) % 360, 17);

/** The town for these nodes: the subject's town folder, and the defaults' placeholder art for what it hasn't drawn. */
export function townOf(nodes: Node[], files: TownFiles = {}, defaults: TownDefaults = TOWN_DEFAULTS): Town {
  const layout = { ...defaults.layout, ...files.layout };
  const art = files.art ?? {};
  const own = files.buildings ?? {};
  const authored = layout.plots ?? {};
  const missing = nodes.filter((n) => !authored[n.id]).map((n) => n.id);
  if (missing.length) throw new Error(`town layout.json has no plot for ${missing.length} skill(s): ${missing.slice(0, 5).join(", ")}${missing.length > 5 ? ", ..." : ""}; run python3 game/tools/place_plots.py <subject>`);
  const upgradesOf = (id: string) => own[id]?.upgrades ?? defaults.building.upgrades ?? [];
  // Every building has the same number of upgrades (design.md A8 "Twelve upgrades per building").
  const counts = new Set(nodes.map((n) => upgradesOf(n.id).length));
  if (counts.size > 1) throw new Error(`town buildings have different numbers of upgrades (${[...counts].join(", ")}); every building has the same number (design.md A8)`);
  const monuments = files.monuments ?? [];
  const seen = new Set<string>();
  for (const m of monuments) {
    if (seen.has(m.id)) throw new Error(`town monuments.json: monument ${m.id} is declared twice`);
    seen.add(m.id);
  }
  const stopgaps = Object.keys(defaults.art).filter((k) => k.startsWith("stopgap/")).sort();
  const dress = (n: Node, at: Point): Building => {
    const drawn = art[`buildings/${n.id}/building`];
    const fallback = stopgaps.length ? defaults.art[stopgaps[hash(n.id + "s") % stopgaps.length]] : undefined;
    const levels = upgradesOf(n.id);
    const ups = Object.fromEntries(levels.flatMap((u) => (art[`buildings/${n.id}/${u.id}`] ? [[u.id, art[`buildings/${n.id}/${u.id}`]]] : [])));
    const canvas = drawn ?? Object.values(ups)[0];
    for (const [id, s] of Object.entries(ups))
      if (canvas && (s.width !== canvas.width || s.height !== canvas.height))
        throw new Error(`town buildings/${n.id}/${id}.png is ${s.width * PX_PER_UNIT}×${s.height * PX_PER_UNIT} pixels, but the images of buildings/${n.id}/ are ${canvas.width * PX_PER_UNIT}×${canvas.height * PX_PER_UNIT}: a building's images are layers of one canvas`);
    return { x: at.x, y: at.y, building: drawn ?? fallback, hue: drawn ? undefined : hash(n.id), levels, upgrades: ups, spots: own[n.id]?.spots ?? defaults.building.spots ?? [] };
  };
  const hall = layout.hall ?? { x: 0, y: 0 };
  const plots: Town["plots"] = {};
  // Files for skills that aren't in the graph are ignored: only what the town draws is read (game/TOWN.md).
  for (const n of nodes) plots[n.id] = dress(n, authored[n.id]);
  const neighborhoodOf: Town["neighborhoodOf"] = {};
  for (const n of nodes) {
    const id = authored[n.id].neighborhood;
    if (id === undefined) continue;
    const found = layout.neighborhoods?.[id];
    if (!found) throw new Error(`town layout.json puts ${n.id} in the neighborhood ${id}, which it doesn't have`);
    neighborhoodOf[n.id] = found;
  }
  const scenery = Object.fromEntries(SCENERY.map((p) => [p, art[`scenery/${p}`] ?? defaults.art[`scenery/${p}`]]));
  return {
    hall,
    plots,
    neighborhoodOf,
    levels: counts.size ? [...counts][0] : 0,
    scenery,
    monumentArt: Object.fromEntries(monuments.map((m) => [m.id, art[`monuments/${m.id}`] ?? scenery.monument])),
    growth: layout.growth ?? { base: 1, step: 0 },
    monuments,
  };
}
