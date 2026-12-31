// The residents, on the screen: asks the city's life (src/life/) who is where at this second of the town's own day, and
// shows each of them, with what they have around them. The day goes on from where the player left it, only while the town
// is being watched and nothing else has the player's eye.

import { useEffect, useRef } from "react";
import type { Flourish, Node } from "../content/schema";
import type { Town } from "../content/town";
import { draw } from "../life/draw";
import { figure, SIZE, THING, type Act, type Face, type Look, type Pose } from "../life/figure";
import { chance, Life, type Now } from "../life/life";
import { ACROSS, AWAY, cityOf, depthAt, FOOT, looksOf, rulesOf, type Spot } from "../life/town";
import { RATE, type Figure, type Mover, type Strip } from "./moving";

/** The pixels walked for each quarter of a stride. */
const STRIDE = 3;
/** Seconds between two writings of the time of day. */
const WRITE = 10;

/** What a resident does by themselves, as the drawings of one strip: five from each side (four steps, and standing), then
 *  these from the front. */
const WAVES = [.22, .3, .38, .3].map((out): Pose => ({ arms: [[1, out, 0, .42]] }));
const ALONE: Pose[] = [{ blink: true }, { sit: true }, { sit: true, blink: true }, ...WAVES];
const BLINK = 20, SIT = 21, WAVE = 23;

const nameOf = (l: Look) => `${l.kind}/${l.colour ?? ""}/${l.wears ?? ""}`;

class Folk implements Mover {
  private life: Life;
  private spots: Record<string, Spot> = {};
  private strips = new Map<string, Strip>();
  private looks: Record<string, Look>;
  /** Everyone as last shown, for whoever goes in or out of a building: they fade where they were. */
  private last = new Map<string, Figure>();
  private signature = "";
  private written: number;

  constructor(private town: Town, built: Parameters<typeof cityOf>[1], private time: number, private keep?: string) {
    this.looks = looksOf(town);
    this.written = time;
    const { city, spots } = cityOf(town, built);
    this.life = new Life(city, rulesOf(town.life!.acts));
    this.spots = spots;
    this.signature = sign(built);
  }
  change(built: Parameters<typeof cityOf>[1]) {
    if (sign(built) === this.signature) return;
    this.signature = sign(built);
    const { city, spots } = cityOf(this.town, built);
    this.spots = spots;
    this.life.change(city);
  }
  /** Lets so many seconds pass. */
  pass(seconds: number): Figure[] {
    const keep = this.keep;
    this.time += seconds;
    if (keep && this.time - this.written >= WRITE) { this.written = this.time; try { localStorage.setItem(keep, String(Math.floor(this.time))); } catch { /* the day starts over next time */ } }
    return this.show();
  }

  private strip(key: string, make: () => Omit<Strip, "key">): Strip {
    let s = this.strips.get(key);
    if (!s) this.strips.set(key, (s = { key, ...make() }));
    return s;
  }
  private person(look: Look, key: string, n: number, pose: (k: number) => [Face, Pose]): Strip {
    const kind = this.town.life!.kinds[look.kind];
    return this.strip(`${nameOf(look)}:${key}`, () => ({ w: SIZE.w, h: SIZE.h, foot: SIZE.foot, n, draw: (k) => { const [face, p] = pose(k); return figure(kind, look.colour, undefined, face, p); } }));
  }
  private alone = (look: Look) => this.person(look, "alone", 20 + ALONE.length, (k) => (k < 20 ? [Math.floor(k / 5) as Face, k % 5 < 4 ? { step: k % 5 } : {}] : [0, ALONE[k - 20]]));

  private show(): Figure[] {
    const t = this.time, tick = Math.floor(t * RATE), all: Figure[] = [], about = new Map<string, number>();
    for (const r of this.life.at(t)) {
      const look = this.looks[r.id];
      if (!look) continue;
      const before = this.last.get(r.id);
      if (r.inside && before) { all.push({ ...before, gone: true }); if (r.there) about.set(r.there, Math.max(about.get(r.there) ?? -1, -1)); continue; }
      const alone = this.alone(look), at = r.there ? this.spots[r.there] : undefined;
      if (r.there) about.set(r.there, Math.max(about.get(r.there) ?? -1, r.doing?.for ?? -1));
      if (at && r.doing) {
        const act = this.town.life!.acts[at.does], seat = act.seats[r.doing.seat], k = Math.floor(r.doing.for * RATE) % act.loop, pose = act.pose(r.doing.seat, k);
        const x = at.at.x + (seat.x + (pose.dx ?? 0)) * ACROSS, y = at.at.y - (seat.y + (pose.dy ?? 0)) * AWAY;
        all.push({
          id: r.id, x, y, depth: depthAt(at, y), k,
          strip: this.person(look, `${at.does}:${r.doing.seat}`, act.loop, (i) => { const p = act.pose(r.doing!.seat, i); return [p.face ?? seat.face, p]; }),
          until: { strip: alone, k: (pose.face ?? seat.face) * 5 + 4 },
        });
        continue;
      }
      all.push({ id: r.id, strip: alone, ...this.waiting(r, at, tick) });
    }
    this.last = new Map(all.map((f) => [f.id, f]));
    // Creatures are there all day, but for one that an activity going on there draws itself.
    const acts = this.town.life!.acts, drawn = new Set([...about].flatMap(([id, since]) => (since >= 0 && this.spots[id] ? [`${this.spots[id].home}/${acts[this.spots[id].does].instead}`] : [])));
    for (const [id, s] of Object.entries(this.spots)) if (s.creature && !drawn.has(`${s.home}/${s.does}`)) about.set(id, t);
    // What an activity needs is set out as soon as someone has come for it.
    for (const [id, since] of about) {
      const at = this.spots[id];
      if (!at) continue;
      const act = this.town.life!.acts[at.does], k = since < 0 ? 0 : Math.floor(since * RATE) % act.loop;
      const thing = (part: string, make: (s: Parameters<Parameters<typeof draw>[0]>[0], i: number) => ReturnType<Parameters<typeof draw>[0]>) =>
        this.strip(`${at.does}:${part}`, () => ({ w: THING.w, h: THING.h, foot: THING.foot, n: act.loop, draw: (i) => draw((s) => make(s, i), THING.w, THING.h, THING.foot) }));
      act.flat?.forEach((f, i) => all.push({ id: `${id}:flat${i}`, x: at.at.x, y: at.at.y, depth: at.on ? at.on.front - FOOT + .5 : 0, ground: !at.on, k, strip: thing(`flat${i}`, f) }));
      act.stand?.forEach((o, i) => {
        if (o.needs && !at.has?.has(o.needs)) return;
        const num = (v: number | ((k: number) => number)) => (typeof v === "number" ? v : v(k)), y = at.at.y - num(o.y) * AWAY;
        all.push({ id: `${id}:stand${i}`, x: at.at.x + num(o.x) * ACROSS, y, depth: depthAt(at, y), k, strip: thing(`stand${i}`, o.draw) });
      });
    }
    return all;
  }

  /** Someone who is walking, waiting for the others, or at their own door. */
  private waiting(r: Now, at: Spot | undefined, tick: number): { x: number; y: number; depth: number; k: number; gone?: boolean } {
    const blink = (tick + Math.floor(chance(r.id) * 40)) % 40 < 2, face = r.face, here = { x: r.x, y: r.y, depth: r.y - FOOT };
    if (r.inside) return { ...here, k: 4, gone: true };
    if (r.step !== undefined) return { ...here, k: face * 5 + (Math.floor(r.step / STRIDE) % 4) };
    if (r.hello) return { ...here, k: tick % 60 < 28 ? WAVE + (Math.floor(tick / 3) % WAVES.length) : blink ? BLINK : 4 };
    if (!r.home) return { ...here, k: blink && face === 0 ? BLINK : face * 5 + 4 };
    // At home, they are as often on their doorstep as indoors.
    const spell = Math.floor((tick / RATE + chance(r.id, "spell") * 90) / 90), out = chance(r.id, spell, "out") < .55, sits = chance(r.id, spell, "sits") < .5;
    return { ...here, k: sits ? (blink ? SIT + 1 : SIT) : blink ? BLINK : 4, gone: !out };
  }
}
const sign = (built: { node: Node; upgrades: Flourish[] }[]) => built.map((b) => `${b.node.id}:${b.upgrades.map((u) => u.id)}`).join("|");

/** The residents of the buildings that stand, for the moving layer (moving.ts); none in a town with no life of its own. */
export function useFolk(town: Town, built: { node: Node; upgrades: Flourish[] }[], keep?: string): Mover | undefined {
  const folk = useRef<{ town: Town; of: Folk }>(undefined);
  if (typeof window !== "undefined" && town.life && town.streets && folk.current?.town !== town) {
    let from = 0;
    try { from = Number(keep && localStorage.getItem(keep)) || 0; } catch { /* the day starts over */ }
    folk.current = { town, of: new Folk(town, built, from, keep) };
  }
  useEffect(() => folk.current?.of.change(built));
  return folk.current?.of;
}
