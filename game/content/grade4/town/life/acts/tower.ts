/** A tower of bright blocks taller than its builder. One block at a time from the pile, step by careful step; the last one
 *  on tiptoe. Then it sways, very slowly: the builder holds out both hands and leans with it, not breathing, and the
 *  friend leans too. It holds! A little clap, and one block at a time they drift softly home to the pile.
 *  The bottom block stays where it is; four are carried up. */
import type { Dot, Solids, V3 } from "../../../../../src/life/draw";
import type { Act, Arm, Face, Hold, Pose, Thing } from "../../../../../src/life/figure";
import { smooth, span } from "../../../../../src/life/motion";
import { C45, px, round } from "../../../../../src/life/pixels";

const LOOP = 192;
const B = .8;                        // a block's edge
const TX = .8;                       // where the tower stands
const SEATS: { x: number; y: number; face: Face }[] = [{ x: -.8, y: 0, face: 3 }, { x: 2.45, y: -.1, face: 3 }];
const REACH = .6;                    // the builder's steps from the pile to the tower

type Block = { colour: string; mark: keyof typeof MARKS; turn: number; off: number };
const MARKS = {
  dot: [".a.", "aaa", ".a."],
  peak: ["...", ".a.", "aaa"],
  square: ["aaa", "a.a", "aaa"],
  cross: ["a.a", ".a.", "a.a"],
  bars: ["aaa", "...", "aaa"],
};
/** From the bottom of the tower up; `off` is how far askew it sits. */
const TOWER: Block[] = [
  { colour: "blueblock", mark: "square", turn: .06, off: 0 },
  { colour: "redblock", mark: "dot", turn: -.1, off: .1 },
  { colour: "yellowblock", mark: "peak", turn: .08, off: -.1 },
  { colour: "greenblock", mark: "cross", turn: -.07, off: .08 },
  { colour: "purple", mark: "bars", turn: .11, off: -.06 },
];
/** Where each of the four that are carried lies in the pile: x, y, z. The top one of the tower lies at the bottom. */
const PILE: V3[] = [[-2.15, .1, B], [-2.05, -1.22, 0], [-1.75, .14, 0], [-2.58, .12, 0]];

/** One block, its foot's middle at (x, y, z). The last of the tower is the upgrade's own thing when there is one. */
function block(s: Solids, n: number, x: number, y: number, z: number, k: number, thing?: Thing): Dot[] {
  if (thing && n === TOWER.length - 1) return [...(thing(s, x, y, z, k) ?? [])];
  const { colour, mark, turn } = TOWER[n];
  s.turned(colour, x, y, z, B, B, B, turn);
  // A cream shape on the front.
  const c = Math.floor(x * 10) - 1, r = Math.floor((y + z) * C45 * 10) + 1;
  return MARKS[mark].flatMap((row, j) => [...row].flatMap((q, i) => (q === "a" ? [px(c + i, r - j, "#faf3e0", y - B / 2)] : [])));
}

// ---- how a block goes from one place to another
/** Frames into a journey of so many, 0 to 1 of the way: a soft start and stop, and an even drift between. */
function drift(k: number, frames: number): number {
  const a = .22, u = Math.min(1, Math.max(0, k / frames)), v = 1 / (1 - a);
  return u < a ? v * u * u / (2 * a) : u > 1 - a ? 1 - v * (1 - u) * (1 - u) / (2 * a) : v * (u - a / 2);
}
/** The same path, walked by its length on screen, so that nothing hurries on the steep parts. */
function even(path: (e: number) => V3): (u: number) => V3 {
  const N = 60, length = [0];
  for (let i = 1; i <= N; i++) {
    const a = path((i - 1) / N), b = path(i / N);
    length.push(length[i - 1] + Math.hypot(b[0] - a[0], (b[1] + b[2] - a[1] - a[2]) * C45));
  }
  return (u) => {
    const want = u * length[N], i = Math.max(1, length.findIndex((l) => l >= want - 1e-9));
    return path((i - 1 + (want - length[i - 1]) / (length[i] - length[i - 1] || 1)) / N);
  };
}
const mix = (a: number, b: number, e: number) => a + (b - a) * e;
/** The place of level n in the tower, standing still. */
const home = (n: number): V3 => [TX + TOWER[n].off, 0, n * B];
/** Up from the pile: across in front of the builder, held low, and rising at the end. */
const UP = [1, 2, 3, 4].map((n) => {
  const a = PILE[n - 1], b = home(n);
  return even((e) => [mix(a[0], b[0], e), mix(a[1], b[1], e) - .8 * Math.sin(Math.PI * e), mix(a[2], b[2], e ** 1.7) + .25 * Math.sin(Math.PI * e)]);
});
/** And home again in a low soft arc, in front of everyone. */
const DOWN = [1, 2, 3, 4].map((n) => {
  const a = home(n), b = PILE[n - 1];
  return even((e) => [mix(a[0], b[0], e), mix(a[1], b[1], e) - .8 * Math.sin(Math.PI * e), mix(b[2], a[2], (1 - e) ** 1.5) + .25 * Math.sin(Math.PI * e)]);
});

// ---- the story: when each carried block is taken and in place, and when it floats home
type Trip = { take: number; set: number };
const TRIPS: Trip[] = [
  { take: 0, set: 17 },
  { take: 22, set: 41 },
  { take: 46, set: 64 },
  { take: 69, set: 93 },   // the last, stretched up on tiptoe, and ever so carefully
];
const LAST = TRIPS[3];
const SWAY = LAST.set + 1, HELD = SWAY + 22;
/** The blocks leave the tower from the top, one at a time: each lifts as the one before comes to rest. */
const FALL = HELD + 6;
const FALLS = [{ at: FALL + 54, frames: 16 }, { at: FALL + 36, frames: 19 }, { at: FALL + 20, frames: 17 }, { at: FALL, frames: 21 }];   // by level, from 1

/** How far the top of the tower is to the right of where it should be. */
const sway = (k: number) => (k < SWAY || k > HELD ? 0 : .56 * Math.sin(2 * Math.PI * (k - SWAY) / 18) * (1 - smooth(span(k, SWAY + 10, HELD))));
/** The place of level n in the standing tower. */
const place = (n: number, k: number): V3 => [home(n)[0] + sway(k) * (n / 4) ** 1.5, 0, n * B];

/** Level n (1 to 4) wherever it is. */
function where(n: number, k: number): V3 {
  const t = TRIPS[n - 1], fall = FALLS[n - 1];
  if (k >= fall.at) return DOWN[n - 1](drift(k - fall.at, fall.frames));
  if (k >= t.set) return place(n, k);
  if (k >= t.take) return UP[n - 1](drift(k - t.take, t.set - t.take));
  return PILE[n - 1];
}
const standing = (n: number, k: number) => k >= TRIPS[n - 1].set && k < FALLS[n - 1].at;

const across = (n: number) => (k: number) => round(where(n, k)[0] * 10) / 10;
/** A block on its way is sorted a little nearer than it is, so that it comes to the tower in front of it. */
const deep = (n: number) => (k: number) => where(n, k)[1] - (where(n, k)[0] > TX - 1 ? .05 : 0);
/** The carried blocks, each sorted on its own while it lies or moves; the standing ones go with the tower. */
const piece = (n: number) => ({
  x: across(n), y: deep(n), draw: (s: Solids, k: number, thing?: Thing) => {
    if (standing(n, k)) return [];
    const at = where(n, k);
    return block(s, n, at[0] - across(n)(k), at[1] - deep(n)(k), at[2], k, thing);
  },
});
function tower(s: Solids, k: number, thing?: Thing): Dot[] {
  const m = block(s, 0, place(0, k)[0] - TX, 0, 0, k);
  for (let n = 1; n < TOWER.length; n++) if (standing(n, k)) {
    const [x, , z] = place(n, k);
    m.push(...block(s, n, x - TX, 0, z, k, thing));
  }
  return m;
}

/** How far the builder is from its seat: to and fro with each block, and home again while the last ones float. */
function walked(k: number): number {
  for (const [i, t] of TRIPS.entries()) {
    const back = i < 3 ? TRIPS[i + 1].take : LOOP;
    if (k >= t.take && k < back) return REACH * (k < t.set || i === 3 ? smooth(span(k, t.take + 4, t.set - 5)) - (i === 3 ? smooth(span(k, FALL + 30, LOOP - 4)) : 0)
      : 1 - smooth(span(k, t.set, back)));
  }
  return 0;
}

const both = (out: number, forward: number, up: number): Arm[] => [[-1, out, forward, up], [1, out, forward, up]];
/** Both hands to something `x` to the right of its middle: face on, the near hand reaches and the far one crosses. */
const toward = (x: number, up: number): Arm[] => ([-1, 1] as const).map((q): Arm => [q, .05 + Math.max(-.3, Math.min(.3, q * x * .5)), .3, up]);
const REST: Arm[] = both(.05, .15, -.3);

function builder(k: number): Pose {
  const x = walked(k), dx = round(x * 10) / 10, q: Pose = { dx, blink: [9, 10, 34, 35, 58, 59, 80, 81, 119, 120, 150, 151, 176, 177].includes(k) };
  if (Math.abs(walked(k + 1) - x) > .012) q.step = Math.floor(k / 3) % 4;
  const n = TRIPS.findIndex((t) => k >= t.take && k < t.set) + 1;
  if (n) {
    const t = TRIPS[n - 1], at = where(n, k), from = at[0] - (SEATS[0].x + x);
    q.face = from < -.5 ? 3 : from > .5 ? 1 : 0;
    const lift = -.2 + .4 * smooth(span(at[2], .4, n * B));
    const reach = smooth(span(k, t.take - 1, t.take + 4));   // the arms go out to it
    const arms = q.face === 0 ? toward(from, lift) : both(0, .4, lift);
    q.arms = arms.map(([side, o, f, u]): Arm => [side, mix(.05, o, reach), mix(.15, f, reach), mix(-.3, u, reach)]);
    // Up on tiptoe for the high ones.
    const high = [0, 0, .08, .14, .3][n];
    if (high) q.hop = high * smooth(span(k, t.set - 10, t.set - 3)) * (n < 4 ? 1 - smooth(span(k, t.set - 3, t.set)) : 1);
    return q;
  }
  if (k >= LAST.set && k < SWAY) return { ...q, face: 1, hop: .3, arms: both(0, .3, .2) };
  if (k >= SWAY && k < HELD) {   // both hands out, leaning with it
    const w = sway(k), out = smooth(span(k, SWAY, SWAY + 4));
    return { dx: dx + round(w * 4) / 10, face: 0, lean: Math.max(-.15, Math.min(.15, w * .4)), hop: .3 * (1 - out), arms: both(.12 + .36 * out, .08, -.28 + .48 * out) };
  }
  if (k >= HELD && k < FALL) return { ...q, face: 0, arms: both(.15, 0, -.3) };   // phew
  // Between trips, and while they float home: facing the pile, watching them into it.
  return { ...q, face: 3, arms: REST };
}

const mitts: Hold = (s, _p, hands) => { for (const h of hands) s.ball("black", ...h, .11); };

/** The friend watches the top with all of itself: stretching up as each block goes on, leaning as it leans. */
function friend(k: number): Pose {
  const q: Pose = { blink: [16, 17, 60, 61, 104, 105, 146, 147, 178, 179].includes(k) };
  for (const [i, t] of TRIPS.entries()) {
    const up = smooth(span(k, t.set - 8, t.set - 1)) - smooth(span(k, t.set + 2, t.set + 7));
    if (up > 0) q.hop = (.06 + .07 * i) * up;
  }
  if (k >= SWAY - 1 && k < HELD) {
    const w = sway(k - 1);   // a beat behind
    return { face: 0, dx: round(w * 5) / 10, lean: Math.max(-.15, Math.min(.15, w * .45)), arms: both(.04, .2, .22), hold: mitts };   // hands up: oh, oh
  }
  if (k >= HELD && k < HELD + 14) {   // it holds: a small clap, and a little bounce
    const clapping = k >= HELD + 2 && k < HELD + 12;
    const gap = clapping ? .5 - .5 * Math.cos(2 * Math.PI * (k - HELD - 2) / 5) : .7;
    // Both on the far side, so that the hands show in the air before it, toward the tower.
    q.arms = [[-1, -.12, .34, -.1 - .15 * gap], [-1, -.12, .34, -.1 + .3 * gap]];
    q.hold = mitts;
    if (clapping) q.hop = .16 * Math.sin(Math.PI * span(k, HELD + 2, HELD + 12)) ** 2;
    q.blink = k >= HELD + 4 && k < HELD + 11;   // a happy squint
  }
  return q;
}

export default {
  loop: LOOP,
  when: ["recess", "clubs"],
  seats: SEATS,
  least: 1,
  pose: (seat, k) => (seat === 0 ? builder(k) : friend(k)),
  stand: [{ x: TX, y: -.02, draw: tower }, piece(1), piece(2), piece(3), piece(4)],
} satisfies Act;
