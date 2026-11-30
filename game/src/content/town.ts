// The town the game draws, read from the subject's town file (game/content/<subject>/town.json, schema
// "mastery-town/1"). Nothing about where a building stands or how it looks is decided in the drawing code:
// game/src/ui/Town.tsx draws exactly what townOf returns.
//
// What the town file does not author is placed by the stopgap of game/README.md choice 1, and only that:
// a node with no plot goes on a spiral outside every authored plot (earlier skills nearer the centre), its look
// from a hash of its topic; the hall at the origin, the wonder past the last building. A subject whose town is
// not authored yet still plays, and the loader says how many buildings are on the stopgap.

import type { Look, Monument, Node, Point, TownFile } from "./schema";

export const TOWN_SCHEMA = "mastery-town/1";

/** The town as drawn: every node placed, every look and flourish spot fixed. */
export type Town = {
  hall: Point;
  wonder: Point;
  plots: Record<string, Point & Look>;
  flourishes: NonNullable<TownFile["flourishes"]>;
  flourishSpots: Point[];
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
const stopgapLook = (topic: string): Look => ({ shape: hash(topic + "s") % 3, hue: hash(topic) });
const STOPGAP_SPOTS: Point[] = [
  { x: -34, y: 16 }, { x: 34, y: 16 }, { x: -40, y: -4 }, { x: 40, y: -4 }, { x: -22, y: 36 }, { x: 22, y: 36 },
  { x: -46, y: 30 }, { x: 46, y: 30 }, { x: -30, y: -24 }, { x: 30, y: -24 }, { x: -54, y: 8 }, { x: 54, y: 8 },
];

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
export function townOf(nodes: Node[], file?: TownFile): Town {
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
  const hall = file?.hall ?? { x: 0, y: 0 };
  const plots: Town["plots"] = {};
  for (const n of nodes) if (authored[n.id]) {
    const p = authored[n.id], look = stopgapLook(n.topic);
    plots[n.id] = { x: p.x, y: p.y, shape: p.shape ?? look.shape, hue: p.hue ?? look.hue };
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
    plots[n.id] = { x: hall.x + s.x, y: hall.y + s.y, ...stopgapLook(n.topic) };
  }
  const far = spiral(k + 3);
  return {
    hall,
    wonder: file?.wonder ?? { x: hall.x + far.x, y: hall.y + far.y },
    plots,
    flourishes: file?.flourishes ?? [],
    flourishSpots: file?.flourishSpots?.length ? file.flourishSpots : STOPGAP_SPOTS,
    monuments,
    unplaced: unplaced.map((n) => n.id),
  };
}
