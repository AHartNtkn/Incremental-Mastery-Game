/** The chalk cat of gone.1: a drawing of a cat, white lines and nothing filled, on the bare slate upstairs. It sleeps
 *  curled, wakes, stretches, pads over to the Wish-Back Window, hops in behind it, looks out of a pane, and comes out
 *  through the closed window, sits there, hops down, pads home and curls up again.
 *  `chalkCat` draws it in any pose, for the activities that meet it, from a `stand` piece at the place building.json
 *  gives it (at [2.6, .6, 3.18]); chalkCat(s, {}) is it asleep, as at frame 0. */
import type { Dot, Solids } from "../../../../../src/life/draw";
import type { Act } from "../../../../../src/life/figure";
import { mod, span, swing } from "../../../../../src/life/motion";
import { line, px, type Spot } from "../../../../../src/life/pixels";

export type CatPose = {
  /** curl: asleep. stretch: a long bow. walk: on its four legs (standing still without a `step`). sit: facing us.
   *  head: only its face and whiskers, looking out. */
  shape?: "curl" | "stretch" | "walk" | "sit" | "head";
  /** Pixels from its bed: right, and up. Its bed is 0, 0; the floor's front edge is just below it. */ x?: number; y?: number;
  /** Faces right, not left (curl, stretch and walk). */ right?: boolean;
  /** The walking step, 0 to 3. */ step?: number;
  /** A breath in, asleep. */ breath?: boolean;
  /** Eyes open; asleep or blinking without. */ open?: boolean;
  /** How long its tail is, its own being 1: 0 to 1 as it is rubbed away, up to 2 when it has drawn itself a longer one. */ tail?: number;
  /** Behind the window's lines, not in front of them. */ behind?: boolean;
  /** A little z going up from it: 0 none, then 0 to 1 on its way. */ snore?: number;
};

const CHALK = "#faf3e0", SOFT = "#c8c1c8", DARK = "#132635";

/** The Wish-Back Window as chalk-window.png has it, from the cat's bed: its left column, its bottom row, and its rows from
 *  the top. */
const PANE = "##    ##    ##", BAR = "#".repeat(14);
const WINDOW = { left: -17, bottom: 1, rows: [BAR, BAR, BAR, PANE, PANE, BAR, BAR, PANE, PANE, BAR, BAR, BAR] };
const onWindow = (c: number, r: number) => WINDOW.rows[WINDOW.bottom + WINDOW.rows.length - 1 - r]?.[c - WINDOW.left] === "#";

/** Each shape: its lines, top row first; where its lower left pixel is from the bed; its eyes, from that pixel; and the
 *  way of its tail, long enough for the longest, with how many pixels of it are its own. */
type Shape = { rows: string[]; at: Spot; eyes: Spot[]; tail: Spot[]; own: number };
const path = (...p: Spot[]) => p.slice(1).flatMap((q, i) => line(p[i], q).slice(i ? 1 : 0));

const CURL: Shape = {
  rows: [
    "........####...",
    "......##....##.",
    "#.....#.......#",
    "#.....#.......#",
    "##...##.......#",
    "#.###.#.......#",
    "#.....#.......#",
    "#.....#......#.",
    ".#...#..####.#.",
    "..###.......#..",
  ],
  at: [-11, -3], eyes: [[2, 2], [4, 2]],
  // From its rump, along the floor under its chin, the tip turned up.
  tail: path([12, 0], [11, -1], [3, -1], [2, 0], [0, 0], [-1, 1], [-1, 4], [0, 5], [-2, 7], [-2, 9], [-1, 10], [0, 9], [0, 8]), own: 13,
};
const STRETCH: Shape = {
  rows: [
    "..........###..",
    "........##...#.",
    "#.....##......#",
    "##...##.......#",
    "#.###.#...##..#",
    "#.....#..#..#.#",
    "#.....#..#..#.#",
    "#.....###...#.#",
    ".#...#......#.#",
    "#.#.#.......#.#",
    "#####......##.#",
  ],
  at: [-12, -4], eyes: [[2, 3], [4, 3]],
  tail: path([13, 9], [15, 11], [15, 14], [14, 16], [12, 16], [11, 15], [11, 13], [12, 12], [13, 12], [13, 14]), own: 9,
};
/** Head and body; the legs come with the step. */
const WALK: Shape = {
  rows: [
    "#.....#......",
    "##...##......",
    "#.###.#......",
    "#.....#######",
    "#.....#.....#",
    "#.....#.....#",
    ".#...#......#",
    "..###.......#",
    "...#.#####.#.",
  ],
  at: [-10, -2], eyes: [[2, 3], [4, 3]],
  tail: path([12, 5], [13, 6], [14, 8], [14, 10], [13, 11], [12, 11], [11, 10], [11, 9], [12, 8], [13, 9], [12, 9], [12, 10], [16, 11], [16, 13]), own: 9,
};
const SIT: Shape = {
  rows: [
    ".#.....#.",
    ".##...##.",
    ".#.###.#.",
    "#.......#",
    "#.......#",
    "#...#...#",
    ".#.....#.",
    "..#####..",
    "..#...#..",
    ".#.....#.",
    ".#.#.#.#.",
    ".#######.",
  ],
  at: [-4, -5], eyes: [[2, 7], [6, 7]],
  tail: path([7, 0], [9, 0], [10, 1], [10, 3], [9, 4], [8, 3], [8, 2], [11, 4], [11, 7], [10, 8]), own: 6,
};
const HEAD: Shape = { rows: [...SIT.rows.slice(0, 8)], at: [-4, -1], eyes: [[2, 3], [6, 3]], tail: [], own: 0 };
const SHAPES = { curl: CURL, stretch: STRETCH, walk: WALK, sit: SIT, head: HEAD };

/** Its four legs, at each step: the columns of their tops, and how each foot is from under it. */
const HIPS = [3, 5, 9, 11], STEPS = [[-1, 1, 1, -1], [0, 0, 0, 0], [1, -1, -1, 1], [0, 0, 0, 0]];

export function chalkCat(_s: Solids, pose: CatPose = {}): Dot[] {
  const { shape = "curl", x = 0, y = 0, right = false, step, breath = false, open = false, tail = 1, behind = false, snore = 0 } = pose;
  const q = SHAPES[shape], w = q.rows[0].length, h = q.rows.length, cells = new Map<string, [number, number, string]>();
  const flip = right && shape !== "sit" && shape !== "head";
  // Its own pixels, column and row from the shape's lower left. Some of the chalk is thinner, always in the same places.
  const put = (c: number, r: number, colour?: string) => cells.set(`${c},${r}`, [c, r, colour ?? (mod(c * 7 + r * 3, 11) < 2 ? SOFT : CHALK)]);
  // A breath in raises its back by a pixel.
  const rise = (c: number, r: number) => (breath && shape === "curl" && c >= 7 && r >= 6 ? 1 : 0);
  q.rows.forEach((row, j) => [...row].forEach((v, c) => { if (v === "#") put(c, h - 1 - j + rise(c, h - 1 - j)); }));
  if (breath && shape === "curl") { put(14, 6); put(13, 8); }
  if (shape === "walk") HIPS.forEach((c, i) => {
    const d = step === undefined ? 0 : STEPS[step % 4][i], lifted = step !== undefined && step % 2 === 1 && (i + (step >> 1)) % 2 === 0;
    put(c, -1);
    put(c + d, lifted ? -1 : -2);
  });
  const n = Math.round(q.own * Math.max(0, Math.min(2, tail)));
  q.tail.slice(0, n).forEach(([c, r]) => put(c, r));
  for (const [c, r] of q.eyes) {
    if (open) { put(c, r, CHALK); put(c, r + 1, CHALK); }
    else put(c, r, SOFT);
  }
  if (shape === "head") for (const [c, r] of [[-2, 3], [-2, 1], [10, 3], [10, 1]]) put(c, r, SOFT);

  const left = q.at[0] + x, foot = q.at[1] + y, at = new Map<string, [number, number, string]>();
  for (const [c, r, colour] of cells.values()) { const X = left + (flip ? w - 1 - c : c); at.set(`${X},${foot + r}`, [X, foot + r, colour]); }
  const dots: Dot[] = [];
  if (behind) { for (const [c, r, colour] of at.values()) if (!onWindow(c, r)) dots.push(px(c, r, colour)); }
  else {
    // In front of the window: its lines are wiped from inside the cat and a pixel round it, or white would be lost on white.
    const spans = new Map<number, [number, number]>();
    for (const [c, r] of at.values()) { const [a, b] = spans.get(r) ?? [c, c]; spans.set(r, [Math.min(a, c), Math.max(b, c)]); }
    const wipe = new Set<string>();
    for (const [r, [a, b]] of spans) for (let c = a - 1; c <= b + 1; c++) wipe.add(`${c},${r}`);
    for (const [c, r] of at.values()) for (const [i, j] of [[0, 1], [0, -1]]) wipe.add(`${c + i},${r + j}`);
    for (const key of wipe) { const [c, r] = key.split(",").map(Number); if (!at.has(key) && onWindow(c, r)) dots.push(px(c, r, DARK)); }
    for (const [c, r, colour] of at.values()) dots.push(px(c, r, colour));
  }
  if (snore > 0) {
    const c = Math.round(-3 + 3 * snore), r = Math.round(7 + 5 * snore);
    for (const [i, j] of [[0, 3], [1, 3], [2, 3], [3, 3], [2, 2], [1, 1], [0, 0], [1, 0], [2, 0], [3, 0]]) dots.push(px(c + i, r + j, snore > .7 ? "#8b7cac" : SOFT));
  }
  return dots;
}

/** Where its loop goes, frame by frame. */
function at(k: number): CatPose | undefined {
  const walk = (a: number, b: number, from: number, to: number): CatPose => ({
    shape: "walk", x: Math.round(from + (to - from) * span(k, a, b)), step: Math.floor((k - a) / 3) % 4, open: true, right: to > from,
  });
  const hop = (a: number, b: number, [x0, y0]: Spot, [x1, y1]: Spot, high: number): { x: number; y: number } => {
    const t = swing(span(k, a, b));
    return { x: Math.round(x0 + (x1 - x0) * t), y: Math.round(y0 + (y1 - y0) * t + high * Math.sin(Math.PI * t)) };
  };
  // Asleep: a breath every four seconds, and a z after some of them.
  const asleep: CatPose = { shape: "curl", breath: mod(k, 48) >= 24, snore: k >= 40 && k < 160 && mod(k - 40, 60) < 36 ? (mod(k - 40, 60) + 1) / 36 : 0 };
  if (k < 186) return asleep;
  if (k < 204) return { shape: "curl", open: k >= 190 && !(k >= 196 && k < 199) };
  if (k < 234) return { shape: "stretch", open: k < 209 || k >= 228, x: k >= 212 && k < 226 ? -1 : 0 };
  if (k < 240) return { shape: "walk", open: true };
  if (k < 252) return walk(240, 252, 0, -3);
  // Up and in: it goes behind the window, its tail the last of it, and the panes are empty for a moment.
  if (k < 262) return { shape: "walk", open: true, behind: k >= 256, ...hop(252, 262, [-3, 0], [-7, 5], 2) };
  if (k < 268) return { shape: "walk", open: true, behind: true, x: -8, y: 5, tail: 1 - .15 * (k - 262) };
  if (k < 276) return undefined;
  // Two eyes in the panes, and then its face comes through the glass.
  if (k < 288) return { shape: "head", x: -10, y: 2, behind: true, open: !(k >= 280 && k < 283) };
  if (k < 304) return { shape: "head", x: -10, y: 2, open: true };
  if (k < 338) return { shape: "sit", x: -10, y: 6, open: !(k >= 314 && k < 318) && !(k >= 326 && k < 334) };
  if (k < 348) return { shape: "walk", open: true, right: true, ...hop(338, 348, [-7, 3], [-3, 0], 2) };
  if (k < 360) return walk(348, 360, -3, 0);
  // Round once, and down.
  if (k < 366) return { shape: "walk", open: true };
  if (k < 372) return { shape: "curl", open: true };
  return { shape: "curl", open: k < 376 };
}

export default {
  loop: 384,
  when: [],
  seats: [],
  least: 0,
  pose: () => ({}),
  stand: [{ x: 0, y: 0, draw: (s: Solids, k: number) => { const pose = at(k); return pose && chalkCat(s, pose); } }],
} satisfies Act;
