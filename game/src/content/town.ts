// The town the game draws, from a subject's town folder game/content/<subject>/town/ (game/TOWN.md): its
// layout.json and monuments.json, and one folder per building with its building.json (its own upgrades) and
// its PNG images, the building's image and one per upgrade. What the folder leaves out comes from game/content/town-defaults/. Nothing about
// where anything stands or how it looks is decided in the drawing code: game/src/ui/Town.tsx draws exactly the
// sprites and places townOf returns.
//
// Every skill must have a plot in layout.json (game/tools/place_plots.py places new ones); a skill without one
// stops the game from loading. Art the folder doesn't have is a placeholder: a node with no building.png gets
// one of the defaults' stopgap houses as wide as its plot, by a hash of its id; an upgrade with no image
// shows its icon at the next spot; the hall stands at the origin; a town with no plan has no streets and a plain ground. Files for anything the town doesn't draw
// are ignored. A building's images are layers of one canvas (src/content/art.ts), so an upgrade image whose
// size differs from its building's stops the game from loading, naming the file.

import type { Look } from "../life/figure";
import { CARD_STATES, type CardState } from "./schema";
import type { BuildingLife, Home, HiddenFile, Flourish, Layout, LifeFiles, Monument, Neighborhood, Node, Point, Sprite, TownFiles } from "./schema";
import { TOWN_DEFAULTS, type TownDefaults } from "./art";

/** Something that stands in the town, and the layer under it: its doorstep and the shadows it casts. */
export type Standing = { art?: Sprite; ground?: Sprite };

/** A building as drawn: where it stands, its art and the layer under it, its own upgrades in level order, their art by
 *  upgrade id, and where an upgrade with no art shows its icon. */
export type Building = Point & { /** The room it has, in tens of pixels. */ width: number; building?: Sprite; /** The building with the creatures that live there, for its book. */ arriving?: Sprite; ground?: Sprite; /** What needs tending while its review is due, laid over all of it. */ upkeep?: Sprite; levels: Flourish[]; upgrades: Record<string, Sprite>; spots: Point[] };

/** The parts of the town every town has besides its buildings and its ground, each a sprite of scenery/ with its layer
 *  underneath, <name>-ground. */
export const SCENERY = ["hall", "monument"] as const;

/** The town as drawn: every node placed, every sprite chosen. */
export type Town = {
  hall: Point;
  /** The ground's image, and the corner it is laid from; without one it repeats as a tile. */
  ground?: { sprite: Sprite; at?: Point };
  /** The part of the ground that is town, which the view keeps to. */
  city: Point & { w: number; h: number };
  plots: Record<string, Building>;
  /** The neighborhood each plot is in, for the plots that are in one. */
  neighborhoodOf: Record<string, Neighborhood>;
  /** What stands on each spot until a plot does. */
  until: (Point & Standing)[];
  /** Where the facts stand, by place, how each state of one looks, and how far around one a tap is meant for it. */
  cards: Record<string, { name: string; label?: Point; at: Record<string, Point>; looks: Record<CardState, Standing>; room: number }>;
  /** What always stands along the streets. */
  props: (Point & { art: Sprite })[];
  /** The streets, as points and the pairs of points they join. */
  streets?: Layout["streets"];
  /** Open ground residents bring things out to, by neighborhood. */
  greens: (Point & { neighborhood?: Neighborhood })[];
  /** What residents can be and do, and who lives in each building that says so, and what is done there. */
  life?: LifeFiles;
  residents: Record<string, Look>;
  lives: Record<string, BuildingLife[]>;
  /** The number of upgrades every building has (design.md A8). */
  levels: number;
  scenery: Record<(typeof SCENERY)[number], Standing>;
  /** Each monument's own art (monuments/<id>.png), or the scenery's monument. */
  monumentArt: Record<string, Standing>;
  /** What does a little turn when tapped, by name, with its drawings. */
  hidden: (HiddenFile & { name: string; art: Sprite; at: Point })[];
  /** Where the animals live. */
  wildlife: Home[];
  /** The monuments monuments.json places (their puzzles' openings are derived in src/content/monuments.ts). */
  monuments: Monument[];
};

/** How far a building's canvas reaches around its plot: what a town with no plan of its own is framed by. */
const REACH = 120;

/** How wide the part of something small that answers a tap is, in town units, where its neighbors leave room. */
const FINGER = 34;

/** The folder of a skill's building: its id, with a dash for a colon, which some systems refuse in a path. */
const folderOf = (id: string) => id.replaceAll(":", "-");

const hash = (s: string) => [...s].reduce((a, c) => (a * 31 + c.charCodeAt(0)) % 360, 17);

/** The town for these nodes: the subject's town folder, and the defaults' placeholder art for what it hasn't drawn. */
export function townOf(nodes: Node[], files: TownFiles = {}, defaults: TownDefaults = TOWN_DEFAULTS): Town {
  const layout = { ...defaults.layout, ...files.layout };
  const art = files.art ?? {};
  const byFolder = files.buildings ?? {};
  const authored = layout.plots ?? {};
  const missing = nodes.filter((n) => !authored[n.id]).map((n) => n.id);
  if (missing.length) throw new Error(`town layout.json has no plot for ${missing.length} skill(s): ${missing.slice(0, 5).join(", ")}${missing.length > 5 ? ", ..." : ""}; run python3 game/tools/place_plots.py <subject>`);
  const own = (id: string) => byFolder[folderOf(id)];
  const upgradesOf = (id: string) => own(id)?.upgrades ?? defaults.building.upgrades ?? [];
  // Every building has the same number of upgrades (design.md A8 "Twelve upgrades per building").
  const counts = new Set(nodes.map((n) => upgradesOf(n.id).length));
  if (counts.size > 1) throw new Error(`town buildings have different numbers of upgrades (${[...counts].join(", ")}); every building has the same number (design.md A8)`);
  const monuments = files.monuments ?? [];
  const seen = new Set<string>();
  for (const m of monuments) {
    if (seen.has(m.id)) throw new Error(`town monuments.json: monument ${m.id} is declared twice`);
    seen.add(m.id);
  }
  const standing = (key: string): Standing => ({ art: art[key] ?? defaults.art[key], ground: art[key] ? art[`${key}-ground`] : defaults.art[`${key}-ground`] });
  /** A sprite layout.json names, which must be there. */
  const named = (name: string) => {
    const s = standing(`scenery/${name}`);
    if (!s.art) throw new Error(`town layout.json uses scenery/${name}.png, which isn't there`);
    return s as Standing & { art: Sprite };
  };
  const stopgaps = Object.keys(defaults.art).filter((k) => k.startsWith("stopgap/") && !/-(ground|upkeep)$/.test(k)).sort();
  const dress = (n: Node, at: Point & { width?: number }): Building => {
    const folder = folderOf(n.id);
    const drawn = art[`buildings/${folder}/building`];
    const fitting = stopgaps.filter((k) => k.startsWith(`stopgap/house-${at.width}-`));
    const houses = fitting.length ? fitting : stopgaps;
    const stopgap = houses.length ? standing(houses[hash(n.id) % houses.length]) : {};
    const stopgapUpkeep = houses.length ? defaults.art[`${houses[hash(n.id) % houses.length]}-upkeep`] : undefined;
    const levels = upgradesOf(n.id);
    const ups = Object.fromEntries(levels.flatMap((u) => (art[`buildings/${folder}/${u.id}`] ? [[u.id, art[`buildings/${folder}/${u.id}`]]] : [])));
    const canvas = drawn ?? Object.values(ups)[0];
    for (const [id, s] of Object.entries({ ...ups, ...(art[`buildings/${folder}/upkeep`] && { upkeep: art[`buildings/${folder}/upkeep`] }) }))
      if (canvas && (s.width !== canvas.width || s.height !== canvas.height))
        throw new Error(`town buildings/${folder}/${id}.png is ${s.width}×${s.height} pixels, but the images of buildings/${folder}/ are ${canvas.width}×${canvas.height}: a building's images are layers of one canvas`);
    return { x: at.x, y: at.y, width: at.width ?? 10, building: drawn ?? stopgap.art, arriving: art[`buildings/${folder}/arriving`] ?? drawn ?? stopgap.art, ground: drawn ? art[`buildings/${folder}/ground`] : stopgap.ground, upkeep: drawn ? art[`buildings/${folder}/upkeep`] : stopgapUpkeep, levels, upgrades: ups, spots: own(n.id)?.spots ?? defaults.building.spots ?? [] };
  };
  const hall = layout.hall ?? { x: 0, y: 0 };
  const hidden = Object.entries(files.hidden ?? {}).flatMap(([name, h]) => {
    const drawings = art[`hidden/${name}`];
    if (!drawings || (Math.max(...h.play) + 1) * h.wide > drawings.width) throw new Error(`town hidden.json: hidden/${name}.png is missing, or has too few drawings for its play`);
    const from = (p: Point) => Math.hypot(p.x - hall.x, p.y - hall.y);
    const at = h.on === "hall" ? hall : (layout.props ?? []).filter((p) => p.art === h.on).sort((a, b) => from(a) - from(b))[0];
    // where a plan has none of what it is part of, it isn't there to be found
    return at ? [{ name, ...h, art: drawings, at }] : [];
  });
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
  const scenery = Object.fromEntries(SCENERY.map((p) => [p, standing(`scenery/${p}`)])) as Town["scenery"];
  const ground = art["scenery/ground"] ? { sprite: art["scenery/ground"], at: layout.ground } : defaults.art["scenery/ground"] && { sprite: defaults.art["scenery/ground"] };
  const all = [hall, ...Object.values(plots), ...monuments], xs = all.map((p) => p.x), ys = all.map((p) => p.y);
  const x = Math.min(...xs) - REACH, y = Math.min(...ys) - REACH;
  return {
    hall,
    ground,
    city: layout.city ?? { x, y, w: Math.max(...xs) + REACH - x, h: Math.max(...ys) + REACH - y },
    plots,
    neighborhoodOf,
    until: Object.values(layout.neighborhoods ?? {}).flatMap((h) => h.spots ?? []).flatMap((s) => (s.until ? [{ x: s.x, y: s.y, ...named(s.until) }] : [])),
    props: (layout.props ?? []).map((p) => ({ x: p.x, y: p.y, art: named(p.art).art })),
    cards: Object.fromEntries(Object.entries(layout.cards ?? {}).map(([id, { art, ...place }]) => {
      const all = Object.values(place.at), gaps = all.flatMap((p, i) => all.slice(0, i).map((q) => Math.hypot(p.x - q.x, p.y - q.y)));
      return [id, { ...place, looks: Object.fromEntries(CARD_STATES.map((s) => [s, named(`${art}-${s}`)])) as Record<CardState, Standing>, room: Math.min(FINGER, ...gaps) }];
    })),
    streets: layout.streets,
    greens: (layout.greens ?? []).map((g) => ({ x: g.x, y: g.y, neighborhood: layout.neighborhoods?.[g.neighborhood] })),
    life: files.life,
    residents: Object.fromEntries(nodes.flatMap((n) => { const r = own(n.id)?.resident; return r ? [[n.id, r]] : []; })),
    lives: Object.fromEntries(nodes.flatMap((n) => { const l = own(n.id)?.lives; return l ? [[n.id, l]] : []; })),
    levels: counts.size ? [...counts][0] : 0,
    scenery,
    monumentArt: Object.fromEntries(monuments.map((m) => [m.id, art[`monuments/${m.id}`] ? standing(`monuments/${m.id}`) : scenery.monument])),
    monuments,
    hidden,
    wildlife: files.wildlife ?? [],
  };
}
