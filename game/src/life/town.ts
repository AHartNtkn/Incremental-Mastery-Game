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
/** Frames of an activity in a second. */
export const FRAMES = 12;
/** The colours of residents whose building doesn't say yet. */
const COLOURS = ["blue", "red", "green", "yellow", "purple", "orange", "teal", "pink", "leaf", "navy", "soil"];

/** What two people do at a door when one calls on the other. It is no building's own, so no building plans it. */
const CHAT = "chat";
/** Being about at a building that has small moments: no file draws it, they just look on from its left corner between two of them. */
const ABOUT = "about";
/** How near, in the town's pixels, a small moment may be to those who are in the middle of something, or between them. */
const ELBOW = 22;
const DAY = ["morning", "recess", "lunch", "clubs", "evening"];

/** Somewhere to do something, as drawn: the act's middle, and what it is sorted by when it isn't out on open ground. A
 *  spot up on a building is reached by its door, which is where its place in the city is. */
export type Spot = {
  does: string; at: Point;
  /** For one that belongs to a building: the front of that building, and how high up the spot is, in the town's pixels. */
  on?: { front: number; up: number };
  /** The building, and whether it is a creature's, which is there all day. */
  home?: string; creature?: boolean;
  /** The upgrades that building has. */
  has?: Set<string>;
};
/** What a spot's figure with its foot at y is sorted by: on a building, just after it, the nearer the later; else where it stands. */
export function depthAt(s: Spot, y: number): number {
  if (!s.on) return y - FOOT;
  const nearer = y + s.on.up - s.on.front;
  return s.on.front - FOOT + 1 + (nearer > 0 ? nearer : nearer / 100);
}
/** The file of an activity: `<name>@<building>`, drawn for that building's story and fitted to its picture, or else the one
 *  everybody has, which brings what it needs and so belongs on open ground. */
export const actOf = (acts: Record<string, Act>, does: string, home: string) => {
  const name = does.trim().toLowerCase().replace(/\s+/g, "-"), own = `${name}@${home.replaceAll(":", "-")}`;
  return acts[own] ? own : acts[name] && acts[name].when.length ? name : undefined;
};

export const rulesOf = (acts: Record<string, Act>): Rules => ({
  day: DAY, part: 60, pace: 10.5, reach: 400, spread: 8, apart: 500, small: { every: 12, chance: .5, reach: 260 }, chat: CHAT in acts ? CHAT : undefined, about: ABOUT,
  activities: { [ABOUT]: { when: DAY, least: 1, seats: [{ x: 0, y: 0, face: 1 }] }, ...Object.fromEntries(Object.entries(acts).map(([name, a]): [string, Activity] => [name, { lasts: a.loop / FRAMES, beat: a.instead && acts[a.instead] ? acts[a.instead].loop / FRAMES : undefined, when: a.when, least: a.least, seats: a.seats.map((s) => ({ x: s.x * ACROSS, y: -s.y * AWAY, face: s.face })) }])) },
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

/** How far a point is from the line between two others. */
function off(p: Point, a: Point, b: Point): number {
  const x = b.x - a.x, y = b.y - a.y, k = Math.max(0, Math.min(1, ((p.x - a.x) * x + (p.y - a.y) * y) / (x * x + y * y || 1)));
  return Math.hypot(p.x - a.x - k * x, p.y - a.y - k * y);
}

/** The city with these buildings, each with the upgrades bought there. */
export function cityOf(town: Town, built: { node: Node; upgrades: Flourish[] }[]): { city: City; spots: Record<string, Spot> } {
  const acts = town.life!.acts, names = Object.keys(acts).filter((a) => a !== CHAT && acts[a].when.length && !a.includes("@")).sort(), spots: Record<string, Spot> = {}, places: Place[] = [];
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
      const does = life.does && actOf(acts, life.does, node.id), id = `${node.id}/${does}`;
      if (!does || !(life.needs ?? []).every((u) => has.has(u))) continue;
      if (life.at && !life.out && does.includes("@")) {
        const [x, y, z] = life.at, at = { x: plot.x + x * ACROSS, y: plot.y + FOOT - (y + z) * AWAY }, seat = acts[does].seats[0] ?? { x: 0, y: 0 };
        // `at` is where the first of them stands, or a creature's middle
        const middle = { x: at.x - seat.x * ACROSS, y: at.y + seat.y * AWAY };
        // what is up on it, or behind its front, is reached through the door
        const up = z > .5 || y > 0;
        spots[id] = { does, at: middle, on: { front: plot.y + FOOT, up: z * AWAY }, home: node.id, creature: !acts[does].seats.length, has };
        // one activity at a time at a building: they share its floor, and often its creature
        const instead = acts[does].instead;
        if (acts[does].seats.length) places.push({ id, does, home: node.id, small: life.small, up, ground: life.small ? undefined : node.id, meets: instead && `${node.id}/${instead}`, ...(up ? door(node.id) : middle) });
      } else if (greens.length && !life.small && !life.creature) {
        const g = greens[Math.floor(chance(id, "green") * greens.length)];
        spots[id] = { does, at: { x: g.x, y: g.y } };
        places.push({ id, does, home: node.id, x: g.x, y: g.y, ground: `${g.x},${g.y}` });
      }
    }
    // A small moment keeps out of the way of what goes on in the same corner of the building.
    const mine = places.filter((p) => p.home === node.id && spots[p.id]?.home), seats = (p: Place) => acts[p.does].seats.map((s) => ({ x: spots[p.id].at.x + s.x * ACROSS, y: spots[p.id].at.y - s.y * AWAY }));
    for (const p of mine) if (p.small) p.crowds = mine.filter((q) => !q.small && seats(q).some((a, i, all) => all.slice(i).some((c) => seats(p).some((b) => off(b, a, c) < ELBOW)))).map((q) => q.id);
    if (places.some((p) => p.small && p.home === node.id)) places.push({ id: `${node.id}/${ABOUT}`, does: ABOUT, home: node.id, x: plot.x - (plot.width / 2 + .7) * ACROSS, y: plot.y + FOOT + STEP });
  }
  const streets = { points: town.streets!.points.map(([x, y]) => ({ x, y })), links: town.streets!.links };
  return { city: { streets, residents, places }, spots };
}
