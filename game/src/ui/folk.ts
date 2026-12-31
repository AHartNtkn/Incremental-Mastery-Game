// The residents, on the screen: asks the city's life (src/life/) who is where at this second of the town's own day, and
// shows each of them, with what they have around them. The day goes on from where the player left it, only while the town
// is being watched and nothing else has the player's eye.

import { useEffect, useRef, type RefObject } from "react";
import type { Flourish, Node } from "../content/schema";
import type { Town } from "../content/town";
import { draw } from "../life/draw";
import { figure, SIZE, THING, type Act, type Face, type Look, type Pose } from "../life/figure";
import { chance, Life, type Now } from "../life/life";
import { ACROSS, AWAY, cityOf, FOOT, looksOf, rulesOf, type Spot } from "../life/town";
import { lessMotion, type Frame } from "./motion";
import { Moving, type Figure, type Strip } from "./moving";

/** Drawings a second, and the pixels walked for each quarter of a stride. */
const RATE = 12, STRIDE = 3;
/** Seconds between two writings of the time of day. */
const WRITE = 10;

/** What a resident does by themselves, as the drawings of one strip: five from each side (four steps, and standing), then
 *  these from the front. */
const WAVES = [.22, .3, .38, .3].map((out): Pose => ({ arms: [[1, out, 0, .42]] }));
const ALONE: Pose[] = [{ blink: true }, { sit: true }, { sit: true, blink: true }, ...WAVES];
const BLINK = 20, SIT = 21, WAVE = 23;

const nameOf = (l: Look) => `${l.kind}/${l.colour ?? ""}/${l.wears ?? ""}`;

class Folk {
  private life: Life;
  private moving: Moving;
  private spots: Record<string, Spot> = {};
  private strips = new Map<string, Strip>();
  private looks: Record<string, Look>;
  private signature = "";
  private written: number;
  view: Frame;

  constructor(layer: SVGGElement, private town: Town, built: Parameters<typeof cityOf>[1], view: Frame, private time: number) {
    this.looks = looksOf(town);
    this.view = view;
    this.written = time;
    this.moving = new Moving(layer);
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
  pass(seconds: number, keep?: string) {
    this.time += seconds;
    if (keep && this.time - this.written >= WRITE) { this.written = this.time; try { localStorage.setItem(keep, String(Math.floor(this.time))); } catch { /* the day starts over next time */ } }
    this.show();
  }
  close() { this.moving.close(); }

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

  private show() {
    const t = this.time, tick = Math.floor(t * RATE), all: Figure[] = [], about = new Map<string, number>();
    for (const r of this.life.at(t)) {
      const look = this.looks[r.id];
      if (!look) continue;
      const alone = this.alone(look), at = r.there ? this.spots[r.there] : undefined;
      if (r.there) about.set(r.there, Math.max(about.get(r.there) ?? -1, r.doing?.for ?? -1));
      if (at && r.doing) {
        const act = this.town.life!.acts[at.does], seat = act.seats[r.doing.seat], k = Math.floor(r.doing.for * RATE) % act.loop, pose = act.pose(r.doing.seat, k);
        const x = at.at.x + (seat.x + (pose.dx ?? 0)) * ACROSS, y = at.at.y - (seat.y + (pose.dy ?? 0)) * AWAY;
        all.push({
          id: r.id, x, y, depth: depthOf(at, y, r.doing.seat), k,
          strip: this.person(look, `${at.does}:${r.doing.seat}`, act.loop, (i) => { const p = act.pose(r.doing!.seat, i); return [p.face ?? seat.face, p]; }),
          until: { strip: alone, k: (pose.face ?? seat.face) * 5 + 4 },
        });
        continue;
      }
      all.push({ id: r.id, strip: alone, ...this.waiting(r, at, tick) });
    }
    // What an activity needs is set out as soon as someone has come for it.
    for (const [id, since] of about) {
      const at = this.spots[id];
      if (!at) continue;
      const act = this.town.life!.acts[at.does], k = since < 0 ? 0 : Math.floor(since * RATE) % act.loop;
      const thing = (part: string, make: (s: Parameters<Parameters<typeof draw>[0]>[0], i: number) => ReturnType<Parameters<typeof draw>[0]>) =>
        this.strip(`${at.does}:${part}`, () => ({ w: THING.w, h: THING.h, foot: THING.foot, n: act.loop, draw: (i) => draw((s) => make(s, i), THING.w, THING.h, THING.foot) }));
      act.flat?.forEach((f, i) => all.push({ id: `${id}:flat${i}`, x: at.at.x, y: at.at.y, depth: at.depth === undefined ? 0 : at.depth, ground: at.depth === undefined, k, strip: thing(`flat${i}`, f) }));
      act.stand?.forEach((o, i) => {
        const num = (v: number | ((k: number) => number)) => (typeof v === "number" ? v : v(k)), y = at.at.y - num(o.y) * AWAY;
        all.push({ id: `${id}:stand${i}`, x: at.at.x + num(o.x) * ACROSS, y, depth: depthOf(at, y, i), k, strip: thing(`stand${i}`, o.draw) });
      });
    }
    this.moving.show(all, this.view);
  }

  /** Someone who is walking, waiting for the others, or at their own door. */
  private waiting(r: Now, at: Spot | undefined, tick: number): { x: number; y: number; depth: number; k: number; gone?: boolean } {
    const blink = (tick + Math.floor(chance(r.id) * 40)) % 40 < 2, face = r.face, here = { x: r.x, y: r.y, depth: at?.depth ?? r.y - FOOT };
    if (r.step !== undefined) return { ...here, k: face * 5 + (Math.floor(r.step / STRIDE) % 4) };
    if (r.hello) return { ...here, k: tick % 60 < 28 ? WAVE + (Math.floor(tick / 3) % WAVES.length) : blink ? BLINK : 4 };
    if (!r.home) return { ...here, k: blink && face === 0 ? BLINK : face * 5 + 4 };
    // At home, they are as often on their doorstep as indoors.
    const spell = Math.floor((tick / RATE + chance(r.id, "spell") * 90) / 90), out = chance(r.id, spell, "out") < .55, sits = chance(r.id, spell, "sits") < .5;
    return { ...here, k: sits ? (blink ? SIT + 1 : SIT) : blink ? BLINK : 4, gone: !out };
  }
}
/** What stands on a building is sorted just after it; the rest by where it stands. */
const depthOf = (at: Spot, y: number, i: number) => (at.depth === undefined ? y - FOOT : at.depth + (y - at.at.y) * 1e-3 + i * 1e-6);
const sign = (built: { node: Node; upgrades: Flourish[] }[]) => built.map((b) => `${b.node.id}:${b.upgrades.map((u) => u.id)}`).join("|");

/** The residents of the buildings that stand, living in the layer among them. */
export function useFolk(layer: RefObject<SVGGElement | null>, town: Town, built: { node: Node; upgrades: Flourish[] }[], view: Frame, still: boolean, keep?: string) {
  const folk = useRef<Folk>(undefined), now = useRef({ still, view });
  now.current = { still, view };
  useEffect(() => {
    if (!layer.current || !town.life || !town.streets) return;
    let from = 0;
    try { from = Number(keep && localStorage.getItem(keep)) || 0; } catch { /* the day starts over */ }
    const f = (folk.current = new Folk(layer.current, town, built, view, from)), calm = lessMotion();
    let last = performance.now();
    const tick = () => {
      const at = performance.now(), gone = Math.min(.25, (at - last) / 1000);
      last = at;
      if (now.current.still || document.hidden) return;
      f.view = now.current.view;
      f.pass(calm ? 0 : gone, keep);
    };
    tick();
    const h = setInterval(tick, 1000 / RATE);
    return () => { clearInterval(h); f.close(); folk.current = undefined; };
  }, [town, keep]); // eslint-disable-line react-hooks/exhaustive-deps
  useEffect(() => folk.current?.change(built));
}
