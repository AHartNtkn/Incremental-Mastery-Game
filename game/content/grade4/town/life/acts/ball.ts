/** Ball: two friends pass a striped ball, one soft bounce on the way.
 *  The hands are at a different height and reach on every kind of resident, so whoever is near the ball draws it (in
 *  `hold`, from their real hands) and the ball is a thing of its own only in the middle of its way. The two meet at the
 *  same fixed points, (-EDGE, ZE) and (EDGE, ZE), so it never jumps. */
import type { Dot, Solids } from "../../../../../src/life/draw";
import type { Act, Hold, Pose, Thing } from "../../../../../src/life/figure";
import { mod, smooth, span } from "../../../../../src/life/motion";
import { C45, round } from "../../../../../src/life/pixels";

const LOOP = 72;
const SEATS = [{ x: -2.5, y: 0, face: 1 as const }, { x: 2.5, y: 0, face: 3 as const }];
const HALF = LOOP / 2;               // one throw and one catch
const GO = 8, FLY = 18, END = 3;     // frame of release; frames in the air; how many of those at each end are drawn from the hands
const EDGE = .9, ZE = 1.35;          // where the thing takes over from the hands, and the height there
const R = .35, LOW = .33;            // the ball; its middle as it touches the ground

/** A key pose: frame, forward, up, out, lean in. */
type Key = [number, number, number, number, number];
/** Eased between key poses. */
function keys(t: Key[], h: number): [number, number, number, number] {
  for (let i = 0; i + 1 < t.length; i++) {
    const a = t[i], b = t[i + 1];
    if (a[0] <= h && h <= b[0]) {
      const u = smooth(span(h, a[0], b[0])), at = (j: 1 | 2 | 3 | 4) => a[j] + (b[j] - a[j]) * u;
      return [at(1), at(2), at(3), at(4)];
    }
  }
  throw new Error(`no key pose at frame ${h}`);
}
const HOLD = [.3, -.11, -.22, 0] as const, REST = [0, -.37, .07, 0] as const;
const THROW: Key[] = [[0, ...HOLD], [3, ...HOLD], [6, .14, -.24, -.22, 0], [8, .42, -.04, -.2, .1], [11, .44, -.02, -.16, .1], [17, ...REST], [36, ...REST]];
const CATCH: Key[] = [[0, ...REST], [12, ...REST], [20, .4, -.09, -.18, .2], [26, .4, -.11, -.22, .2], [29, .18, -.17, -.22, 0], [33, ...HOLD], [36, ...HOLD]];

/** The ball with its middle x across and z up: a solid for the shadow, and over it its own pixels, red with a white
 *  band that turns as it goes. Returns the pixels. */
function paint(s: Solids, x: number, z: number, angle: number, squash = 1): Dot[] {
  s.ball("#d9483f", x, 0, z, R - .03, squash);
  const cx = x * 10, rx = 3.5 * (2 - squash), rv = 3.5 * squash, cv = z * C45 * 10 - 3.5 * (1 - squash) * C45;
  const ax = Math.cos(angle), av = Math.sin(angle), m: Dot[] = [];
  for (let c = Math.floor(cx - 5); c < Math.ceil(cx + 5); c++) {
    for (let r = Math.floor(cv - 5); r < Math.ceil(cv + 5); r++) {
      const u = (c + .5 - cx) / rx, v = (r + .5 - cv) / rv, q = u * u + v * v;
      if (q > 1.04) continue;
      const band = Math.abs(u * ax + v * av) < .34, light = -.6 * u + .7 * v;   // lit from the upper left
      const colour = q > .6 && light < -.25 ? (band ? "#b4a9c4" : "#8e2f4c") : light > .55 && !band ? "#f07a5c" : band ? "#f8f4e6" : "#d9483f";
      m.push([(c + .5) / 10, 0, (r + .5) / (10 * C45), colour]);
    }
  }
  return m;
}

const turn = (x: number) => 2.2 + x * 1.1;

/** Which seat threw last, and how many frames ago. */
function flight(k: number): [number, number] {
  const h = mod(k - GO, LOOP);
  return [Math.floor(h / HALF), h % HALF];
}

/** Where the ball is when it is a thing of its own, else nothing: x, z. */
function middle(k: number): [number, number] | undefined {
  const [who, t] = flight(k);
  if (!(END <= t && t <= FLY - END)) return;
  const x = -EDGE + 2 * EDGE * (t - END) / (FLY - 2 * END), s = 1 - Math.abs(x) / EDGE;
  return [who ? -x : x, ZE - (ZE - LOW) * s * s];
}

const across = (k: number) => { const b = middle(k); return b ? round(b[0] * 10) / 10 : 0; };   // on whole pixels, as the residents are

/** The ball alone in the air. Its solid and shadow stand a hair behind the residents and its pixels a hair in front, so
 *  its shadow never falls over a face and theirs never over it. */
function alone(s: Solids, k: number, pixels: boolean): Dot[] {
  const b = middle(k);
  if (!b) return [];
  const [x, z] = b, m = paint(s, x - across(k), z, turn(x), Math.abs(z - LOW) < .02 ? .82 : 1);
  if (!pixels) return [];
  s.list.length = 0;
  return m;
}
/** An upgrade's own thing in the air, all of it in one piece. */
function theirs(s: Solids, k: number, thing: Thing): Dot[] | void {
  const b = middle(k);
  if (b) return thing(s, b[0] - across(k), 0, b[1], k);
}

function pose(i: number, k: number, thing?: Thing): Pose {
  const thrower = Math.floor(k / HALF) % 2 === i, [fwd, up, out, lean] = keys(thrower ? THROW : CATCH, k % HALF);
  const way = i === 0 ? 1 : -1, dx = way * round(lean * 10) / 10, x0 = SEATS[i].x + dx;
  const [who, t] = flight(k);
  // Is the ball this one's to draw: held, just leaving, or just arriving.
  const how = who === i && t < END ? "out" : who !== i && t > FLY - END ? (t >= FLY ? "held" : "in") : undefined;
  const hold: Hold = (s, p, hands) => {
    // In the hands: a little ahead of them and above.
    const hx = hands.reduce((a, q) => a + q[0], 0) / hands.length + p.fx * .2 + x0, hz = hands.reduce((a, q) => a + q[2], 0) / hands.length + .2;
    let x = hx, z = hz;
    if (how === "out") {
      const u = t / END;
      x = hx + (-way * EDGE - hx) * u; z = hz + (ZE - hz) * Math.sin(u * Math.PI / 2);
    } else if (how === "in") {
      const u = (t - (FLY - END)) / END;
      x = way * -EDGE + (hx + way * EDGE) * u; z = ZE + (hz - ZE) * (1 - Math.cos(u * Math.PI / 2));
    }
    const m: Dot[] = thing ? [...(thing(s, x - x0, 0, z, k) ?? [])] : paint(s, x - x0, z, turn(x));
    const near = hands.reduce((a, q) => (q[1] < a[1] ? q : a));   // the near hand stays in sight, cupping it
    if (how === "held" || t === 0) for (const e of [0, p.fx * .1]) m.push([near[0] + e, near[1], near[2], "#38343f"]);
    return m;
  };
  return {
    dx, arms: [[-1, out, fwd, up], [1, out, fwd, up]], hold: how ? hold : undefined,
    blink: (i === 0 ? [15, 16, 50, 51] : [33, 34, 68, 69]).includes(k),
  };
}

export default {
  loop: LOOP,
  when: ["recess"],
  seats: SEATS,
  least: 2,
  pose,
  stand: [
    { x: across, y: .01, draw: (s, k, thing) => (thing ? theirs(s, k, thing) : alone(s, k, false)) },
    { x: across, y: -.01, draw: (s, k, thing) => (thing ? [] : alone(s, k, true)) },
  ],
} satisfies Act;
