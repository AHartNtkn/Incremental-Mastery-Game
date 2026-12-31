// The city the residents live in, from the town as it is now: who lives there, and where there is something to do.
// Every building brings its resident, and things to do there, each once the upgrades it needs are bought.

import type { BuildingLife, Flourish, Node, Point } from "../content/schema";
import type { Town } from "../content/town";
import type { Act, Look } from "./figure";
import { chance, type Activity, type City, type Place, type Resident, type Rules } from "./life";

/** From an activity's own space (figure.ts Act) to the town's: x right, y down, a pixel a unit. */
export const ACROSS = 10, AWAY = 10 * Math.SQRT1_2;
/** How far below its plot's middle a building's front stands (tools/art/draw.py FOOT), and how far below that its resident's doorstep is. */
export const FOOT = 40, STEP = 6;
const FACES: Record<string, number> = { front: 0, right: 1, back: 2, left: 3 };
/** The colours of residents whose building doesn't say yet. */
const COLOURS = ["blue", "red", "green", "yellow", "purple", "orange", "teal", "pink", "leaf", "navy"];

/** What two people do at a door when one calls on the other. It is no building's own, so no building plans it. */
const CHAT = "chat";

/** Somewhere to do something, as drawn: the act's middle, and what it is sorted by when it isn't out on open ground. A
 *  spot up on a building is reached by its door, which is where its place in the city is. */
export type Spot = { does: string; at: Point; depth?: number; face?: number };

export const rulesOf = (acts: Record<string, Act>): Rules => ({
  day: ["morning", "recess", "lunch", "clubs", "evening"], part: 60, pace: 10.5, reach: 400, spread: 8, apart: 500, chat: CHAT in acts ? CHAT : undefined,
  activities: Object.fromEntries(Object.entries(acts).map(([name, a]): [string, Activity] => [name, { when: a.when, least: a.least, seats: a.seats.map((s) => ({ x: s.x * ACROSS, y: -s.y * AWAY, face: s.face })) }])),
});

/** How each building's resident looks: as its building says, or else one that nobody else looks like. */
export function looksOf(town: Town): Record<string, Look> {
  const kinds = Object.keys(town.life?.kinds ?? {}).sort();
  if (!kinds.length) return {};
  return Object.fromEntries(Object.keys(town.plots).map((id, i) => {
    const own = town.residents[id];
    return [id, own && kinds.includes(own.kind) ? own : { kind: kinds[i % kinds.length], colour: COLOURS[Math.floor(i / kinds.length) % COLOURS.length] }];
  }));
}

/** The city with these buildings, each with the upgrades bought there. */
export function cityOf(town: Town, built: { node: Node; upgrades: Flourish[] }[]): { city: City; spots: Record<string, Spot> } {
  const acts = town.life!.acts, names = Object.keys(acts).filter((a) => a !== CHAT).sort(), spots: Record<string, Spot> = {}, places: Place[] = [];
  const here = new Set(built.map((b) => b.node.id));
  // friends are those whose skills build on each other
  const friends = new Map<string, string[]>(built.map((b) => [b.node.id, []]));
  for (const { node } of built) for (const p of node.prereqs) if (here.has(p)) { friends.get(p)!.push(node.id); friends.get(node.id)!.push(p); }
  if (acts[CHAT]) for (const { node } of built) spots[`${node.id}/door`] = { does: CHAT, at: { x: town.plots[node.id].x, y: town.plots[node.id].y + FOOT + STEP } };
  const door = (id: string) => ({ x: town.plots[id].x, y: town.plots[id].y + FOOT + STEP });
  const residents: Resident[] = built.map(({ node }) => ({ id: node.id, kind: node.id, home: door(node.id), friends: friends.get(node.id)! }));

  for (const { node, upgrades } of built) {
    const plot = town.plots[node.id], hood = town.neighborhoodOf[node.id];
    const greens = town.greens.filter((g) => g.neighborhood === hood);
    const has = new Set(upgrades.map((u) => u.id)), first = Math.floor(chance(node.id) * names.length);
    // Until a building has planned its life, it brings a few of the activities there are, one with every fourth upgrade.
    const lives: BuildingLife[] = town.lives[node.id] ?? [0, 1, 2].slice(0, Math.ceil(upgrades.length / 4)).map((i) => ({ does: names[(first + i * 5) % names.length], out: true }));
    for (const life of lives) {
      const does = life.does, id = `${node.id}/${does}`;
      if (!does || !acts[does] || !(life.needs ?? []).every((u) => has.has(u))) continue;
      if (life.at && !life.out) {
        const [x, y, z] = life.at, at = { x: plot.x + x * ACROSS, y: plot.y + FOOT - (y + z) * AWAY }, seat = acts[does].seats[0];
        // `at` is where the first of them stands
        const middle = { x: at.x - seat.x * ACROSS, y: at.y + seat.y * AWAY };
        const up = z > 0;
        spots[id] = { does, at: middle, depth: plot.y + Math.max(.01, -y * AWAY) };
        places.push({ id, does, home: node.id, ...(up ? door(node.id) : middle) });
      } else if (greens.length) {
        const g = greens[Math.floor(chance(id, "green") * greens.length)];
        spots[id] = { does, at: { x: g.x, y: g.y } };
        places.push({ id, does, home: node.id, x: g.x, y: g.y, ground: `${g.x},${g.y}` });
      }
    }
  }
  const streets = { points: town.streets!.points.map(([x, y]) => ({ x, y })), links: town.streets!.links };
  return { city: { streets, residents, places }, spots };
}
