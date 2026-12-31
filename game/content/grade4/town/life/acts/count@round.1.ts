/** A small moment at the fairground coaster: someone counts the bulbs. From beside station 40, where no neighbor hides them, they point at them one by
 *  one, and each glows as it is counted: four here, then across to station 30, five, six, seven... and the glows go out
 *  higgledy-piggledy. They turn to us and scratch their head. Again, a bit faster, and lost even sooner. A shrug, and a
 *  grand wave of "that'll do", at which every bulb glows at once. */
import type { Dot } from "../../../../../src/life/draw";
import type { Act, Arm, Body, Pose } from "../../../../../src/life/figure";
import { mod, smooth, span, swing } from "../../../../../src/life/motion";

const LOOP = 288;
const mix = (a: number, b: number, t: number) => a + (b - a) * t;
const ease = (k: number, a: number, b: number) => smooth(span(k, a, b));

/** The building's picture (lights.png): the column of each bulb's middle, the row of its top, and the building's middle
 *  and ground there. The seat is building.json's `at`, [4.6, -1.1, 0]. */
const BULBS = [195, 189, 182, 176, 103, 97, 90, 84], TOP = 95, MID = 140, GROUND = 108, SEAT = { x: 4.6, y: -1.1 };
/** How far right of the seat they count from, so that the 40 stays in sight. */
const ASIDE = 2.1;

/** Each count: the frame, and the bulb. */
const FIRST = [34, 47, 60, 73, 88, 101, 114], AGAIN = [180, 187, 194, 201, 209];
/** When each bulb's glow goes out in the muddle, after the first try and the second. */
const OUT = [[137, 132, 140, 130, 134, 142, 128], [224, 220, 226, 218, 222]];
/** The grand wave lights them all, and later they go out from right to left. */
const ALL = 259, OFF = 280;

/** 0 dark, 1 lit, 2 just counted. */
function lit(i: number, k: number): number {
  for (const [n, at] of [FIRST, AGAIN].entries()) if (i < at.length && k >= at[i] && k < OUT[n][i]) return k < (at[i + 1] ?? at[i] + 14) ? 2 : 1;
  return k >= ALL && k < OFF + (i >> 1) ? (k < ALL + 10 ? 2 : 1) : 0;
}

const WHITE = "#faf3e0", PALE = "#ffeea2", WARM = "#f9cc69";
/** A lit bulb, a letter a pixel, its middle column the bulb's, its first row the bulb's top: no wider than the bulb, so
 *  that each counted one stays one, and a little light spilt on the wall under it. */
const GLOW = [
  ".bbb.",
  "bwwbb",
  "bwbbb",
  ".bbb.",
  ".....",
  "..a..",
];
/** The one just counted swells, with rays above and below, from its bulb's middle column and top row. */
const BIG = [
  ".bbb.",
  "bwwwb",
  "bwwbb",
  "bbbbb",
  ".bbb.",
];
const RAYS = [[0, -3], [0, -4], [-2, -2], [-3, -3], [2, -2], [3, -3], [0, 6], [0, 7], [-2, 5], [-3, 6], [2, 5], [3, 6]];

/** The glows of one station's four bulbs, drawn about its middle on the building's front (x, 0, 0). */
function glows(first: number, k: number): Dot[] {
  const middle = MID + (first ? -46 : 46), dots: Dot[] = [];
  const put = (px: number, py: number, c: string) => void dots.push([(px + .5 - middle) / 10, 0, (GROUND - py - .5) / (10 * Math.SQRT1_2), c]);
  for (let i = first; i < first + 4; i++) {
    const how = lit(i, k), x = BULBS[i];
    if (!how) continue;
    (how === 2 ? BIG : GLOW).forEach((row, j) => [...row].forEach((c, n) => { if (c !== ".") put(x - 2 + n, TOP + j, c === "w" ? WHITE : c === "b" ? PALE : WARM); }));
    if (how === 2) for (const [dx, dy] of RAYS) put(x + dx, TOP + 1 + dy, PALE);
  }
  return dots;
}

const DOWN: Arm[] = [[-1, .12, 0, -.32], [1, .12, 0, -.32]];
/** Seen from behind, the arm on the figure's own side 1 is the one toward screen left. It points high at
 *  the first bulb and lower at each one further off: not quite true, but every count is a move that can be seen. */
function toward(i: number, long: number): Arm {
  const a = mix(1.35, .25, i / 6);
  return [1, long * Math.cos(a), 0, long * Math.sin(a)];
}

/** The pointing arm through one try: it swings from bulb to bulb, and jabs at each. */
function point(k: number, at: number[], quick: number): Arm {
  let n = 0;
  while (n + 1 < at.length && k >= at[n + 1] - quick) n++;
  const here = toward(n, .53), from = n ? toward(n - 1, .53) : DOWN[0], t = ease(k, at[n] - quick, at[n]);
  const jab = k >= at[n] && k < at[n] + 4 ? .02 : 0;
  return [1, mix(from[1], here[1], t) * (1 + jab), 0, mix(from[3], here[3], t) * (1 + jab)];
}

/** A little tangle over their head: they've lost it. */
const TANGLE = ["..xxx..", ".x...x.", "x..xx.x", "x.x.x.x", "x.x...x", ".x.xxx.", "......x", ".....x."];
const tangle = (k: number) => (s: Parameters<NonNullable<Pose["hold"]>>[0]): Dot[] => {
  const top = Math.max(...s.list.filter((q) => q.hi[0] - q.lo[0] > .155).map((q) => q.hi[2])), y = -.6;
  const bob = mod(Math.floor(k / 8), 2), grown = Math.min(TANGLE.length, k - 141);
  return TANGLE.flatMap((row, j) => [...row].flatMap((c, i): Dot[] => (c === "x" && j >= TANGLE.length - grown
    ? [[(i - 3) / 10, y, top - y + (10 - j + bob) / 7.07, "#2b2140"]] : [])));
};

function pose(_seat: number, k: number): Pose {
  const x = ASIDE * (ease(k, 6, 24) - ease(k, 272, 287));
  const p: Pose = { dx: x, face: 2, arms: DOWN, blink: [2, 3, 158, 159, 246, 247].includes(k) };
  const walk = (face: 1 | 3) => { p.face = face; p.step = Math.floor(k / 3) % 4; };
  /** A bounce with each number said. */
  const said = (at: number[]) => { if (at.some((f) => k >= f && k < f + 4)) p.hop = .08; };
  if (k < 6 || k >= 286) p.face = 2;
  else if (k < 24) walk(1);
  else if (k < 136) {
    // One, two, three...
    p.arms = [point(k, FIRST, 7), DOWN[0]];
    p.lean = -.05 * (ease(k, 76, 90) - ease(k, 128, 136));
    said(FIRST);
    // ...seven? The finger wanders.
    if (k >= 124) { const w = .09 * Math.sin((k - 124) / 12 * 2 * Math.PI), a = toward(6, .5); p.arms = [[1, a[1] + w / 2, 0, a[3] + Math.abs(w)], DOWN[0]]; }
  } else if (k < 172) {
    // Scratch, scratch.
    const up = ease(k, 138, 145) - ease(k, 165, 172), rub = k >= 145 && k < 165 ? .05 * Math.sin((k - 145) / 6 * 2 * Math.PI) : 0;
    p.face = 0;
    p.arms = [DOWN[0], [1, mix(.12, .24, up) + rub, 0, mix(-.32, .47, up) + rub / 2]];
    p.lean = -.07 * up;
    p.hold = tangle(k);
  } else if (k < 224) {
    // Again, quicker.
    p.arms = [point(k, AGAIN, 4), DOWN[0]];
    said(AGAIN);
    if (k >= 214) { const a = toward(4, .5); p.arms = [[1, a[1] + .07 * Math.sin((k - 214) * .8), 0, a[3] + .08], DOWN[0]]; }
  } else if (k < 252) {
    // Oh, who knows: a big shrug.
    const t = swing(span(k, 228, 236)) - swing(span(k, 244, 251));
    p.face = 0;
    p.arms = [-1, 1].map((q) => [q as -1 | 1, mix(.12, .46, t), 0, mix(-.32, .18, t)]);
    p.hop = .1 * t;
    p.lean = .08 * t;
  } else if (k < 272) {
    // That'll do! One arm sweeps grandly up and over to the whole string.
    const a = mix(-.9, 1.05, ease(k, 253, 262));
    p.face = 0;
    p.blink = k >= 258 && k < 270;
    p.arms = [[-1, .08, .15, -.28], [1, .55 * Math.cos(a), 0, .55 * Math.sin(a)]];
    p.lean = mix(-.05, .06, ease(k, 253, 262));
    p.hop = k < 264 ? .18 * Math.sin(Math.PI * span(k, 256, 264)) : 0;
  } else walk(3);
  return p;
}

export default {
  loop: LOOP, when: [],
  seats: [{ x: 0, y: 0, face: 2 }], least: 1,
  pose,
  stand: [0, 4].map((first) => ({ x: first ? -2 * SEAT.x : 0, y: -SEAT.y, draw: (_s: unknown, k: number) => glows(first, k) })),
} satisfies Act;
