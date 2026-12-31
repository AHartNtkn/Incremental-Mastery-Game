/** Sweeping up after the great eraser of gone.1. Four brisk flicks of a straw broom build the pink crumbs into a heap, at
 *  whose other side a friend waits with the dustpan. Then one more crumb comes loose from the eraser, far overhead, and
 *  floats all the way down onto the sweeper's nose. They turn to us with it: ah... ah... AH... CHOO, and the whole heap
 *  bursts over the friend. A sigh, the friend shakes it all off again, and they start over. */
import type { Dot, V3 } from "../../../../../src/life/draw";
import type { Act, Face, Hold, Pose } from "../../../../../src/life/figure";
import { mod, span, swing } from "../../../../../src/life/motion";
import { line, px, round, spot, stamp, type Spot } from "../../../../../src/life/pixels";

const LOOP = 264;
const SEATS: { x: number; y: number; face: Face }[] = [{ x: -1.35, y: 0, face: 1 }, { x: 1.35, y: 0, face: 3 }];
const SWEEPER = -13.5, FRIEND = 13.5;           // their columns, in pixels from the middle
const STROKE = 22;                            // frames to a flick of the broom; four of them
const FALL = 76, NEAR = 120, LAND = 136;      // the crumb leaves the eraser, comes down to them, lands
const TURN = 146, CHOO = 194, HIT = 208;      // on the nose, the sneeze, the heap arrives
const DROP = 234;                             // the friend shakes it off
const ease = (k: number, a: number, b: number) => swing(span(k, a, b));
/** Up from a, held, and down again by d. */
const bump = (k: number, a: number, b: number, c: number, d: number) => ease(k, a, b) - ease(k, c, d);
const PINK = ["#eeada4", "#d89898", "#b47a8f"], RIM = "#83364f";   // lit, body, under
/** A crumb, two pixels square: soft and plain, or with a rim when it must be followed against the house. */
function crumb(c: number, r: number, rim = false, y = 0): Dot[] {
  const m = ([[0, 1, PINK[0]], [1, 1, PINK[1]], [0, 0, PINK[1]], [1, 0, PINK[2]]] as const).map(([a, b, colour]) => px(c + a, r + b, colour, y));
  if (!rim) return m;
  return [...([[0, -1], [1, -1], [0, 2], [1, 2], [-1, 0], [-1, 1], [2, 0], [2, 1]] as const).map(([a, b]) => px(c + a, r + b, PINK[2], y)), ...m];
}
/** The heap as one mound, for so many crumbs: the width of each of its rows, from the ground up. */
const MOUNDS = [[], [3], [5], [5, 3], [5, 3, 1], [7, 5], [7, 5, 3], [7, 5, 3, 1], [9, 7, 3], [9, 7, 5, 1], [9, 7, 5, 3], [11, 9, 5, 3], [11, 9, 7, 3, 1], [11, 9, 7, 5, 1], [11, 11, 9, 7, 3, 1]];
function mound(n: number): Dot[] {
  const rows = MOUNDS[n], m: Dot[] = [], has = (i: number, r: number) => r >= 0 && r < rows.length && Math.abs(i) <= (rows[r] - 1) / 2;
  for (let r = -1; r <= rows.length; r++) for (let i = -8; i <= 8; i++) {
    const c = i, speck = mod(i * 3 + r * 5, 7);
    if (has(i, r)) m.push(px(c, r, speck === 0 ? PINK[0] : speck === 3 ? PINK[2] : !has(i - 1, r) || !has(i, r + 1) ? PINK[0] : PINK[1]));
    else if (has(i - 1, r) || has(i + 1, r) || has(i, r - 1) || has(i, r + 1)) m.push(px(c, r, RIM));
  }
  return m;
}
/** Rows count up the screen; this is one for a height, at a depth toward us. */
const rowOf = (up: number) => round(up * 7.07);

// ---- the heap's crumbs: where each lies loose (column, row), its place in the heap, and where it sticks to the friend
type Crumb = { loose: Spot; heap: Spot; on: Spot };
const HEAP: Spot[] = [[-5, 0], [-3, 0], [-1, 0], [1, 0], [3, 0], [-4, 2], [-2, 2], [0, 2], [2, 2], [-3, 4], [-1, 4], [1, 4], [-2, 6], [0, 6]];
const LOOSE: Spot[] = [[-6, -3], [-3, 3], [-5, 0], [-2, -5], [0, 1], [-4, 5], [2, -3], [-7, 2], [1, 4], [5, -5], [-1, -2], [5, 2], [3, 5], [4, -1]];
// Seven stick to the friend; the rest sail past and land about its feet.
const ON: Spot[] = [[-6, -2], [7, -2], [-2, 3], [-9, -1], [-3, 8], [9, -1], [11, 1], [1, 11], [-11, 0], [-1, 12], [2, 2], [-7, 0], [2, 7], [5, -1]];
const CRUMBS: Crumb[] = HEAP.map((heap, i) => ({ heap, loose: LOOSE[i], on: [FRIEND + ON[i][0], ON[i][1]] }));
/** The flick that fetches crumb i, and the frames in which the broom drives it. */
const flick = (i: number) => (i < 5 ? 0 : i < 9 ? 1 : i < 12 ? 2 : 3);
const PUSH = [8, 17];

/** Where crumb i is at frame k, and whether it is in the air (then drawn in front of everyone). */
function place(i: number, k: number): { at: Spot; up: boolean } {
  const { loose, heap, on } = CRUMBS[i], from = flick(i) * STROKE + PUSH[0] + (i % 3);
  if (k < CHOO) {
    const t = ease(k, from, from + 8), hop = t * (1 - t) * 14;
    return { at: [round(loose[0] + (heap[0] - loose[0]) * t), round(loose[1] + (heap[1] - loose[1]) * t + hop)], up: false };
  }
  // The burst: each on its own arc, the top of the heap first.
  const go = CHOO + round((13 - i) * .4), there = HIT + (i % 5) * 2;
  if (k < DROP + (i % 7)) {
    const t = span(k, go, there), u = Math.max(0, Math.min(1, t)), s = 1 - (1 - u) * (1 - u);
    return { at: [round(heap[0] + (on[0] - heap[0]) * s), round(heap[1] + (on[1] - heap[1]) * u + Math.sin(Math.PI * u) * (9 + (i * 5) % 11))], up: k >= go };
  }
  // Shaken off: down to where it lay at the start.
  const t = Math.max(0, Math.min(1, span(k, DROP + (i % 7), DROP + 14 + (i % 7))));
  return { at: [round(on[0] + (loose[0] - on[0]) * swing(t)), round(on[1] + (loose[1] - on[1]) * t * t)], up: t < 1 };
}
/** Those lying loose or heaped (`up` false), or in the air and on the friend. */
function crumbs(k: number, up: boolean): Dot[] {
  const all = CRUMBS.map((_, i) => ({ ...place(i, k), heaped: k < CHOO && k >= flick(i) * STROKE + PUSH[0] + (i % 3) + 8 }));
  const loose = all.filter((c) => !c.heaped && c.up === up).flatMap((c) => crumb(...c.at));
  return up ? loose : [...mound(all.filter((c) => c.heaped).length), ...loose];
}

/** The soft pink cloud of the burst: little puffs that swell, drift and thin to single specks. */
function cloud(k: number): Dot[] {
  const t = span(k, CHOO, CHOO + 36);
  if (t < 0 || t >= 1) return [];
  const out = 1.25 * (1 - (1 - Math.min(1, t * 1.6)) ** 2);
  return ([[0, 0], [8, 3], [-4, 7], [5, 10], [11, -3], [1, 14], [12, 9], [-6, -1], [7, -6], [-2, 3]] as Spot[]).flatMap(([u, v], i) => {
    const c = round(1 + (u + FRIEND - 4) * out), r = round(3 + (v + 7) * out - 5 * t * t + (i % 3) * t * 3);
    const life = t + (i % 4) * .07;
    if (life > .95) return [];
    if (life > .66) return [px(c, r, PINK[0])];
    if (life > .4 || k < CHOO + 3) return [px(c, r, PINK[0]), px(c + 1, r, PINK[1]), px(c - 1, r, PINK[0]), px(c, r + 1, PINK[0]), px(c, r - 1, PINK[0])];
    return [[0, 2], [-1, 1], [0, 1], [1, 1], [-2, 0], [-1, 0], [0, 0], [1, 0], [2, 0], [-1, -1], [0, -1], [1, -1]]
      .map(([a, b]) => px(c + a, r + b, b > 0 ? "#f3bccb" : b < 0 ? PINK[1] : PINK[0]));
  });
}

// ---- the one more crumb: its way down the screen, column and row, rocking like a leaf
const START: Spot = [0, 74], OVER: Spot = [SWEEPER + 5, 27];
function falling(k: number): Spot {
  const t = span(k, FALL, NEAR), sway = Math.sin(t * Math.PI * 4) * 3;
  return [round(START[0] + (OVER[0] - START[0]) * swing(t) + sway), round(START[1] + (OVER[1] - START[1]) * t)];
}
/** Its stand's place up the screen, so that the small picture always reaches it. */
const lift = (k: number) => Math.max(-.1, (k >= FALL && k < NEAR ? falling(k)[1] : 0) / 7.07 - 4.5);
function fallingCrumb(k: number): Dot[] | void {
  if (k < FALL - 10 || k >= NEAR) return;
  if (k < FALL) return crumb(0, START[1] - rowOf(lift(k)) - (k % 6 < 3 ? 0 : 1), true);   // it works loose
  const [, r] = falling(k);
  const at = r - rowOf(lift(k));
  return [...crumb(0, at, true), px(1, at + 4, PINK[0]), ...(k % 8 < 4 ? [px(0, at + 7, PINK[1])] : [px(0, at + 6, PINK[1])])];   // and its trail
}
const fallingX = (k: number) => (k >= FALL && k < NEAR ? falling(k)[0] : START[0]) / 10;

// ---- the sweeper
/** The broom's head, its column from the sweeper, and how high it is off the ground. */
function sweep(k: number): [number, number] {
  if (k >= 4 * STROKE) return [4, 0];
  const t = k % STROKE;
  if (t < PUSH[0]) return [round(6 - 5 * ease(t, 0, PUSH[0])), round(3 * Math.sin(Math.PI * t / PUSH[0]))];
  if (t < PUSH[1]) return [round(1 + 5 * ease(t, PUSH[0], PUSH[1])), 0];
  return [6, round(3 * ease(t, PUSH[1], PUSH[1] + 3))];
}
const BESOM = ["..ss..", ".rrrr.", ".yyyd.", "yyyydd", "y.yd.d"];
const STRAW = { s: "#7c4d2e", r: "#c34a48", y: "#f9cc69", d: "#c39d63" };

/** The frames of "ah... ah... AH": how far up they have drawn themselves. */
const gasp = (k: number) => .09 * bump(k, 150, 156, 158, 162) + .17 * bump(k, 162, 170, 172, 176) + .3 * ease(k, 176, 190);

const broom = (k: number): Hold => (s, p, hands) => {
  const me = p.pose, m: Dot[] = [], eye = p.eyeline ?? 1.45;   // scissors draw their own eyes, about here
  // Head and handle; it stays on the ground while they rise on their toes.
  const [hx, hz] = k < 4 * STROKE ? sweep(k) : k >= 250 ? [round(4 + 2 * ease(k, 250, 262)), 0] : [me.face === 0 ? 6 : 4 - round((me.dx ?? 0) * 10), 0];
  const low = hz - rowOf(me.hop ?? 0), neck: Spot = [hx, low + 5];
  const grip = spot(hands[0]), top: Spot = [grip[0] + round((grip[0] - neck[0]) * .25), grip[1] + Math.max(2, round((grip[1] - neck[1]) * .3))];
  for (const [a, b] of [[neck, grip], [grip, top]] as [Spot, Spot][]) for (const [c, r] of line(a, b)) m.push(px(c, r, "#d8ab6e", -.5), px(c + 1, r, "#724f40", -.5));
  m.push(...stamp(BESOM, STRAW, hx - 2, low + 4, -.5));
  for (const h of hands) s.ball("black", h[0], h[1], h[2], .1);

  // The crumb, the last of its way, and on the nose.
  const front = me.face === 0, col = front ? -1 : 3, eyes = rowOf(eye - .38), row = eyes - 2;
  if (k >= NEAR && k < CHOO) {
    const t = span(k, NEAR, LAND), u = Math.min(1, t);
    const from: Spot = [OVER[0] - SWEEPER, OVER[1]];
    const c = u < 1 ? round(from[0] + (col - from[0]) * swing(u) + 2 * Math.sin(Math.PI * 2 * u)) : col;
    const r = u < 1 ? round(from[1] + (row - from[1]) * u) : row + (k >= LAND + 2 && k < LAND + 5 ? 1 : 0);
    m.push(...crumb(c, r, true, -.6));
  }
  // The mouth opens wider with every "ah".
  if (front && k >= 150 && k < CHOO) {
    const wide = k < 162 ? 1 : k < 176 ? 2 : 3;
    for (let i = 0; i < wide; i++) m.push(px(-1, row - 1 - i, "#4e0632", -.6), px(0, row - 1 - i, i === wide - 1 && wide > 1 ? "#c34a48" : "#4e0632", -.6));
  }
  return m;
};

function sweeper(k: number): Pose {
  const sweeping = k < 4 * STROKE, front = k >= TURN && k < CHOO, sorry = k >= 214 && k < 250;
  const t = k % STROKE, stroke = sweeping ? ease(t, PUSH[0], PUSH[1]) - ease(t, PUSH[1] + 1, STROKE) : 0;
  const achoo = bump(k, CHOO - 2, CHOO + 3, CHOO + 12, CHOO + 22);
  const fwd = .26 + .16 * stroke;
  return {
    face: front || sorry ? 0 : undefined,
    dx: round((1.5 * stroke + 3.5 * achoo)) / 10,
    hop: gasp(k) * (k < CHOO ? 1 : 0) + .05 * bump(k, 98, 102, 104, 108) + .05 * bump(k, 108, 112, 114, 118),
    sunk: .14 * achoo + .1 * bump(k, 222, 230, 238, 246),
    lean: front && k >= 180 ? (Math.floor(k / 3) % 2 ? .03 : -.03) : 0,
    arms: front ? [[1, .12, .18, -.18 + .25 * gasp(k)], [-1, .22 + .5 * gasp(k), .06, -.3 + 1.1 * gasp(k)]]
      : sorry ? [[1, .12, .18, -.24], [-1, .02, .12, -.34]]
      : [[1, 0, fwd + .06, -.2], [-1, -.06, fwd - .04, -.32 + .1 * achoo]],
    hold: broom(k),
    blink: (k >= 150 && k < CHOO + 14) || [30, 72, 100, 101, 113, 114, LAND + 4, LAND + 5].includes(k) || (k >= 224 && k < 238),
  };
}

// ---- the friend and the dustpan
const PAN = [".....oo", "..oooTo", "oowwwTo", "oiiiiTo", "llllllo", "ooooooo"];
const TIN = { o: "#233461", w: "#5b86c2", i: "#2f4f98", T: "#5596c4", l: "#b0d3db" };

const pan = (k: number): Hold => (s, p, hands) => {
  const me = p.pose, grip = spot(hands[0]), m: Dot[] = [];
  // Its lip at the heap, flat on the ground; it droops with them, and jumps when the heap hits.
  const base = -1 - rowOf(me.hop ?? 0), lip = 6.5 - FRIEND - round((me.dx ?? 0) * 10);
  m.push(...stamp(PAN, TIN, lip, base + PAN.length - 1, -.3));
  const from: Spot = [lip + PAN[0].length - 1, base + 4];
  for (const [c, r] of line(from, grip)) m.push(px(c, r, "#5596c4", -.3), px(c, r - 1, "#233461", -.3));
  for (const h of hands) s.ball("black", h[0], h[1], h[2], .1);
  // The sigh: a little cloud of breath that drifts off and fades.
  const t = span(k, 224, 240);
  if (t >= 0 && t < 1) {
    const c = 6 + round(4 * t), r = rowOf((p.eyeline ?? 1.2) - .38) - 3 + round(2 * t);
    const puff: Spot[] = t < .35 ? [[0, 0], [1, 0], [0, 1], [1, 1]] : t < .7 ? [[0, 0], [1, 0], [2, 0], [0, 1], [1, 1], [2, 1], [1, 2], [1, -1], [3, 0]] : [[0, 0], [3, 1], [1, 2]];
    m.push(...puff.map(([a, b]) => px(c + a, r + b, b > 0 ? "#faf3e0" : "#c8c1c8", -.6)));
  }
  return m;
};

function friend(k: number): Pose {
  const eager = [0, 1, 2, 3].reduce((n, i) => n + bump(k, i * STROKE + 14, i * STROKE + 17, i * STROKE + 18, i * STROKE + 22), 0);
  const cringe = bump(k, 168, 186, 212, 222), hit = bump(k, HIT - 4, HIT, HIT + 4, HIT + 12);
  const sigh = bump(k, 220, 228, 236, 244), shake = k >= DROP && k < DROP + 12 ? (Math.floor((k - DROP) / 3) % 2 ? -1 : 1) : 0;
  return {
    face: k >= 214 && k < DROP ? 0 : undefined,
    dx: round(1.5 * cringe + 1.5 * hit + .6 * shake) / 10,
    hop: .06 * eager + .08 * bump(k, 98, 104, 106, 112),
    sunk: .14 * sigh + .1 * hit,
    arms: [[k >= 214 && k < DROP ? -1 : 1, -.04, .34 - .08 * sigh, -.34 - .1 * sigh + .08 * cringe]],
    hold: pan(k),
    blink: (k >= 180 && k < HIT + 10) || [40, 41, 90, 131, 132].includes(k) || (k >= 224 && k < 238) || (k >= DROP && k < DROP + 12),
  };
}

export default {
  loop: LOOP,
  when: ["morning", "evening"],
  seats: SEATS,
  least: 2,
  pose: (i, k) => (i === 0 ? sweeper(mod(k, LOOP)) : friend(mod(k, LOOP))),
  flat: [(_s, k) => crumbs(k, false)],
  stand: [
    { x: 0, y: -.08, draw: (_s, k) => [...crumbs(k, true), ...cloud(k)] },
    { x: fallingX, y: lift, draw: (_s, k) => fallingCrumb(k) },
  ],
} satisfies Act;
