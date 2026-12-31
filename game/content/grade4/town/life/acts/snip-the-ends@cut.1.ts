/** Snip the ends, outside the ribbon shop (cut.1). One unrolls a ribbon numbered 4725 and calls "by a hundred!": the
 *  friend counts two figures in from the right end, each lighting up, snips, the caller holds 47 high and the friend
 *  rolls up 25, what is left over. A new ribbon, "by a thousand!": the friend snips two figures in, looks at the two
 *  bits, shakes their head, ties them back with a little bow and counts again, three from the end: 4 goes up high and
 *  725 is kept.
 *
 *  The ribbon and everything that touches it are placed pixel by pixel: (column, row) from seat 0's feet, a column
 *  right and a row up. */
import type { Dot, Solids, V3 } from "../../../../../src/life/draw";
import type { Act, Arm, Body, Pose } from "../../../../../src/life/figure";
import { smooth, span } from "../../../../../src/life/motion";
import { C45, px, stamp } from "../../../../../src/life/pixels";

const LOOP = 504;
const mix = (a: number, b: number, t: number) => a + (b - a) * t;
const ease = (k: number, a: number, b: number) => smooth(span(k, a, b));
const within = (k: number, a: number, b: number) => k >= a && k < b;

// --- when ---

/** One ribbon: unrolled, called, counted, snipped, shown and put away. */
const FIRST = { unroll: 8, call: 28, count: [56, 76], snip: 108, lift: 122, away: 182, gone: 198 };
/** The second: the wrong snip, the look, the shake, the knot, and counting again. */
const SECOND = { unroll: 206, call: 222, count: [248, 264], snip: 288, shake: 320, join: 346, knot: 360, again: [374, 388, 402], cut: 426, lift: 438, away: 488, gone: 502 };

// --- the ribbon ---

/** The ribbon's left column, its bottom row, and how long it is. Its four figures are 3 by 5, five columns apart. */
const R = 7, B = -7, LONG = 22, FIGURES = "4725";
/** How far what is right of the knot stands off, to make room for it. */
const TIE = 3;
const INK = "#2b2140", CREAM = "#faf3e0", RED = "#c34a48", DEEP = "#7c2938", YELLOW = "#f9cc69", PINK = "#eeada4", HOT = "#e16052";
const GLYPHS: Record<string, string[]> = {
  "0": ["xxx", "x.x", "x.x", "x.x", "xxx"], "1": [".x.", "xx.", ".x.", ".x.", "xxx"], "2": ["xxx", "..x", "xxx", "x..", "xxx"],
  "4": ["x.x", "x.x", "xxx", "..x", "..x"], "5": ["xxx", "x..", "xxx", "..x", "xxx"], "7": ["xxx", "..x", "..x", ".x.", ".x."],
  "÷": [".x.", "...", "xxx", "...", ".x."],
};
const glyph = (c: string, col: number, row: number, colour = INK) => stamp(GLYPHS[c], { x: colour }, col, row + 4);

/** A length of the ribbon, from its column `from` to `to`, its left end at column c and its foot on row r. `lit` are
 *  the figures (0 to 3) that have been counted. `apart` shifts what is past column 10 (the knot). */
function length(from: number, to: number, c: number, r: number, lit: number[] = [], apart = 0): Dot[] {
  const dots: Dot[] = [], at = (i: number) => c + i - from + (i > 10 ? apart : 0);
  for (let i = from; i <= to; i++) {
    for (let j = -1; j <= 9; j++) {
      const end = i === from || i === to;
      dots.push(px(at(i), r + j, j === -1 || j === 9 ? DEEP : j === 0 || j === 8 ? RED : end ? "#d7ae76" : CREAM));
    }
  }
  [...FIGURES].forEach((f, n) => {
    const i = 2 + 5 * n;
    if (i < from || i > to) return;
    if (lit.includes(n)) for (let x = -1; x <= 3; x++) for (let j = 1; j <= 7; j++) dots.push(px(at(i) + x, r + j, YELLOW));
    dots.push(...glyph(f, at(i), r + 2));
  });
  return dots;
}

/** The little bow tied round the ribbon whose foot is on row r, its knot on column c: two loops on top, a band round
 *  the middle and two tails under. */
const BOW = [
  ".kk...kk.",
  "khhk.khhk",
  "khkhkhkhk",
  ".khhkhhk.",
  "..kkhkk..",
  ...Array<string>(8).fill("...khk..."),
  "..khkhk..",
  ".khk.khk.",
  ".kk...kk.",
];
const bow = (c: number, r: number) => stamp(BOW, { k: DEEP, h: PINK }, c - 4, r + 11);

/** The end of a kept length, rolled up: its foot on row r, its left column c. */
const COIL = [".kkk.", "khhhk", "khkkk", "khkhk", "khkhk", "khkhk", "khkhk", "khhhk", "khhhk", "khhhk", ".kkk."];
const coil = (c: number, r: number, flip: boolean) => stamp(flip ? COIL.map((row) => [...row].reverse().join("")) : COIL, { k: DEEP, h: PINK }, c, r + 9);

/** A length rolled right up, no figure showing, on its way behind a friend: from one place to another. */
const ROLL = ["..kkkkk..", ".khhhhhk.", "khhkkkhhk", "khkhhhkhk", "khkhkhkhk", "khkhkkhhk", "khhkhhhhk", ".khhkkkk.", "..kkkkk.."];
function rolled(c0: number, r0: number, c1: number, r1: number, t: number): Dot[] {
  const c = Math.round(mix(c0, c1, t)), r = Math.round(mix(r0, r1, t) + 4 * Math.sin(Math.PI * t));
  return [...stamp(ROLL, { k: DEEP, h: PINK }, c - 4, r + 8), ...(t > .8 ? spark(c, r) : [])];
}

// --- the hands' things, over the ribbon ---

/** A fist with one finger down, its tip on (c, r), as dark as the arms. */
const HAND = ["..kkk.", "kkkkkk", "kkkkkk", ".kk...", ".kk...", ".kk..."];
const finger = (c: number, r: number) => stamp(HAND, { k: "#38343f" }, c - 2, r + 5);
/** The hand scissors, points down, the lower tip on (c, r). */
const OPEN = [".oo...oo.", "o..o.o..o", "o..o.o..o", ".oo...oo.", "..o...o..", "...s.s...", "....b....", "...s.s...", "..ss.ss..", "..s...s..", ".s.....s."];
const SHUT = ["..oo.oo..", ".o..o..o.", ".o..o..o.", "..oo.oo..", "...o.o...", "...s.s...", "....b....", "....s....", "....s....", "....s....", "....s...."];
const scissors = (c: number, r: number, open: boolean) => stamp(open ? OPEN : SHUT, { o: "#d9483f", s: "#3e609d", b: "#e3b347" }, c - 4, r + 10);
/** Four strokes of light where the snip is. */
const spark = (c: number, r: number): Dot[] => [[-2, 6], [-3, 7], [2, 6], [3, 7], [-2, -6], [-3, -7], [2, -6], [3, -7]].map(([x, y]) => px(c + x, r + 4 + y, "#ffeea2"));

/** Where the scissors are over a cut between columns, coming down and biting from frame `at - 16` to `at + 6`. */
function snip(c: number, k: number, at: number): Dot[] {
  if (!within(k, at - 18, at + 8)) return [];
  const down = ease(k, at - 18, at - 8), up = ease(k, at + 3, at + 8);
  const row = Math.round(mix(B + 14, B + 6, down) + 8 * up), open = k < at - 1 && !within(k, at - 7, at - 4);
  return [...scissors(c, open ? row : row - 2, open), ...(within(k, at, at + 4) ? spark(c, B) : [])];
}

/** The finger on figure after figure, at the frames of `count`, until `end`. */
function tally(k: number, count: number[], end: number, apart: number): Dot[] {
  if (!within(k, count[0] - 10, end)) return [];
  const col = (n: number) => R + 2 + 5 * (3 - n) + 1 + (3 - n > 1 ? apart : 0);
  let n = 0;
  while (n + 1 < count.length && k >= count[n + 1] - 8) n++;
  const x = Math.round(mix(n ? col(n - 1) : col(0) + 3, col(n), ease(k, count[n] - 8, count[n])));
  // A tap on each, lifting between.
  const up = within(k, count[n], count[n] + 6) ? 0 : 2;
  return finger(x, B + 9 + up);
}
const counted = (k: number, count: number[]) => count.flatMap((at, n) => (k >= at ? [3 - n] : []));

/** How many columns of a new ribbon are out. */
const out = (k: number, at: number) => Math.round(LONG * ease(k, at, at + 11));
/** A kept length, its `from` column on, rolling up where it is after `at`, and tucked away behind the friend at the end. */
function kept(k: number, from: number, c: number, lit: number[], apart: number, at: number, away: number, gone: number): Dot[] {
  if (k >= gone) return [];
  const long = LONG - from, row = B, left = Math.round(mix(c, 24 - (long >> 1), ease(k, at, at + 14)));
  if (k >= away) return rolled(left + ((long + apart) >> 1), row, 25, B + 4, ease(k, away, gone));
  const dots = length(from, LONG - 1, left, row, lit, apart);
  if (k >= at + 6) dots.push(...coil(left - 4, row, false), ...coil(left + long + apart - 1, row, true));
  return dots;
}

function ribbon(_s: Solids, k: number): Dot[] {
  const dots: Dot[] = [];
  const a = FIRST, b = SECOND;
  if (within(k, a.unroll, a.snip)) {
    const n = out(k, a.unroll);
    if (n) dots.push(...length(0, n - 1, R, B, counted(k, a.count)));
    if (n && n < LONG) dots.push(...coil(R + n - 2, B, true));
  } else if (within(k, a.snip, a.gone)) {
    // Apart they come: the front piece waits for the caller's hand.
    const gap = Math.round(3 * ease(k, a.snip, a.snip + 5));
    if (k < a.lift) dots.push(...length(0, 10, R, B));
    dots.push(...kept(k, 11, R + 11 + gap, [2, 3], 0, a.lift, a.away, a.gone));
  }
  if (within(k, b.unroll, b.snip)) {
    const n = out(k, b.unroll);
    if (n) dots.push(...length(0, n - 1, R, B, counted(k, b.count)));
    if (n && n < LONG) dots.push(...coil(R + n - 2, B, true));
  } else if (within(k, b.snip, b.knot)) {
    // Two bits, held apart to be looked at, and brought back together.
    const gap = Math.round(mix(0, 5, ease(k, b.snip, b.snip + 6)) - (5 - TIE) * ease(k, b.join, b.knot));
    const dip = k < b.join ? Math.round(2 * ease(k, b.snip + 4, b.snip + 10)) : Math.round(2 * (1 - ease(k, b.join, b.knot)));
    dots.push(...length(0, 10, R - (k < b.join ? Math.round(ease(k, b.snip, b.snip + 6)) : 0), B + dip, []));
    dots.push(...length(11, LONG - 1, R + 11 + gap, B - dip, [2, 3]));
  } else if (within(k, b.knot, b.cut)) {
    dots.push(...length(0, LONG - 1, R, B, counted(k, b.again), TIE));
    dots.push(...bow(R + 12, B + (within(k, b.knot + 2, b.knot + 6) ? 1 : 0)));
    if (within(k, b.knot, b.knot + 6)) dots.push(...spark(R + 12, B + 4));
  } else if (within(k, b.cut, b.gone)) {
    const gap = Math.round(3 * ease(k, b.cut, b.cut + 5));
    if (k < b.lift) dots.push(...length(0, 5, R, B));
    // What is kept: 7, the bow, 25.
    const rest = kept(k, 6, R + 6 + gap, [1, 2, 3], TIE, b.lift, b.away, b.gone);
    dots.push(...rest);
    if (k < b.away) {
      const left = Math.round(mix(R + 6 + gap, 24 - ((LONG - 6) >> 1), ease(k, b.lift, b.lift + 14)));
      dots.push(...bow(left + 6, B));
    }
  }
  dots.push(...tally(k, a.count, a.snip - 18, 0), ...snip(R + 10, k, a.snip));
  dots.push(...tally(k, b.count, b.snip - 18, 0), ...snip(R + 10, k, b.snip));
  dots.push(...tally(k, b.again, b.cut - 16, TIE), ...snip(R + 5, k, b.cut));
  return dots;
}

// --- the people ---

/** The top of the head, from the solids that aren't limbs, as a row. */
const head = (s: Solids) => Math.round(Math.max(...s.list.filter((p) => p.colour !== "#38343f").map((p) => p.hi[2])) * 10 * C45);

/** A bubble about column c, its foot on row r, the call in it. Its tail is toward the caller. */
function bubble(call: string, c: number, r: number, grown: number): Dot[] {
  const full = call.length * 4 + 3, w = Math.max(5, Math.round(full * grown)), h = 11, x = c - (w >> 1), dots: Dot[] = [];
  for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) {
    const ci = Math.min(i, w - 1 - i), cj = Math.min(j, h - 1 - j);
    if (ci + cj < 2) continue;
    dots.push(px(x + i, r + j, ci === 0 || cj === 0 || ci + cj === 2 ? "#745f99" : "#ffffff"));
  }
  dots.push(px(c, r, "#ffffff"), px(c + 1, r, "#ffffff"), px(c - 1, r - 1, "#745f99"), px(c, r - 1, "#ffffff"), px(c + 1, r - 1, "#745f99"), px(c, r - 2, "#745f99"));
  if (grown >= 1) [...call].forEach((q, n) => dots.push(...glyph(q, x + 2 + 4 * n, r + 3)));
  return dots;
}

/** The front piece held high: from where it was cut (its left column R) up to the caller's left hand, and away. */
function trophy(to: number, hand: V3, k: number, lift: number, away: number, gone: number): Dot[] {
  if (!within(k, lift, gone)) return [];
  const t = ease(k, lift, lift + 16), long = to + 1;
  const hx = Math.round(hand[0] * 10), hz = Math.round((hand[1] + hand[2]) * 10 * C45);
  if (k >= away) return rolled(hx - (long >> 1), Math.max(B, hz - 4), 0, -2, ease(k, away, gone));
  const c = Math.round(mix(R, hx - long + 2, t)), r = Math.round(mix(B, hz + 1, t) + 5 * Math.sin(Math.PI * t));
  return length(0, to, c, r);
}

const HANG: Arm[] = [[-1, .08, 0, -.32], [1, .08, 0, -.32]];
/** The caller's right hand on the ribbon's left end. */
const HOLD: Arm = [1, .4, .15, -.3];

function caller(k: number): Pose {
  const a = FIRST, b = SECOND, r = k < b.unroll ? 0 : 1;
  const t = r ? { ...b, snip: b.cut } : a;
  const has = within(k, t.unroll, t.lift), showing = within(k, t.lift, t.gone);
  const p: Pose = { face: 0, arms: has ? [HANG[0], HOLD] : HANG, blink: k % 83 < 3 };
  const calling = within(k, t.call, t.call + 12);
  if (calling) { p.arms = [[-1, .34, .05, .3], HOLD]; p.hop = .1 * Math.sin(Math.PI * span(k, t.call, t.call + 12)); }
  // Watching the finger.
  if (within(k, t.call + 16, t.snip)) p.look = [1, 0];
  if (r && within(k, b.snip + 6, b.join)) { p.look = k < b.shake ? [1, 0] : undefined; p.lean = k < b.shake ? .08 * ease(k, b.snip + 8, b.snip + 18) : 0; }
  if (showing) {
    const up = ease(k, t.lift, t.lift + 16) * (1 - ease(k, t.away, t.away + 8));
    p.arms = [[-1, mix(.1, .34, up), 0, mix(-.3, .42, up)], [1, .1, 0, -.3]];
    p.hop = within(k, t.lift + 20, t.lift + 30) ? .18 * Math.sin(Math.PI * span(k, t.lift + 20, t.lift + 30)) : 0;
    p.lean = -.05 * up;
    p.blink = within(k, t.lift + 20, t.lift + 34);
  }
  const call = r ? "÷1000" : "÷100", until = r ? b.cut + 4 : a.snip + 4;
  p.hold = (s: Solids, _p: Body, hands: V3[]) => {
    const dots: Dot[] = [];
    if (within(k, t.call, until)) dots.push(...bubble(call, 0, head(s) + 6, .3 + .7 * ease(k, t.call, t.call + 6)));
    if (hands.length) dots.push(...trophy(r ? 5 : 10, hands[0], k, t.lift, t.away, t.gone));
    return dots;
  };
  return p;
}

const CROSS = ["r...r", ".r.r.", "..r..", ".r.r.", "r...r"];

function friend(k: number): Pose {
  const a = FIRST, b = SECOND, p: Pose = { face: 0, arms: HANG, blink: (k + 37) % 71 < 3 };
  const on: Arm = [1, .25, .15, -.36];
  /** The other hand, reaching over the ribbon to the finger or the scissors. */
  const reach = (out: number, up = -.05): Arm => [-1, out, .25, up];
  const has = within(k, a.unroll + 10, a.away + 8) || within(k, b.unroll + 10, b.away + 8);
  if (has) p.arms = [HANG[0], on];
  const counting = (count: number[], end: number, from: number) => {
    if (!within(k, count[0] - 10, end)) return false;
    const n = count.filter((at) => k >= at - 4).length;
    p.arms = [reach(from + .13 * Math.max(0, n - 1)), on];
    p.lean = -.03 * n;
    p.look = [-1, 0];
    // A nod with each number said.
    p.hop = count.some((at) => within(k, at, at + 4)) ? .08 : 0;
    return true;
  };
  const snipping = (at: number, far: number) => {
    if (!within(k, at - 18, at + 8)) return false;
    p.arms = [reach(far, .05), on];
    p.lean = -.07;
    p.look = [-1, 0];
    p.blink = within(k, at - 1, at + 3);
    return true;
  };
  counting(a.count, a.snip - 18, .15);
  snipping(a.snip, .45);
  counting(b.count, b.snip - 18, .15);
  snipping(b.snip, .45);
  if (within(k, b.again[0] - 10, b.cut - 16)) counting(b.again, b.cut - 16, .1);
  snipping(b.cut, .55);
  // Rolling it up, both hands going round.
  for (const t of [a, b]) if (within(k, t.lift, t.lift + 16)) {
    const w = .08 * Math.sin((k - t.lift) * Math.PI / 4);
    p.arms = [[-1, .1 + w, .3, -.12 - w], [1, .1 - w, .3, -.12 + w]];
  } else if (within(k, t.lift + 16, t.away + 8)) {
    p.arms = [[-1, .22, .25, -.12], [1, .22, .25, -.12]];
    p.blink = within(k, t.lift + 26, t.lift + 40);
  }
  // Hm? One bit, then the other.
  if (within(k, b.snip + 8, b.shake)) {
    const left = k < b.snip + 20;
    p.arms = [reach(.3, -.15), on];
    p.look = [left ? -1 : 1, -1];
    p.lean = (left ? -.1 : .07);
    p.blink = false;
  }
  // No, no, no.
  const shaking = within(k, b.shake, b.join);
  if (shaking) {
    const s = Math.sin((k - b.shake) * Math.PI / 6);
    p.arms = [[-1, .42, .05, .02], [1, .42, .05, .02]];
    p.lean = .1 * s;
    p.look = [s > .3 ? 1 : s < -.3 ? -1 : 0, 0];
    p.blink = true;
  }
  // Tying: little hands round and round the join.
  if (within(k, b.join, b.knot + 4)) {
    const w = .1 * Math.sin((k - b.join) * Math.PI / 4);
    p.arms = [[-1, .45 + w, .25, -.1 + w], on];
    p.lean = -.06;
    p.look = [-1, -1];
  }
  if (shaking) p.hold = (s: Solids) => stamp(CROSS, { r: "#d9483f" }, -2, head(s) + 6);
  return p;
}

export default {
  loop: LOOP,
  when: ["morning", "clubs"],
  seats: [{ x: 0, y: -.5, face: 0 }, { x: 2.5, y: .2, face: 0 }],
  least: 2,
  pose: (seat: number, k: number) => (seat === 0 ? caller(k) : friend(k)),
  stand: [{ x: 0, y: -.52, draw: ribbon }],
} satisfies Act;
