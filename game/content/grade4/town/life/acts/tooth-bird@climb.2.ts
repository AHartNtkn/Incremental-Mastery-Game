/** The tooth bird of the crocodile house climb.2: a tiny round blue bird with a white belly that lives on the bottom
 *  teeth and keeps them clean. It pecks a crumb off a tooth, cocks its head at the shine, hops to the next one, looks up
 *  at the crocodile's eye and then round at us, flutters over the tongue, is startled up once and puffs up for a nap.
 *
 *  It is placed pixel by pixel. An activity that meets it (`instead: "tooth-bird@climb.2"`) draws it with `bird` from a
 *  `stand` at x = `MIDDLE` from the place its building.json gives it (the middle of the mouth, so that every tooth is
 *  within the picture's reach), and begins and ends with `own(0)`. */
import type { Dot, Solids } from "../../../../../src/life/draw";
import type { Act } from "../../../../../src/life/figure";

export const MIDDLE = -2.9;
/** Where its feet are on each of the five teeth, left to right (bottom-teeth.py), in pixels right and up of the stand. */
export const TEETH: [number, number][] = [[-29, -2], [-20, -1], [-10, -2], [21, -1], [29, -1]];

export type BirdPose = {
  /** Its feet, in pixels right and up of the stand; on the right tooth when not given. */ at?: [number, number];
  /** -1 to our left, 1 to our right. */ face?: -1 | 1;
  /** What it is doing: standing, head up, head cocked, looking at us, head down pecking, asleep and puffed, or flying. */
  as?: "stand" | "up" | "cock" | "front" | "peck" | "nap" | "fly";
  /** The tail cocked high. */ tail?: boolean;
  /** Eyes shut. */ shut?: boolean;
  /** Flying, the wings up; asleep, a breath in. */ flap?: boolean;
};

const COLOURS: Record<string, string> = {
  b: "#2f86e8", l: "#72c4ff", d: "#1f56b4", w: "#ffffff", g: "#c9d8f4", e: "#140a1e", y: "#ffa51f", o: "#d9741c", k: "#18204a",
};

// Each sprite faces right, rows from the top; `x` is the column of the middle between its feet, `low` the lowest row's height.
type Sprite = { rows: string[]; x: number; low: number; feet?: boolean };
const STAND: Sprite = { x: 3, low: 1, feet: true, rows: [
  "..llll.",
  ".llwel.",
  ".bbbwwyy",
  ".dddww.",
  "..wwwg.",
] };
const UP: Sprite = { x: 3, low: 1, feet: true, rows: [
  ".....y.",
  "..llly.",
  ".llbew.",
  ".bbwww.",
  ".dddww.",
  "..wwwg.",
] };
const COCK: Sprite = { x: 3, low: 1, feet: true, rows: [
  ".lll...",
  "llwel..",
  "lbwwwb.",
  ".bbwwwy",
  ".dddww.y",
  "..wwg..",
] };
const FRONT: Sprite = { x: 3, low: 1, feet: true, rows: [
  "..lll..",
  ".lllll.",
  ".wewew.",
  ".wwyww.",
  ".dwwwd.",
  "..wwg..",
] };
const PECK: Sprite = { x: 3, low: -2, feet: true, rows: [
  ".bbb....",
  "..ddbll.",
  "..wwbwel",
  "...wwwwy",
  "......yy",
  "......y.",
] };
const NAP: Sprite = { x: 4, low: 0, rows: [
  "...lll...",
  ".lllllll.",
  "llbbbwwww",
  "bbbbbkkwy",
  "bddddwwww",
  ".ddwwwwg.",
] };
const NAP_IN: Sprite = { x: 4, low: 0, rows: ["...lll...", ...NAP.rows] };
const FLY_UP: Sprite = { x: 3, low: 1, rows: [
  ".dd.....",
  ".ddd....",
  "..dddll.",
  "bbbbbwey",
  ".bbbwww.",
  "...www..",
] };
const FLY_DOWN: Sprite = { x: 3, low: -1, rows: [
  "...lll..",
  "bbbbbwe.",
  ".bbbwwwy",
  "..ddww..",
  ".ddd....",
  ".dd.....",
] };

/** A dot `c` pixels right and `r` up of the stand. */
const dot = (c: number, r: number, colour: string): Dot => [(c + .5) / 10, 0, (r + .5) / (10 * Math.SQRT1_2), colour];

export function bird(_s: Solids, pose: BirdPose = {}): Dot[] {
  const { at = TEETH[4], face = -1, as = "stand", tail = false, shut = false, flap = false } = pose;
  const sprite = as === "up" ? UP : as === "cock" ? COCK : as === "front" ? FRONT : as === "peck" ? PECK
    : as === "nap" ? (flap ? NAP_IN : NAP) : as === "fly" ? (flap ? FLY_UP : FLY_DOWN) : STAND;
  const cells = new Map<string, [number, number, string]>();
  const put = (u: number, h: number, c: string) => cells.set(`${u},${h}`, [u, h, c]);
  sprite.rows.forEach((row, j) => [...row].forEach((ch, i) => {
    if (ch !== ".") put(i - sprite.x, sprite.low + sprite.rows.length - 1 - j, ch === "e" && shut ? "k" : ch);
  }));
  // The tail, at its back.
  if (as === "stand" || as === "up" || as === "cock") for (const [u, h] of tail ? [[-3, 3], [-3, 4], [-4, 4], [-4, 5]] : [[-3, 3], [-3, 2], [-4, 3], [-5, 3]]) put(u, h, "b");
  if (as === "peck") for (const [u, h] of [[-3, 3], [-3, 4], [-4, 4]]) put(u, h, "b");
  if (as === "nap") for (const [u, h] of [[-5, 2], [-5, 3]]) put(u, h, "b");
  // A dark line all about it, so that it reads against teeth, mouth and hide alike.
  const rim: [number, number, string][] = [];
  for (const [u, h] of cells.values()) for (const [a, b] of [[u - 1, h], [u + 1, h], [u, h + 1], [u, h - 1]])
    if (!cells.has(`${a},${b}`)) rim.push([a, b, "k"]);
  // Its two thin legs, over the line under its belly.
  const legs: [number, number, string][] = sprite.feet ? [[-1, 0, "o"], [1, 0, "o"]] : [];
  // Under the belly only the legs, so that the tooth it stands on keeps its tip.
  return [...rim.filter(([, h]) => !sprite.feet || h > 0), ...cells.values(), ...legs].map(([u, h, c]) => dot(at[0] + face * u, at[1] + h, COLOURS[c]));
}

const clamp = (v: number) => Math.max(0, Math.min(1, v));
const ease = (v: number) => { const x = clamp(v); return x * x * (3 - 2 * x); };
const within = (k: number, a: number, b: number) => k >= a && k < b;

/** A hop or a flight from one tooth to another, or up and down on the same one: [from, to, which, which, how high]. */
const MOVES: [number, number, number, number, number][] = [
  [100, 111, 4, 3, 5], [194, 216, 3, 2, 10], [226, 237, 2, 1, 5], [290, 312, 1, 1, 12], [350, 372, 1, 3, 11], [374, 383, 3, 4, 5],
];
/** When each crumb is pecked away and when the next one has landed: on the right tooth and on the second. */
const CRUMBS = [{ tooth: 4, side: -1, gone: 68, back: 322 }, { tooth: 1, side: -1, gone: 268, back: 366 }];
const PECKS = [38, 50, 62, 240, 251, 262];

/** Its own day, as `bird` draws it. */
export function own(k: number): BirdPose {
  let at = TEETH[4];
  for (const [a, b, from, to, high] of MOVES) {
    if (k < a) break;
    const t = clamp((k - a) / (b - a)), e = ease(t), p = TEETH[from], q = TEETH[to];
    at = [Math.round(p[0] + (q[0] - p[0]) * e), Math.round(p[1] + (q[1] - p[1]) * e + high * Math.sin(Math.PI * t))];
  }
  const flying = MOVES.some(([a, b]) => k > a && k < b);
  // Turned to the left but for its nap and the flight back to the right.
  const face: -1 | 1 = within(k, 302, 383) ? 1 : -1;
  const tail = [8, 16, 112, 120, 218, 312 - 4].some((a) => within(k, a, a + 4));
  const shut = [22, 92, 145, 180, 222, 346].some((a) => within(k, a, a + 3));
  if (flying) return { at, face, as: "fly", flap: Math.floor(k / 3) % 2 === 0 };
  if (PECKS.some((a) => within(k, a, a + 6))) return { at, face, as: "peck" };
  if (within(k, 72, 96) || within(k, 272, 288)) return { at, face, as: "cock", shut, tail: within(k, 86, 90) };
  if (within(k, 130, 168)) return { at, face, as: "up", shut, tail: within(k, 158, 162) };
  if (within(k, 170, 188) || within(k, 342, 350)) return { at, face, as: "front", shut };
  if (within(k, 314, 342)) return { at, face, as: "nap", flap: Math.floor((k - 314) / 8) % 2 === 1 };
  return { at, face, as: "stand", tail, shut };
}

/** What belongs to its day besides itself: the crumbs on the teeth, the shine of a clean one and the z of its nap. */
function about(k: number): Dot[] {
  const dots: Dot[] = [];
  for (const { tooth, side, gone, back } of CRUMBS) {
    if (k >= gone && k < back) continue;
    const [c, r] = TEETH[tooth];
    // A bit of biscuit on the tooth's side, smaller after each peck.
    const bits: [number, number, string][] = [[2, -3, "#c9822e"], [1, -4, "#8a4b1c"], [2, -4, "#a8641f"], [1, -3, "#c9822e"]];
    const eaten = PECKS.filter((a) => a + 3 <= k && (tooth === 4 ? a < 100 : a > 200) && k < back).length;
    for (const [u, h, colour] of bits.slice(0, 4 - eaten)) dots.push(dot(c + side * u, r + h, colour));
  }
  for (const { tooth, side, gone } of CRUMBS) {
    const age = k - gone - 6;
    if (age < 0 || age >= 20) continue;
    const c = TEETH[tooth][0] + side * 7, r = TEETH[tooth][1] - 2, big = age >= 4 && age < 14;
    dots.push(dot(c, r, "#ffffff"));
    for (const [u, h] of [[1, 0], [-1, 0], [0, 1], [0, -1], ...(big ? [[2, 0], [-2, 0], [0, 2], [0, -2]] : [])]) dots.push(dot(c + u, r + h, "#ffd93d"));
  }
  // One z at a time drifts up from the sleeper, over the red of the mouth.
  if (within(k, 316, 342)) {
    const age = (k - 316) % 13, [c, r] = TEETH[1], x = c + 7 + Math.floor(age / 4), y = r + 3 + Math.floor(age / 3);
    for (const [u, h] of [[0, 3], [1, 3], [2, 3], [3, 3], [2, 2], [1, 1], [0, 0], [1, 0], [2, 0], [3, 0]]) dots.push(dot(x + u, y + h, "#ffffff"));
  }
  return dots;
}

export default {
  loop: 384, when: [], seats: [], least: 0, pose: () => ({}),
  stand: [{ x: MIDDLE, y: 0, draw: (s, k) => [...about(k), ...bird(s, own(k))] }],
} satisfies Act;
