// The residents' lives. Nothing here knows any particular building, upgrade or resident: a building brings the
// resident who lives there, an upgrade brings a place where something can be done, and this file works out from
// those who does what, when, with whom, and how they walk there.
//
// The town keeps its own clock (seconds of the town being watched), so its day goes on from where the player
// left it, and every player sees all of it whatever the hour they play at. A day is a list of parts. In each
// part everyone who can has one outing: a place whose activity belongs to that part of the day, near enough to
// walk to, with friends when it takes more than one. Each resident goes round the places near them day by day,
// so every place gets its turn. What an activity looks like is art (one drawing per seat and frame); here it is
// only its seats and when it is done.

import { along, walks, way, type Streets, type Way, type XY } from "./streets";

/** Something residents do: which parts of the day it belongs to, and its seats, measured from the place. The
 *  first `least` seats must be taken for it to happen; the rest are for whoever else comes. */
export type Activity = {
  when: string[]; seats: (XY & { face: number })[]; least: number;
  /** Seconds it takes to go through once. */
  lasts?: number;
  /** It begins only at a whole number of these seconds of the town's time. */
  beat?: number;
};
/** Somewhere to do it, and the building it belongs to (none for the city's own). `ground`: the open ground it is
 *  brought out to, such as a neighborhood's square, which holds one thing at a time. `small`: a little moment, gone
 *  through once now and then by whoever is near. `up`: reached by going in at the door, which is where it is here. `meets`: a creature
 *  it needs to itself. `crowds`: the places a small moment would stand in the way at:
 *  it keeps clear of what goes on there, or they wait for it before they begin. */
export type Place = XY & { id: string; does: string; home?: string; ground?: string; small?: boolean; up?: boolean; meets?: string; crowds?: string[] };
export type Resident = { id: string; kind: string; home: XY; friends: string[] };
export type City = { streets: Streets; residents: Resident[]; places: Place[] };
export type Rules = {
  /** The parts of the day in order, and how many seconds each lasts. */
  day: string[]; part: number;
  /** Units walked a second, and the furthest anyone walks from home for an outing. */
  pace: number; reach: number;
  /** Over how many seconds a part's setting-out is spread, so the city never moves all at once. */
  spread: number;
  /** How often a building may have a small moment, in seconds, how likely it then is, and how far anyone comes for it. */
  small?: { every: number; chance: number; reach: number };
  /** The activity of being about at a building that has small moments, doing one after another. */
  about?: string;
  /** How far apart two places must be for the same activity to go on at both. */
  apart: number;
  activities: Record<string, Activity>;
  /** The activity two people have at a door when one calls on the other, if there is one. */
  chat?: string;
};
/** What someone has for a part of the day: a seat at a place, or home. */
type Outing = { place?: Place; seat: number; to: XY; face: number; hello?: boolean };
type Trip = { way?: Way; leaves: number; arrives: number; outing: Outing; /** What they left for a small moment and go back to. */ back?: Outing; /** They come out of a door. */ door?: boolean;
  /** Until they leave they are still at this, which began then. */ still?: { outing: Outing; from: number } };
/** One resident as they are now. `step`: how far they have walked, when walking. `doing`: the activity, their
 *  seat and the seconds since everyone was there; absent while they only stand and wait.
 *  `there`: the place they have reached, so what the activity needs can be set out. `hello`: just moved in, and
 *  greeting the street from the doorstep. `inside`: gone in at the door, on the way up or down. */
export type Now = XY & { id: string; kind: string; face: number; step?: number; home?: boolean; hello?: boolean; inside?: boolean; there?: string; doing?: { what: string; at: string; seat: number; for: number } };

/** An even number in [0, 1) from words: the same words always give the same number. */
export function chance(...words: (string | number)[]): number {
  let h = 2166136261;
  for (const c of words.join("/")) h = Math.imul(h ^ c.charCodeAt(0), 16777619);
  h ^= h >>> 15; h = Math.imul(h, 2246822507); h ^= h >>> 13;
  return (h >>> 0) / 4294967296;
}
/** Where one goes to take a seat: to the door, if it is reached by one. */
const seatAt = (p: Place, s: XY): XY => (p.up ? { x: p.x, y: p.y } : { x: p.x + s.x, y: p.y + s.y });
/** Seconds a small moment may run into the next part of the day. */
const LATE = 40;
/** Seconds between going in at a door and being seen again. */
const INSIDE = .8;
const near = (a: XY, b: XY) => Math.hypot(a.x - b.x, a.y - b.y);

/** How far it is to walk, kept for the streets, which don't change. */
const measures = new WeakMap<Streets, ReturnType<typeof walks>>();
function walk(s: Streets, a: XY, b: XY): number {
  let far = measures.get(s);
  if (!far) measures.set(s, (far = walks(s)));
  return far(a, b);
}

/** Who goes where in one part of one day. */
export function plan(city: City, rules: Rules, day: number, part: number): Map<string, Outing> {
  const close = (r: Resident, p: Place) => walk(city.streets, r.home, p) <= rules.reach;
  const name = rules.day[part], out = new Map<string, Outing>(), used = new Set<string>(), busy: Place[] = [];
  const open = city.places.filter((p) => !p.small && rules.activities[p.does].when.includes(name));
  const order = [...city.residents].sort((a, b) => chance(a.id, day, part) - chance(b.id, day, part));
  const seat = (r: Resident, place: Place, k: number) => {
    const s = rules.activities[place.does].seats[k];
    out.set(r.id, { place, seat: k, to: seatAt(place, s), face: s.face });
  };
  for (const r of order) {
    if (out.has(r.id)) continue;
    // What is near, in an order that is this resident's own, taken up one further each day.
    const list = open.filter((p) => close(r, p)).sort((a, b) => chance(r.id, a.id) - chance(r.id, b.id));
    for (let i = 0; i < list.length; i++) {
      const place = list[(i + day) % list.length], does = rules.activities[place.does];
      if (used.has(place.ground ?? place.id)) continue;
      // The same thing is never done twice within sight at one time.
      if (place.does !== rules.about && busy.some((p) => p.does === place.does && near(p, place) < rules.apart)) continue;
      // Friends first, then whoever lives nearest, each only if it is near enough to them too.
      const company = order.filter((o) => o !== r && !out.has(o.id) && close(o, place))
        .sort((a, b) => Number(r.friends.includes(b.id)) - Number(r.friends.includes(a.id)) || near(a.home, place) - near(b.home, place));
      if (company.length + 1 < does.least) continue;
      used.add(place.ground ?? place.id);
      busy.push(place);
      [r, ...company].slice(0, does.seats.length).forEach((o, k) => seat(o, place, k));
      break;
    }
  }
  // Whoever has nothing on may be called on at home by a friend, or else by a neighbor, for a chat at the door.
  const chat = rules.chat, two = chat ? rules.activities[chat] : undefined;
  if (chat && two) for (const r of order) {
    if (out.has(r.id) || chance(r.id, day, part, "calls") > .6) continue;
    const at = order.filter((o) => o !== r && !out.has(o.id) && close(r, { ...o.home, id: "", does: chat }))
      .sort((a, b) => Number(r.friends.includes(b.id)) - Number(r.friends.includes(a.id)) || near(a.home, r.home) - near(b.home, r.home))[0];
    if (at) [at, r].forEach((o, k) => seat(o, { id: `${at.id}/door`, does: chat, home: at.id, ...at.home }, k));
  }
  for (const r of order) if (!out.has(r.id)) out.set(r.id, { seat: 0, to: r.home, face: 0 });
  return out;
}

/** The city living: ask it for the residents at a town time that never goes back. */
export class Life {
  private trips = new Map<string, Trip>();
  private known = new Set<string>();
  private part = -1;
  private turn = -1;
  /** The small moment each building had last. */
  private had = new Map<string, string>();
  /** Until when a place has to wait for a small moment that would be in its way. */
  private held = new Map<string, number>();
  constructor(private city: City, private rules: Rules) {}

  /** The city has changed: a building or an upgrade was added. */
  change(city: City) { this.city = city; }

  private set(r: Resident, o: Outing, from: XY, leaves: number, back?: Outing) {
    const w = way(this.city.streets, from, o.to), was = this.trips.get(r.id);
    this.trips.set(r.id, { way: w, leaves, arrives: leaves + (w?.length ?? 0) / this.rules.pace, outing: o, back, door: was?.outing.place?.up && was.arrives <= leaves });
  }
  /** When a place is free of those who are still finishing something there, or on the same ground, or with the same creature. */
  private free(p: Place): number {
    let at = this.held.get(p.id) ?? -Infinity;
    for (const { still, leaves } of this.trips.values()) {
      const q = still?.outing.place;
      if (q && (q.id === p.id || (p.ground && q.ground === p.ground) || (p.meets && q.meets === p.meets))) at = Math.max(at, leaves);
    }
    return at;
  }
  /** When what goes on at each place began, for those where everyone needed has come. */
  private begun(): Map<string, number> {
    const last = new Map<string, number>(), there = new Map<string, number>(), at = new Map<string, Place>();
    for (const { outing: o, arrives } of this.trips.values())
      if (o.place && o.seat < this.rules.activities[o.place.does].least) {
        at.set(o.place.id, o.place);
        last.set(o.place.id, Math.max(last.get(o.place.id) ?? -Infinity, arrives));
        there.set(o.place.id, (there.get(o.place.id) ?? 0) + 1);
      }
    return new Map([...at].flatMap(([id, p]): [string, number][] => {
      const { least, beat } = this.rules.activities[p.does], from = Math.max(last.get(id)! + (p.up ? INSIDE : 0), this.free(p));
      return there.get(id) === least ? [[id, beat ? Math.ceil(from / beat - 1e-6) * beat : from]] : [];
    }));
  }
  /** Now and then a building has a small moment: someone near who has nothing on goes and does it once, or someone who
   *  only keeps others company there, and then goes back. */
  private moments(t: number) {
    const s = this.rules.small, ends = (Math.floor(t / this.rules.part) + 1) * this.rules.part;
    const begun = this.begun();
    for (const r of this.city.residents) {
      const trip = this.trips.get(r.id)!, p = trip.outing.place;
      if (p?.small && t >= (begun.get(p.id) ?? (t < trip.arrives + 30 ? Infinity : 0)) + (this.rules.activities[p.does].lasts ?? 0))
        this.set(r, trip.back ?? { seat: 0, to: r.home, face: 0 }, trip.outing.to, t);
    }
    if (!s) return;
    const turn = Math.floor(t / s.every);
    if (turn === this.turn) return;
    const first = this.turn < 0;
    this.turn = turn;
    if (first) return;
    const by = new Map<string, Place[]>();
    for (const p of this.city.places) if (p.small && p.home) by.set(p.home, [...(by.get(p.home) ?? []), p]);
    for (const [home, all] of by) {
      const about = (at?: Place) => at?.home === home && at.does === this.rules.about;
      if (chance(home, turn, "moment") >= s.chance && ![...this.trips.values()].some((x) => about(x.outing.place))) continue;
      const now = [...this.trips.values()].flatMap((x) => (x.outing.place ? [x.outing.place] : []));
      const going = new Set([...[...begun].flatMap(([id, from]) => (from <= t ? [id] : [])), ...[...this.trips.values()].flatMap((x) => (x.still?.outing.place && t < x.leaves ? [x.still.outing.place.id] : []))]);
      const fresh = all.filter((p) => (all.length === 1 || p.id !== this.had.get(home)) && !p.crowds?.some((id) => going.has(id)));
      if (!fresh.length) continue;
      const p = fresh[Math.floor(chance(home, turn, "which") * fresh.length)], does = this.rules.activities[p.does];
      if (now.some((q) => (q.small && q.home === home) || (p.meets && q.meets === p.meets)) || t < this.free(p)) continue;
      // When someone who sets out at once is there, and how long they first wait so as to be there when the creature's own story comes round.
      const there = (r: Resident) => t + walk(this.city.streets, this.trips.get(r.id)!.outing.to, p) / this.rules.pace + (p.up ? INSIDE : 0) + .5;
      const wait = (r: Resident) => (does.beat ? Math.ceil(there(r) / does.beat) * does.beat - there(r) : 0);
      const free = this.city.residents.filter((r) => {
        const x = this.trips.get(r.id)!, at = x.outing.place;
        if (t < x.arrives || x.outing.hello) return false;
        if (about(at) ? false : at ? at.small || at.home !== home || x.outing.seat < this.rules.activities[at.does].least : walk(this.city.streets, r.home, p) > s.reach) return false;
        // It may run a little over into the next part of the day.
        return there(r) + wait(r) + (does.lasts ?? 0) < ends + LATE;
      }).sort((a, b) => near(this.trips.get(a.id)!.outing.to, p) - near(this.trips.get(b.id)!.outing.to, p));
      if (free.length < does.least) continue;
      this.had.set(home, p.id);
      const until = Math.max(...free.slice(0, does.least).map((r) => there(r) + wait(r))) + (does.lasts ?? 0);
      for (const id of p.crowds ?? []) this.held.set(id, until);
      free.slice(0, does.seats.length).forEach((r, k) => {
        const x = this.trips.get(r.id)!, q = does.seats[k];
        this.set(r, { place: p, seat: k, to: seatAt(p, q), face: q.face }, x.outing.to, t + wait(r), x.outing);
      });
    }
  }
  private where(r: Resident, t: number): XY {
    const trip = this.trips.get(r.id);
    if (!trip) return r.home;
    return trip.way && t < trip.arrives ? along(trip.way, Math.max(0, t - trip.leaves) * this.rules.pace) : trip.outing.to;
  }

  at(t: number): Now[] {
    const { part, day, spread, activities, pace } = this.rules, all = Math.floor(t / part);
    if (all !== this.part) {
      const first = this.part < 0, start = all * part;
      // What goes on at a building is a story, and is told to its end; so is a small moment.
      const begun = first ? new Map<string, number>() : this.begun();
      const next = plan(this.city, this.rules, Math.floor(all / day.length), all % day.length);
      for (const r of this.city.residents) {
        const o = next.get(r.id)!;
        // Opening the game finds everyone already at what they were doing, each place at a moment of its own.
        if (first) { const since = o.place ? -600 * chance(o.place.id) : 0; this.trips.set(r.id, { leaves: since, arrives: since, outing: o }); }
        else {
          const was = this.trips.get(r.id), p = was?.outing.place, from = p && begun.get(p.id), lasts = p && activities[p.does].lasts;
          if (was && p?.small) { was.back = o; continue; }
          const going = was && p?.home && p.does !== this.rules.about && p.does !== this.rules.chat && lasts && from !== undefined && from < t ? { outing: was.outing, from } : undefined;
          this.set(r, o, this.where(r, t), going ? going.from + Math.ceil((t - going.from) / lasts!) * lasts! : start + spread * chance(r.id, all, "leaves"));
          if (going) this.trips.get(r.id)!.still = going;
        }
      }
      if (first) for (const p of this.city.places) this.known.add(p.id);
      this.part = all;
    }
    // Someone who has just moved in steps out to say hello. Something just made: its own resident goes to try it at once, whatever
    // the part of the day, and takes along friends with nothing on.
    for (const r of this.city.residents) if (!this.trips.has(r.id)) this.set(r, { seat: 0, to: r.home, face: 0, hello: true }, r.home, t);
    for (const p of this.city.places) {
      if (this.known.has(p.id)) continue;
      this.known.add(p.id);
      const owner = this.city.residents.find((r) => r.id === p.home);
      if (!owner) continue;
      // Ground that is in use is left to those using it: the new thing has its turn in a later part.
      if ([...this.trips.values()].some((x) => (p.ground && x.outing.place?.ground === p.ground) || (p.meets && x.outing.place?.meets === p.meets))) continue;
      const does = activities[p.does];
      const free = this.city.residents.filter((r) => r !== owner && !this.trips.get(r.id)!.outing.place)
        .sort((a, b) => near(a.home, p) - near(b.home, p));
      if (free.length + 1 < does.least) continue;
      [owner, ...free].slice(0, does.seats.length).forEach((r, k) => {
        const s = does.seats[k];
        this.set(r, { place: p, seat: k, to: seatAt(p, s), face: s.face }, this.where(r, t), t + k);
      });
    }
    this.moments(t);
    // An activity begins when everyone it needs is there.
    // If one of them was called away, the others stand about until the next part of the day.
    const begun = this.begun();
    return this.city.residents.map((r) => {
      const trip = this.trips.get(r.id)!, o = trip.outing, still = trip.still;
      if (still?.outing.place && t < trip.leaves) {
        const { place, seat, face, to } = still.outing;
        return { id: r.id, kind: r.kind, ...to, face, there: place.id, doing: { what: place.does, at: place.id, seat, for: t - still.from } };
      }
      if (trip.door && t >= trip.leaves && t < trip.leaves + INSIDE) return { id: r.id, kind: r.kind, ...this.where(r, t), face: 0, inside: true };
      if (trip.way && t < trip.arrives) {
        const far = Math.max(0, t - trip.leaves) * pace, p = along(trip.way, far);
        return t < trip.leaves ? { id: r.id, kind: r.kind, x: p.x, y: p.y, face: 0 } : { id: r.id, kind: r.kind, ...p, step: far };
      }
      const now: Now = { id: r.id, kind: r.kind, ...o.to, face: o.face };
      if (!o.place) return o.hello ? { ...now, hello: true } : { ...now, home: true };
      now.there = o.place.id;
      const since = t - (begun.get(o.place.id) ?? Infinity);
      return since < 0 ? { ...now, inside: o.place.up } : { ...now, doing: { what: o.place.does, at: o.place.id, seat: o.seat, for: since } };
    });
  }
}
