// A dolphin out in the bay: it surfaces, cruises with its fin up, makes one slow leap, and goes down again.

import type { Animal } from "../../../../../src/life/wild";
import type { Dot } from "../../../../../src/life/draw";
import { px, round } from "../../../../../src/life/pixels";

const LOOP = 480; // 40 seconds
const BACK = "#233461", SIDE = "#3e609d", SHEEN = "#8b7cac", BELLY = "#e6e3e3", UNDER = "#c8c1c8";
const DEEP = "#3d6db5", DEEPER = "#3e609d", FOAM = "#e6e3e3", SPRAY = "#b0d3db", RING = "#7bb4e0", FAINT = "#5596c4";

/** The moments of its round, in frames. */
const UP = 50, ROLL = 96, LEAP = 236, AIR = 26, CALM = LEAP + AIR + 40, LAST = 348, GONE = 420;

type P = [number, number];
const within = (x: number, y: number, [a, b, c]: P[]) => {
  const side = (p: P, q: P) => (q[0] - p[0]) * (y - p[1]) - (q[1] - p[1]) * (x - p[0]);
  const u = side(a, b), v = side(b, c), w = side(c, a);
  return (u >= 0 && v >= 0 && w >= 0) || (u <= 0 && v <= 0 && w <= 0);
};
/** Half widths of the body from its tail stock (-6.5) to the tip of its beak (9.5): [along, above, below]. */
const SHAPE = [[-7.5, .6, .6], [-6, .9, .8], [-3, 1.7, 1.5], [0, 2.5, 2.2], [3, 2.6, 2.3], [5.5, 2.3, 1.8], [6.8, 1.5, 1.2], [7.4, .6, 1], [9.8, .3, .8], [10, 0, 0]];
const DORSAL: P[] = [[-2, 1.8], [2.2, 2], [-2.2, 5.6]];
const FLIPPER: P[] = [[1.2, -1], [4, -1.2], [.4, -4.8]];
const FLUKES: P[][] = [[[-6.5, 0], [-10.4, 3.2], [-9, -.2]], [[-6.5, 0], [-10.4, -3], [-9, .2]]];

/** The colour at a place on the dolphin, `s` along it and `t` above its middle. */
function hide(s: number, t: number): string | undefined {
  const i = SHAPE.findIndex(([a]) => a > s);
  if (i > 0) {
    const [a, u0, d0] = SHAPE[i - 1], [b, u1, d1] = SHAPE[i], f = (s - a) / (b - a), up = u0 + (u1 - u0) * f, down = d0 + (d1 - d0) * f;
    if (t <= up && t >= -down) {
      const v = t / (t > 0 ? up : down);
      if (s > 7) return t > -.1 ? SIDE : UNDER;
      return v > .45 ? BACK : v > -.05 ? SIDE : v > -.45 ? SHEEN : s > -5 ? BELLY : SHEEN;
    }
  }
  if (within(s, t, DORSAL) || FLUKES.some((f) => within(s, t, f))) return BACK;
  if (within(s, t, FLIPPER)) return BACK;
}

/** It, with its middle `x` right and `high` above the water, its nose raised by `tilt`; only what is out of the water. */
function body(x: number, high: number, tilt: number, dir: number, back = false): Dot[] {
  const bend = back ? .06 : .018; // it humps its back to roll
  const dots = new Map<string, [number, number, string]>(), c = Math.cos(tilt), sn = Math.sin(tilt);
  const local = (i: number, j: number): P => {
    const s = i * c + j * sn, t = j * c - i * sn;
    return [s, t + bend * s * s - .5]; // arched: nose and tail hang a little
  };
  for (let j = Math.max(-13, -round(high)); j <= 13; j++) for (let i = -13; i <= 13; i++) {
    const found = new Map<string, number>();
    let n = 0;
    for (const a of [-.33, 0, .33]) for (const b of [-.33, 0, .33]) {
      const q = hide(...local(i + a, j + b));
      if (q) { n++; found.set(q, (found.get(q) ?? 0) + 1); }
    }
    if (n >= 4) dots.set(`${i},${j}`, [i, j, [...found].sort((p, q) => q[1] - p[1])[0][0]]);
  }
  const col = round(x), row = round(high);
  if (back) { // no water shows through under the hump
    const low = [...dots.values()].filter(([, j]) => j <= 2 - row);
    for (let j = -row; j <= 2 - row; j++) {
      const across = low.filter((d) => d[1] === j).map(([i]) => i);
      for (let i = Math.min(...across); i < Math.max(...across); i++) if (!dots.has(`${i},${j}`)) dots.set(`${i},${j}`, [i, j, SIDE]);
    }
  }
  // rolling, only its back shows: the pale underside stays under
  const out = [...dots.values()].map(([i, j, q]) => px(col + dir * i, row + j, back && (q === BELLY || q === UNDER || q === SHEEN) ? SIDE : q));
  // the eye, and a gleam along the back
  const at = (s: number, t: number): P => { const u = t - bend * s * s + .5; return [round(s * c - u * sn), round(s * sn + u * c)]; };
  for (const [s, t, q] of [[5.6, .3, "#10142b"], [2.6, 1.5, SHEEN], [3.6, 1.4, SHEEN]] as [number, number, string][]) {
    const [i, j] = at(s, t);
    if (dots.has(`${i},${j}`) && row + j >= 0) out.push(px(col + dir * i, row + j, q));
  }
  // white water where it breaks the surface
  const cut = [...dots.values()].filter(([, j]) => row + j === 0).map(([i]) => i);
  if (cut.length) {
    const a = Math.min(...cut) - 1, b = Math.max(...cut) + 1;
    for (let i = a; i <= b; i++) if (!back || i <= a + 1 || i >= b - 1 || i % 5 === 0) out.push(px(col + dir * i, -1, i === a || i === b ? FOAM : SPRAY));
    else out.push(px(col + dir * i, -1, DEEP));
    out.push(px(col + dir * (a - 2), -1, RING), px(col + dir * (b + 2), -1, RING));
  }
  return out;
}

/** Its dim shape under the water; `size` 0 to 3 as it comes up, `beat` moving its tail. */
function shade(size: number, beat: number, dir: number): Dot[] {
  const rows = [
    ["", "....ooooo....", "...ooooooo...", ""],
    ["", "t..ooooooooo....", "tooooooooooooo..", "....ooooooo....."],
    [".......f..........", "t....oooooooo.....", "toooooDDDDDDDooooo", "t...oooooooooooo..", "........f........."],
  ];
  const art = rows[size - 1], w = Math.max(...art.map((r) => r.length));
  return art.flatMap((r, j) => [...r].flatMap((q, i) => {
    if (q === ".") return [];
    const wag = i < 3 ? beat : 0;
    return [px(dir * (i - (w >> 1)), 1 - j + wag - 2, q === "D" ? DEEPER : DEEP)];
  }));
}

/** The fin cutting the water, `tall` 1 to 4, with its little wake. */
function fin(tall: number, ripple: number, dir: number): Dot[] {
  const art = [["..kk..", ".kkk..", "kkkks.", "kkkkks"], [".kk..", "kkks.", "kkkks"], ["kk..", "kkks"], ["kk"]][4 - tall];
  const out = art.flatMap((r, j) => [...r].flatMap((q, i) => (q === "." ? [] : [px(dir * (i - 3), art.length - 1 - j, q === "k" ? BACK : SIDE)])));
  for (let i = -3; i <= 3; i++) out.push(px(dir * i, -1, Math.abs(i) === 3 ? RING : i === 2 || i === -ripple ? FOAM : SPRAY));
  for (const i of [5, 6, 8 + ripple]) out.push(px(-dir * i, i < 7 ? -2 : -3, RING), px(-dir * i, i < 7 ? 0 : 1, RING));
  return out;
}

/** A ring on the water, `r` pixels to each side, broken and fading as it spreads. */
function ring(x: number, r: number, age: number): Dot[] {
  const out: Dot[] = [], seen = new Set<string>();
  for (let a = 0; a < 96; a++) {
    const th = a / 96 * 2 * Math.PI, i = round(x + r * Math.cos(th)), j = round(-1 + r * .42 * Math.sin(th));
    if (seen.has(`${i},${j}`) || (age > .45 && (a + 5) % 24 < 24 * (age - .35))) continue;
    seen.add(`${i},${j}`);
    out.push(px(i, j, age < .3 ? SPRAY : age < .7 ? RING : FAINT));
  }
  return out;
}

/** Spray and rings `f` frames after it left or met the water at `x`; `big` for the way down. */
function splash(x: number, f: number, big: boolean, dir: number): Dot[] {
  const out: Dot[] = [], life = big ? 36 : 26;
  if (f < 0 || f >= life) return out;
  out.push(...ring(x, 4 + f * (big ? .42 : .32), f / life));
  if (big && f > 9) out.push(...ring(x, 2 + (f - 9) * .34, (f - 9) / (life - 9)));
  const drops = big ? [[-.55, 1.5], [-.3, 2.1], [.05, 2.4], [.35, 1.9], [.65, 1.4], [-.8, 1], [.9, .9]] : [[-.5, 1.1], [-.15, 1.5], [-.75, .7]];
  for (const [i, [vx, vy]] of drops.entries()) {
    const y = vy * f - .14 * f * f;
    if (y >= 0) {
      const q = round(x + dir * (vx * f + (i - 3) * .6)), h = round(y);
      out.push(px(q, h, i % 2 ? SPRAY : FOAM));
      if (big && f < 8 && i < 4) out.push(px(q, h - 1, SPRAY));
    }
  }
  if (f < (big ? 8 : 5)) for (let i = -4; i <= 4; i++) {
    const h = (big ? 4 : 2) - Math.abs(i) * (big ? .8 : .5) - f * .4;
    for (let j = 0; j <= h; j++) if ((i + j + f) % 3) out.push(px(x + i, j, j > h - 1 ? FOAM : SPRAY));
  }
  return out;
}

/** A slow roll at the surface: back and fin come up, and go down nose first. `t` 0 to 1. */
const rolling = (t: number, dir: number) => body(0, round(-5 + 7 * Math.sin(Math.PI * t)), (.5 - t) * 1.1, dir, true);

export default {
  size: { w: 80, h: 44, foot: 32 },
  loop: LOOP,
  reach: { x: 36, y: 8 },
  step(k, n) {
    const t = (k + (n * 137) % LOOP) % LOOP, dir = n % 2 ? -1 : 1;
    if (t < UP || t >= GONE) return undefined;
    const beat = Math.floor(t / 8) % 2, ripple = Math.floor(t / 5) % 2;
    const at = (what: string, x: number) => ({ key: `${what} ${dir}`, x: dir * round(x) });
    const along = (from: number, to: number, a: number, b: number) => a + (b - a) * (t - from) / (to - from);
    if (t >= LEAP - 8 && t < CALM) return { key: `leap ${t - LEAP} ${dir}` };
    if (t < LEAP) {
      const x = along(UP, LEAP - 8, -34, -17);
      for (const s of [ROLL, ROLL + 48]) if (t >= s && t < s + 30) return at(`roll ${(t - s) >> 1}`, x);
      // under the water at first; then the fin shows, and slips under again before the leap
      const tall = Math.min(4, Math.floor((t - ROLL - 84) / 3) + 1, Math.floor((LEAP - 14 - t) / 3) + 1);
      if (tall > 0 && t >= ROLL + 84) return at(`fin ${tall} ${ripple} ${beat}`, x);
      return at(`deep ${Math.min(3, 1 + ((t - UP) >> 3))} ${beat}`, x);
    }
    const x = along(CALM, GONE, 16, 34);
    if (t >= LAST && t < LAST + 30) return at(`roll ${(t - LAST) >> 1}`, x);
    return at(`deep ${Math.min(3, 1 + ((GONE - 1 - t) >> 4), 1 + ((t - CALM) >> 3))} ${beat}`, x);
  },
  draw(_, key) {
    const [what, ...rest] = key.split(" "), v = rest.map(Number), dir = v[v.length - 1];
    if (what === "deep") return shade(v[0], v[1], dir);
    if (what === "roll") return [...ring(-dir, 8 + v[0] * .4, .4 + v[0] / 30), ...rolling(v[0] / 15, dir)];
    if (what === "fin") return [...shade(3, v[2], dir), ...fin(v[0], v[1], dir)];
    const f = v[0], u = f / AIR, air = f >= 0 && f <= AIR;
    const out: Dot[] = [];
    if (f < 0) out.push(...shade(3, 0, dir).map(([x, y, z, q]): Dot => [x - dir * 1.7, y, z, q]));
    out.push(...splash(-dir * 15, f - 1, false, dir), ...splash(dir * 17, f - AIR + 3, true, dir));
    if (air) out.push(...body(dir * (-17 + 34 * u), -5 + 76 * u * (1 - u), Math.atan(2.1 * (1 - 2 * u)), dir));
    return out;
  },
} satisfies Animal;
