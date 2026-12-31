/** The three bumblebees of the flower shop along.1, which work their way up its flower wall (trellis.py). Two go neatly
 *  from bloom to bloom, settling three times on each, and the bloom nods as they land. The third is rounder and always
 *  one bloom behind: it looks at a white flower too long, hurries after with a wobbling line of dots, bumps softly into
 *  the second, and reaches the top last. There all three sit in a row, and it plumps down just as the others leave.
 *
 *  It is placed pixel by pixel, in pixels right (`c`) and up (`r`) of the stand, which is where building.json puts it:
 *  the building picture's column 181 and, counted down, row 90. `bee` draws one bee in any pose; `own(n, k)` is bee n of
 *  the three (0, 1 and the round one, 2) at frame k of the creature's own day. */
import type { Dot, Solids } from "../../../../../src/life/draw";
import type { Act } from "../../../../../src/life/figure";
import { mod, smooth, span } from "../../../../../src/life/motion";

export type BeePose = {
  /** The middle of its body and the row of the line under it. */ at: [number, number];
  /** -1 to our left, 1 to our right. */ face?: -1 | 1;
  /** Folded over its back, or beating: up and flat. */ wings?: "rest" | "up" | "flat";
  /** The rounder one. */ fat?: boolean;
  /** Plumped down: a pixel lower and wider. */ squash?: boolean;
  /** Eyes shut. */ shut?: boolean;
};

/** A dot `c` pixels right and `r` up of the stand. */
const dot = (c: number, r: number, colour: string): Dot => [(c + .5) / 10, 0, (r + .5) / (10 * Math.SQRT1_2), colour];

const COLOURS: Record<string, string> = { y: "#ffd93d", o: "#f29a16", k: "#2a1430", e: "#ffffff", w: "#f6fbff", b: "#b4d2fa" };
// Bodies facing right, top row first: mostly yellow, two dark stripes, a dark eye. A dark line is put all about them.
const THIN = ["ykyky", "ykyke", "okoko"];
const FAT = [".kyk.", "ykyky", "ykyke", "okoko"];
const FLAT = [".kyky.", "ykykyy", "ykykye", "okoko."];
/** Wings, as [right, up] of the middle of the body's top row. */
const WINGS: Record<NonNullable<BeePose["wings"]>, [number, number, string][]> = {
  rest: [[-3, 1, "b"], [-2, 1, "w"], [-1, 1, "w"], [0, 1, "b"], [-3, 2, "w"], [-2, 2, "w"], [-1, 2, "w"]],
  up: [[-1, 1, "b"], [-2, 2, "w"], [-1, 2, "w"], [-2, 3, "w"], [-1, 3, "w"], [1, 1, "b"], [1, 2, "w"], [2, 2, "w"], [2, 3, "w"]],
  flat: [[-1, 1, "w"], [-2, 1, "w"], [-3, 1, "w"], [-3, 2, "w"], [-4, 2, "b"], [1, 1, "w"], [2, 1, "w"], [2, 2, "w"], [3, 2, "b"]],
};

export function bee(_s: Solids, pose: BeePose): Dot[] {
  const { at, face = 1, wings = "rest", fat = false, squash = false, shut = false } = pose;
  const rows = squash ? FLAT : fat ? FAT : THIN, cells = new Map<string, [number, number, string]>(), top = rows.length;
  rows.forEach((row, j) => [...row].forEach((ch, i) => {
    if (ch !== ".") cells.set(`${i - 2},${top - j}`, [i - 2, top - j, ch === "e" && shut ? "k" : ch]);
  }));
  const rim: [number, number, string][] = [];
  for (const [u, h] of cells.values()) for (const [a, b] of [[u - 1, h], [u + 1, h], [u, h + 1], [u, h - 1]])
    if (!cells.has(`${a},${b}`)) rim.push([a, b, "k"]);
  // A sting at the back, and a feeler over its face.
  const extra: [number, number, string][] = [[-4, 2, "k"], [3, top + 1, "k"]];
  const wing = WINGS[wings].map(([u, h, c]): [number, number, string] => [u, top + h, c]);
  return [...rim, ...extra, ...cells.values(), ...wing].map(([u, h, c]) => dot(at[0] + face * u, at[1] + h, COLOURS[c]));
}

/** The wall's seven blooms as trellis.png has them, bottom to top, a column at a time: [column, its top row, the colour
 *  over the bloom and then the bloom's own, downward]. Stamped from the top row down, that is the bloom a pixel lower. */
const BLOOMS: [number, number, string][][] = [
  // A
  [[-7, -16, "98ca6c d89898 d89898"], [-6, -15, "88ba5d d89898 eeada4 eeada4 83364f"], [-5, -15, "88ba5d d89898 eeada4 eeada4 d89898 4d2b73"], [-4, -15, "72a759 d89898 d89898 d89898 d89898 4d2b73"], [-3, -16, "72a759 b47a8f b47a8f 4d2b73"]],
  // B
  [[2, -12, "72a759 e3b347 f9cc69 f9cc69 724f40"], [3, -11, "72a759 e3b347 f9cc69 f9cc69 f9cc69 724f40"], [4, -11, "72a759 e3b347 f9cc69 f9cc69 e3b347 724f40"], [5, -12, "568559 e3b347 e3b347 e3b347 4c3d48"], [6, -13, "437454 c39d63 4c3d48"]],
  // C
  [[-6, -7, "88ba5d e6e3e3 e6e3e3"], [-5, -6, "88ba5d e6e3e3 faf3e0 faf3e0 faf3e0 745f99"], [-4, -6, "88ba5d e6e3e3 faf3e0 faf3e0 e6e3e3 745f99"], [-3, -6, "72a759 c8c1c8 faf3e0 e6e3e3 e6e3e3 5e448b"], [-2, -7, "72a759 c8c1c8 c8c1c8"]],
  // D
  [[1, -3, "54924f d89898 83364f"], [2, -2, "72a759 eeada4 eeada4 eeada4 83364f"], [3, -2, "72a759 eeada4 eeada4 eeada4 83364f"], [4, -2, "54924f d89898 eeada4 d89898 4d2b73"], [5, -2, "54924f b47a8f b47a8f b47a8f 4d2b73"]],
  // E
  [[-6, 3, "98ca6c f9cc69 f9cc69 f9cc69 724f40"], [-5, 3, "88ba5d f9cc69 f9cc69 f9cc69 724f40"], [-4, 3, "88ba5d f9cc69 f9cc69 e3b347 724f40"], [-3, 3, "72a759 e3b347 e3b347 e3b347 4c3d48"], [-2, 0, "4c3d48 4c3d48"]],
  // F
  [[1, 6, "b4abc2 faf3e0"], [2, 7, "c8c1c8 faf3e0 faf3e0 e6e3e3"], [3, 8, "54924f faf3e0 faf3e0 faf3e0 e6e3e3"], [4, 8, "54924f e6e3e3 e6e3e3 e6e3e3"], [5, 7, "54924f c8c1c8"]],
  // G
  [[-4, 11, "88ba5d d89898 83364f 83364f"], [-3, 12, "88ba5d eeada4 eeada4 eeada4 d89898"], [-2, 12, "88ba5d eeada4 eeada4 eeada4 d89898"], [-1, 12, "88ba5d d89898 eeada4 d89898 d89898"], [0, 11, "72a759 b47a8f b47a8f"]],
];
const nod = (n: number): Dot[] => BLOOMS[n].flatMap(([c, top, colours]) => colours.split(" ").map((h, i) => dot(c, top - i, "#" + h)));

type P = [number, number];
const [A, B, C, D, E, F, G] = [0, 1, 2, 3, 4, 5, 6];
/** Where a bee's `at` is when it sits on each bloom: the bloom's top row. */
const ON: P[] = [[-5, -15], [5, -11], [-5, -6], [4, -2], [-5, 3], [5, 8], [-4, 12]];
/** And on the trellis's top, in a row: the round one on the left, the first in the middle, the second on the right. */
const TOP: P[] = [[0, 17], [9, 13], [-9, 13]];

const LOOP = 384;
/** A visit: it lands at `t` on a bloom and settles on it three times, `SETTLE` frames each. */
const SETTLE = 10;
type Visit = { bloom: number; t: number };
/** A flight from one place to another: from frame a to b, bowed `out` pixels to the right and `high` up. */
type Flight = { a: number; b: number; from: P; to: P; out?: number; high?: number; hurry?: boolean };

const visits: Visit[][] = [
  [C, D, E, F, G].map((bloom, s) => ({ bloom, t: 72 + 46 * s })),
  [B, C, D, E, F].map((bloom, s) => ({ bloom, t: 76 + 46 * s })),
  [{ bloom: A, t: 96 }, { bloom: B, t: 142 }, { bloom: C, t: 188 }, { bloom: E, t: 298 }],
];

/** Where the round one hangs, peering into the white flower, and where it meets the second. */
const PEER: P = [3, -8], BUMP: P = [12, 6];

function flights(n: number): Flight[] {
  const v = visits[n], hop = (i: number, a: number, b: number): Flight => ({ a, b, from: ON[v[i - 1].bloom], to: ON[v[i].bloom], high: 4 });
  if (n < 2) return [
    { a: 28 - 6 * n, b: v[0].t, from: TOP[n], to: ON[v[0].bloom], out: n ? 14 : 18, high: 3 },
    ...v.slice(1).map((_, i) => hop(i + 1, v[i + 1].t - 18, v[i + 1].t)),
    { a: 296 + 4 * n, b: 324 + 4 * n, from: ON[v[4].bloom], to: TOP[n], high: 5, out: n ? 2 : -2 },
  ];
  return [
    { a: 58, b: 96, from: TOP[2], to: ON[A], out: -5, high: 6 },
    hop(1, 122, 142), hop(2, 168, 188),
    // Off its flower for a better look, then away after the others, into the second, and back a bloom.
    { a: 216, b: 230, from: ON[C], to: PEER, high: 3 },
    { a: 262, b: 286, from: PEER, to: BUMP, out: 9, high: -2, hurry: true },
    { a: 286, b: 298, from: BUMP, to: ON[E], high: -1 },
    { a: 322, b: 356, from: ON[E], to: TOP[2], out: -4, high: 5 },
  ];
}
const FLIGHTS = [0, 1, 2].map(flights);

/** A point of a flight, and which way it heads. */
function along({ a, b, from, to, out = 0, high = 0, hurry }: Flight, k: number): P {
  const t = span(k, a, b), e = hurry ? t : smooth(t), arc = Math.sin(Math.PI * e);
  const wobble = hurry ? 3.5 * Math.sin(3 * Math.PI * t) : 0;
  return [from[0] + (to[0] - from[0]) * e + out * arc - .6 * wobble, from[1] + (to[1] - from[1]) * e + high * arc + wobble];
}
const round = ([c, r]: P): P => [Math.round(c), Math.round(r)];

/** How far into its settling on a bloom a bee is: down (the bloom nods) or up again; -1 when it isn't. */
function settling(n: number, k: number): { bloom: number; down: boolean } | undefined {
  for (const { bloom, t } of visits[n]) {
    const age = k - t;
    if (age >= 0 && age < 3 * SETTLE) return { bloom, down: age % SETTLE < 5 };
  }
}

export function own(n: number, k: number): BeePose {
  const fat = n === 2, flying = FLIGHTS[n].find((f) => k > f.a && k < f.b);
  const beat = Math.floor((k + 2 * n) / 3) % 2 ? "up" as const : "flat" as const;
  const blink = [[8, 120, 236], [14, 180, 372], [44, 136, 250]][n].some((a) => k >= a && k < a + 4);
  if (flying) {
    const at = round(along(flying, k)), dc = flying.to[0] - flying.from[0];
    // Down the outside of the wall it heads out and then back; elsewhere it faces where it is going.
    const face = flying.a < 40 && n < 2 ? (span(k, flying.a, flying.b) < .5 ? 1 : -1) : dc < 0 ? -1 : 1;
    return { at, face, wings: beat, fat };
  }
  let done: Flight | undefined;
  for (const f of FLIGHTS[n]) if (k >= f.b) done = f;
  // Before its first flight of the loop it sits on the top, where its last one left it.
  let [c, r] = done ? done.to : TOP[n];
  // On the top, all turn inward as the late one comes.
  const face: -1 | 1 = !done || (done.to === TOP[n] && k >= 344) ? (n === 2 ? 1 : -1) : done.to === PEER ? -1 : done.to[0] < done.from[0] ? -1 : 1;
  const settle = settling(n, k);
  if (settle) r += settle.down ? -1 : 2;
  if (done?.to === PEER) {
    // Hovering before the flower, bobbing, and leaning in closer and closer.
    r += Math.round(Math.sin((k - 230) / 5));
    c -= k >= 240 && k < 260 ? 1 : 0;
    return { at: [c, r], face, wings: beat, fat, shut: blink };
  }
  // The second is knocked aside for a moment.
  if (n === 1 && k >= 286 && k < 298) { c -= k < 294 ? 2 : 1; r += k < 291 ? 1 : 0; }
  // The round one plumps down as it settles on top, and again as the others get up to go.
  const squash = fat && ((k >= 356 && k < 362) || (k >= 26 && k < 40));
  const flutter = settle && !settle.down ? "up" as const : "rest" as const;
  return { at: [c, r], face, wings: flutter, fat, squash, shut: blink || (fat && k >= 30 && k < 50) };
}

/** What belongs to the round one's day besides itself: its "!", the line of dots behind it, the soft bump. */
function about(k: number): Dot[] {
  const dots: Dot[] = [];
  // It looks up and finds itself alone.
  if (k >= 250 && k < 262) for (const h of [0, 2, 3, 4]) for (const u of [0, 1]) dots.push(dot(10 + u, -7 + h, "#ffffff"));
  if (k >= 250 && k < 262) for (const [u, h] of [[-1, 0], [2, 0], [-1, 2], [2, 2], [-1, 3], [2, 3], [-1, 4], [2, 4], [0, 5], [1, 5], [0, -1], [1, -1], [0, 1], [1, 1]]) dots.push(dot(10 + u, -7 + h, "#2a1430"));
  const hurry = FLIGHTS[2].find((f) => f.hurry)!;
  for (let at = hurry.a + 1; at <= Math.min(k - 4, hurry.b - 3); at += 2) {
    if (k - at > 22) continue;
    const [c, r] = round(along(hurry, at));
    dots.push(dot(c, r + 2, "#ffffff"));
  }
  if (k >= 286 && k < 292) for (const [u, h] of [[0, 8], [0, 9], [-3, 7], [-4, 8], [3, 8], [4, 9]]) dots.push(dot(BUMP[0] - 4 + u, BUMP[1] + h, "#fff2a8"));
  return dots;
}

export default {
  loop: LOOP, when: [], seats: [], least: 0, pose: () => ({}),
  stand: [{
    x: 0, y: 0, draw: (s, frame) => {
      const k = mod(frame, LOOP), nods = [0, 1, 2].flatMap((n) => { const q = settling(n, k); return q?.down ? [q.bloom] : []; });
      return [...nods.flatMap(nod), ...about(k), ...[0, 1, 2].flatMap((n) => bee(s, own(n, k)))];
    },
  }],
} satisfies Act;
