/** A small moment before the crocodile house's eyelashes (buildings/climb.2): someone turns round to us with long false
 *  lashes of their own and flutters them up over their shoulder at the crocodile. Then it is a staring match: feet planted,
 *  trembling more and more, eyes watering. The crocodile stares back, and slowly gives one enormous wink. They melt: a
 *  blush, a heart, hands to their cheeks, and off on tiptoe with one look back, before they stroll to where they were. */
import { MATERIALS, type Dot, type Solids } from "../../../../../src/life/draw";
import type { Act, Arm, Body, Hold, Pose } from "../../../../../src/life/figure";
import { span, swing } from "../../../../../src/life/motion";
import { C45, px, stamp } from "../../../../../src/life/pixels";

const LOOP = 288;
/** When things happen. */
const TURN = 12, STARE = 76, TREMBLE = 94, HARDER = 120, WINK = 148, OPEN = 172, MELT = 170, GO = 200, BACK = 228, HOME = 252;
const ease = (k: number, a: number, b: number) => swing(span(k, a, b));
const within = (k: number, a: number, b: number) => k >= a && k < b;
const mix = (a: number, b: number, t: number) => a + (b - a) * t;

/** When the lashes are down, in the flutter: three quick beats, a coy pause, two more. */
const BEATS = [30, 37, 44, 60, 67];
const down = (k: number) => BEATS.some((at) => within(k, at, at + 4));

const INK = "#0d021e", SHADOW = "#ee9aa6", ROSE = "#e16052", PINK = "#eeada4", CREAM = "#faf3e0", WET = "#7bb4e0", DEEP = "#3d6db5";

// ---- What is theirs: lashes, tears, blush and hands, fitted to each kind. ----

/** The row of their eyes' lower pixel and how far forward their face is. */
function eyesOf(s: Solids, p: Body) {
  // Two kinds draw their own eyes and give no eyeline: the scissors, all metal, and the hamster.
  const scissors = s.list.some((q) => q.colour === MATERIALS.metal) && s.list.some((q) => q.colour === MATERIALS.brass);
  const z = p.eyeline ?? (scissors ? 1.38 : 1.18);
  const level = s.list.filter((q) => q.colour !== MATERIALS.black && q.lo[2] <= z && q.hi[2] >= z && q.lo[0] <= .15 && q.hi[0] >= -.15);
  const front = p.eyeline === undefined ? (scissors ? .12 : .37) : Math.max(.1, ...level.map((q) => -q.lo[1]));
  return { z, front, row: Math.floor((z - front) * C45 * 10) };
}

/** A column and a row from the right eye's lashes; the left eye's are their mirror. */
type Mark = [number, number, string];
/** Lifted: eyeshadow, a dark lid and three long lashes apart from one another. */
const UP: Mark[] = [[2, 3, SHADOW], [1, 2, INK], [2, 2, INK], [3, 2, INK], [1, 3, INK], [1, 4, INK], [3, 3, INK], [4, 4, INK], [4, 2, INK], [5, 3, INK]];
/** Swept down over the shut eye. */
const DOWN: Mark[] = [[1, 2, SHADOW], [2, 2, SHADOW], [1, 1, INK], [2, 1, INK], [3, 1, INK], [1, 0, INK], [1, -1, INK], [3, 0, INK], [4, -1, INK], [4, 1, INK], [5, 0, INK]];

const theirs = (k: number, pose: Pose): Hold => (s, p, hands) => {
  const { z, front, row } = eyesOf(s, p), y = -front - .02, dots: Dot[] = [];
  const [lx, ly] = pose.look ?? [0, 0];
  const at = (c: number, r: number, colour: string) => dots.push(px(c, r, colour, y));
  const face = pose.face ?? 2;
  if (face === 0) {
    const shut = down(k) || within(k, MELT + 8, GO);
    for (const q of [1, -1]) for (const [c, r, colour] of shut ? DOWN : UP) at((q > 0 ? c : -1 - c) + lx, row + r + (shut ? 0 : ly), colour);
    // The eyes fill, brim and spill.
    if (within(k, TREMBLE + 4, WINK + 10)) {
      const full = k >= HARDER;
      for (const q of [1, -1]) {
        const c = (n: number) => (q > 0 ? n : -1 - n) + lx;
        at(c(1), row + ly - 1, WET); at(c(2), row + ly - 1, k >= TREMBLE + 14 ? WET : CREAM);
        if (full) { at(c(3), row + ly - 1, CREAM); at(c(3), row + ly, WET); }
        const t = span(k, HARDER + (q > 0 ? 4 : 14), HARDER + (q > 0 ? 24 : 34));
        if (t >= 0 && t < 1) { const r = row - 2 - Math.floor(t * 5); at(c(3), r + 1, CREAM); at(c(3), r, WET); at(c(3), r - 1, DEEP); }
      }
    }
    if (k >= MELT && k < HOME) for (const q of [1, -1]) {
      const c = (n: number) => (q > 0 ? n : -1 - n);
      for (const n of [2, 3, 4]) at(c(n), row - 1, ROSE);
      for (const n of [2, 3]) at(c(n), row - 2, PINK);
    }
  } else if (face === 3 || face === 1) {
    // From the side: the lashes stick out before the face, and a pink cheek.
    const q = face === 1 ? 1 : -1, c = (n: number) => (q > 0 ? n : -1 - n);
    for (const [n, r] of [[2, 2], [3, 3], [3, 2]]) at(c(n), row + r, INK);
    if (k >= MELT && k < HOME) for (const n of [1, 2]) at(c(n), row - 1, ROSE);
  }
  // Hands to their cheeks.
  if (k >= MELT + 2 && k < BACK && face === 0 && hands.length === 2) {
    const t = ease(k, MELT + 2, MELT + 12);
    hands.forEach(([x, hy, hz], i) => {
      const q = i ? 1 : -1, to = [q * .48, -front - .08, z - .36 + p.up];
      for (let n = 0; n <= 8; n++) s.ball("black", mix(x, mix(x, to[0], t), n / 8), mix(hy, mix(hy, to[1], t), n / 8), mix(hz, mix(hz, to[2], t), n / 8), .075);
      s.ball("black", mix(x, to[0], t), mix(hy, to[1], t), mix(hz, to[2], t), .11);
    });
  }
  // Shivers beside them, more of them as it gets harder.
  if (within(k, TREMBLE + 10, WINK) && Math.floor(k / 4) % 3 < 2) {
    const half = Math.max(.3, ...s.list.map((q) => q.hi[0])), c = Math.ceil(half * 10) + 2 + Math.floor(k / 4) % 2;
    for (const q of [1, -1]) for (const [n, r] of k >= HARDER ? [[0, 0], [2, -3]] : [[0, -1]]) {
      // A bracket, curved toward them.
      const bow = (dc: number, colour: string) => [[0, 1], [1, 0], [0, -1]].forEach(([i, j]) => at(q > 0 ? c + n + i + dc : -1 - c - n - i - dc, row - 3 + r + j, colour));
      bow(1, DEEP);
      bow(0, CREAM);
    }
  }
  // A heart floats up, and after the look back a little one.
  const top = Math.floor((Math.max(...s.list.map((q) => q.hi[2])) - front) * C45 * 10);
  for (const [from, to, small] of [[MELT + 6, GO + 6, false], [BACK + 6, HOME + 6, true]] as const) {
    if (!within(k, from, to)) continue;
    const t = span(k, from, to), c = (small ? 2 : -3) + Math.round(Math.sin(t * 6)), r = top + 3 + Math.round(t * 8);
    const shape = small ? [".a.a.", "aaaaa", ".aaa.", "..a.."] : [".aa.aa.", "aLaaaaa", "aaaaaaa", ".aaaaa.", "..aaa..", "...a..."];
    for (const [dc, dr] of [[-1, 0], [1, 0], [0, -1], [0, 1]]) dots.push(...stamp(shape, { a: INK, L: INK }, c + dc, r + dr, y));
    dots.push(...stamp(shape, { a: ROSE, L: CREAM }, c, r, y - .01));
  }
  return dots;
};

/** Frames at which they blink outside the flutter. Never while staring. */
const BLINKS = [5, 6, 184, 185, 278, 279];
const AWAY = -1.4;

function moves(k: number): Pose {
  const blink = BLINKS.includes(k);
  if (k < TURN) return { face: 2, blink };
  if (k < TURN + 4) return { face: 1 };
  const demure: Arm[] = [[-1, -.2, .24, -.14], [1, -.2, .24, -.14]];
  if (k < STARE) return { face: 0, arms: demure, look: [1, 1], blink: down(k), hop: down(k) ? .1 : 0 };
  // Feet planted. No blinking. Trembling, a pixel this way and that.
  const planted: Pose = { face: 0, legs: [[.18, 0, 0], [.18, 0, 0]], look: [1, 1], arms: [[-1, .2, .06, -.33], [1, .2, .06, -.33]] };
  if (k < MELT) {
    const every = k >= HARDER ? 2 : 4, shaking = within(k, TREMBLE, WINK + 4);
    return { ...planted, dx: shaking && Math.floor(k / every) % 2 ? .1 : 0, hop: within(k, HARDER + 10, WINK + 4) && Math.floor(k / 4) % 2 ? .08 : 0 };
  }
  // Melted: swaying, eyes shut.
  if (k < GO) return { face: 0, arms: [[-1, 0, 0, 0], [1, 0, 0, 0]], blink: k >= MELT + 8 || blink, lean: .07 * Math.sin(span(k, MELT + 8, GO) * 2 * Math.PI) };
  const tiptoe = (face: 1 | 3, dx: number): Pose => ({ face, dx, step: Math.floor(k / 4) % 4, hop: Math.floor(k / 4) % 2 ? .16 : .04, arms: [[-1, .14, .22, .06], [1, .14, .22, .06]] });
  if (k < BACK) return tiptoe(3, AWAY * ease(k, GO, BACK));
  // One look back.
  if (k < HOME) return { face: 0, dx: AWAY, look: k >= BACK + 5 ? [1, 1] : undefined, blink: within(k, BACK + 17, BACK + 20), arms: demure };
  if (k < LOOP - 14) return { face: 1, dx: AWAY * (1 - ease(k, HOME, LOOP - 14)), step: Math.floor(k / 4) % 4 };
  return { face: 2, blink };
}

function pose(_seat: number, k: number): Pose {
  const p = moves(k);
  return { ...p, hold: theirs(k, p) };
}

// ---- The crocodile's eyes, over its own picture (building.png and eyelids.png). ----

/** The stand is this far right of the seat and this far back: its (0, 0, 0) is then column 160, row 108 of the building's
 *  pictures, seat 0 being at (.4, -1.3). */
const RIGHT = 1.6, BEHIND = 1.3;
/** A pixel of the building's pictures. */
const on = (col: number, row: number, colour: string): Dot => px(col - 160, 107 - row, colour);

/** The right eye's lid coming down: for each column from 162, how far below its ends the lid's edge sags, closed: one
 *  long merry curve, wider than the eye, its lashes hanging from it. */
const SAG = [0, 1, 2, 3, 3, 4, 4, 4, 4, 3, 3, 2, 1, 0];
/** Each lash: its column from 162, and which way it leans. */
const LASHES: [number, number][] = [[0, -1], [3, -1], [6, 0], [10, 1], [13, 1]];

function eyes(_s: Solids, k: number): Dot[] {
  const dots: Dot[] = [];
  // Staring back: its pupils swell and catch the light.
  const shut = ease(k, WINK, WINK + 10) - ease(k, OPEN, OPEN + 10);
  if (within(k, STARE + 8, OPEN + 14)) for (const col of [150, 165]) {
    if (col === 165 && shut > 0) continue;
    for (let r = 63; r <= 67; r++) for (let c = col; c < col + 5; c++) if (!((r === 67 || r === 63) && (c === col || c === col + 4))) dots.push(on(c, r, "#10142b"));
    dots.push(on(col + 2, 64, CREAM), on(col + 3, 64, CREAM), on(col + 3, 65, CREAM));
  }
  if (shut > 0) {
    const line = SAG.map((sag) => Math.round(61 + shut * (2 + sag)));
    line.forEach((to, i) => {
      const col = 162 + i, white = col >= 163 && col <= 174;
      // All of the white is covered: by the lid above the edge, by cheek below it.
      if (white) for (let r = 61; r <= 67; r++) dots.push(on(col, r, r < to - 2 ? (r <= 62 ? "#a5da74" : "#98ca6c") : r < to ? "#72a759" : "#54924f"));
      dots.push(on(col, to, INK), on(col, to + 1, INK));
    });
    for (const [i, lean] of LASHES) for (let n = 1; n <= 3; n++) dots.push(on(162 + i + lean * (n - 1), line[i] + 1 + n, INK));
  }
  // Ting.
  if (within(k, WINK + 9, WINK + 23)) {
    const big = within(k, WINK + 12, WINK + 20), R = big ? 4 : 2, C = 180, Y = 58;
    for (let i = -R; i <= R; i++) dots.push(on(C + i, Y, i ? "#ffeea2" : "#ffffff"), on(C, Y + i, i ? "#ffeea2" : "#ffffff"));
    for (const [a, b] of [[1, 1], [-1, 1], [1, -1], [-1, -1]]) dots.push(on(C + a, Y + b, "#ffeea2"));
  }
  return dots;
}

export default {
  loop: LOOP,
  when: [],
  seats: [{ x: 0, y: 0, face: 2 }],
  least: 1,
  pose,
  stand: [{ x: RIGHT, y: BEHIND, draw: eyes }],
} satisfies Act;
