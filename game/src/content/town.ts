// The town the game draws, from a subject's town folder game/content/<subject>/town/ (game/TOWN.md): its
// layout.json and monuments.json, and one folder per building with its building.json (its own upgrades) and
// its SVG files, the building's art and each upgrade's art. What the folder leaves out comes from game/content/town-defaults/. Nothing about
// where anything stands or how it looks is decided in the drawing code: game/src/ui/Town.tsx draws exactly the
// sprites and places townOf returns.
//
// What the files do not author is placed by the stopgap of game/README.md choice 1, and only that: a node with
// no plot goes on a spiral outside every authored plot (earlier skills nearer the centre); a node with no
// building.svg gets one of the defaults' stopgap houses and a --hue paint, both by a hash of its topic; an
// upgrade with no art file shows its icon at the next spot; the hall stands at the origin and the wonder past
// the last building. A subject whose town is not authored yet still plays, and the loader says how many
// buildings are on the stopgap.

import type { Flourish, Monument, Node, Point, Sprite, TownFiles } from "./schema";
import { TOWN_DEFAULTS, type TownDefaults } from "./art";

/** A building as drawn: where it stands, its art, the paint its art reads, its own upgrades in level order, their
 *  art by upgrade id, and where an upgrade with no art shows its icon. */
export type Building = Point & { building?: Sprite; paint: Record<string, string>; levels: Flourish[]; upgrades: Record<string, Sprite>; spots: Point[] };

/** The parts of the town that are not buildings, each one SVG file of scenery/. */
export const SCENERY = ["ground", "foundation", "site", "site-laid", "hall", "wonder", "wonder-open", "monument"] as const;

/** The town as drawn: every node placed, every sprite chosen. */
export type Town = {
  hall: Point;
  wonder: Point;
  plots: Record<string, Building>;
  /** ℓ_max: the number of upgrades every building has (note 88 §4b). */
  levels: number;
  scenery: Partial<Record<(typeof SCENERY)[number], Sprite>>;
  /** Each monument's own art (monuments/<id>.svg), or the scenery's monument. */
  monumentArt: Record<string, Sprite | undefined>;
  growth: { base: number; step: number };
  /** The monuments monuments.json places (their puzzles' openings are derived in src/content/monuments.ts). */
  monuments: Monument[];
  /** Node ids layout.json does not place (on the stopgap spiral). */
  unplaced: string[];
};

// Stopgap layout (game/README.md choice 1): numbers of the placeholder art, not of the game's rules.
const SPACING = 74;
const spiral = (i: number): Point => {
  const r = SPACING * Math.sqrt(i + 3.2), a = i * 2.39996;
  return { x: r * Math.cos(a), y: r * Math.sin(a) * 0.72 };
};
const hash = (s: string) => [...s].reduce((a, c) => (a * 31 + c.charCodeAt(0)) % 360, 17);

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

/** The town for these nodes: the subject's town folder, the defaults, and the stopgap for what they leave out. */
export function townOf(nodes: Node[], files: TownFiles = {}, defaults: TownDefaults = TOWN_DEFAULTS): Town {
  const layout = { ...defaults.layout, ...files.layout };
  const art = files.art ?? {};
  const own = files.buildings ?? {};
  const authored = layout.plots ?? {};
  const ids = new Set(nodes.map((n) => n.id));
  for (const id of Object.keys(own)) if (!ids.has(id)) throw new Error(`town buildings/${id}/ is not a node of the DAG`);
  const upgradesOf = (id: string) => own[id]?.upgrades ?? defaults.building.upgrades ?? [];
  // Every building has the same number of levels: the coin schedule prices ℓ_max levels per building (note 88 §4b).
  const counts = new Set(nodes.map((n) => upgradesOf(n.id).length));
  if (counts.size > 1) throw new Error(`town buildings have different numbers of upgrades (${[...counts].join(", ")}); every building has ℓ_max (note 88 §4b)`);
  for (const id of Object.keys(authored)) if (!ids.has(id)) throw new Error(`town layout.json: plot ${id} is not a node of the DAG`);
  const monuments = files.monuments ?? [];
  const seen = new Set<string>();
  for (const m of monuments) {
    if (seen.has(m.id)) throw new Error(`town monuments.json: monument ${m.id} is declared twice`);
    seen.add(m.id);
  }
  // Every art file must be one the town draws, so a misnamed file is refused rather than silently unused.
  for (const key of Object.keys(art)) {
    const [dir, a, b] = key.split("/");
    const ok = dir === "scenery" ? b === undefined && (SCENERY as readonly string[]).includes(a)
      : dir === "monuments" ? b === undefined && seen.has(a)
      : dir === "buildings" ? ids.has(a) && (b === "building" || upgradesOf(a).some((f) => f.id === b))
      : false;
    if (!ok) throw new Error(`town art ${key}.svg is not a part the town draws (game/TOWN.md)`);
  }
  const stopgaps = Object.keys(defaults.art).filter((k) => k.startsWith("stopgap/")).sort();
  const dress = (n: Node, at: Point): Building => {
    const drawn = art[`buildings/${n.id}/building`];
    const fallback = stopgaps.length ? defaults.art[stopgaps[hash(n.topic + "s") % stopgaps.length]] : undefined;
    const levels = upgradesOf(n.id);
    const ups = Object.fromEntries(levels.flatMap((u) => (art[`buildings/${n.id}/${u.id}`] ? [[u.id, art[`buildings/${n.id}/${u.id}`]]] : [])));
    return { x: at.x, y: at.y, building: drawn ?? fallback, paint: drawn ? {} : { "--hue": String(hash(n.topic)) }, levels, upgrades: ups, spots: own[n.id]?.spots ?? defaults.building.spots ?? [] };
  };
  const hall = layout.hall ?? { x: 0, y: 0 };
  const plots: Town["plots"] = {};
  for (const n of nodes) if (authored[n.id]) plots[n.id] = dress(n, authored[n.id]);
  // The stopgap spiral starts outside every authored place (plots, the wonder, the monuments), so it never lands
  // on one (game review 21 F1).
  const authoredPlaces = [...Object.values(plots), ...(layout.wonder ? [layout.wonder] : []), ...monuments];
  const reach = Math.max(0, ...authoredPlaces.map((p) => Math.hypot(p.x - hall.x, (p.y - hall.y) / 0.72)));
  let k = 1;
  while (reach > 0 && SPACING * Math.sqrt(k + 3.2) < reach + SPACING) k++;
  const unplaced = byDepth(nodes).filter((n) => !plots[n.id]);
  for (const n of unplaced) {
    const s = spiral(k++);
    plots[n.id] = dress(n, { x: hall.x + s.x, y: hall.y + s.y });
  }
  const far = spiral(k + 3);
  const scenery = Object.fromEntries(SCENERY.map((p) => [p, art[`scenery/${p}`] ?? defaults.art[`scenery/${p}`]]));
  return {
    hall,
    wonder: layout.wonder ?? { x: hall.x + far.x, y: hall.y + far.y },
    plots,
    levels: counts.size ? [...counts][0] : 0,
    scenery,
    monumentArt: Object.fromEntries(monuments.map((m) => [m.id, art[`monuments/${m.id}`] ?? scenery.monument])),
    growth: layout.growth ?? { base: 1, step: 0 },
    monuments,
    unplaced: unplaced.map((n) => n.id),
  };
}
