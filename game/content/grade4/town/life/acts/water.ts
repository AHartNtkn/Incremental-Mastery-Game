/** Watering a small flower bed: a few slow drops, a pause, a few more; the flowers perk up. A friend leans in to smell. */
import type { Dot, Solids } from "../../../../../src/life/draw";
import type { Act, Hold, Pose, Thing } from "../../../../../src/life/figure";
import { span, swing } from "../../../../../src/life/motion";
import { px, round, spot, stamp } from "../../../../../src/life/pixels";

const ease = (k: number, a: number, b: number) => swing(span(k, a, b));
const bump = (k: number, a: number, b: number, c: number, d: number) => ease(k, a, b) - ease(k, c, d);
const tip = (k: number) => bump(k, 8, 20, 42, 52) + bump(k, 58, 68, 82, 90);

const TULIP = ["a.a.a",
               "aaaaa",
               "laaad",
               "laaad",
               ".ddd."];
const DAISY = [".aaa.",
               "aayaa",
               "ayyyd",
               "aayad",
               ".ddd."];
const RED = { a: "#e4584a", l: "#ff9a7c", d: "#a8303f" };
const GOLD = { a: "#f7bf3c", l: "#ffe27a", d: "#c97d24" };
const WHITE = { a: "#fffaf0", y: "#f2b52e", d: "#b9b0cc" };
const LILAC = { a: "#b490e0", y: "#ffd84a", d: "#76559f" };
/** Column of the stem, height of the head's top, shape, colours, when it feels the water, how far it lifts. */
const BED: [number, number, string[], Record<string, string>, number, number][] =
  [[-8, 7, DAISY, LILAC, 30, 1], [-2, 11, TULIP, GOLD, 26, 2], [4, 16, TULIP, RED, 34, 2], [10, 12, DAISY, WHITE, 38, 1]];

function flowers(k: number): Dot[] {
  const m: Dot[] = [], G = "#4f9145", L = "#86c45a";
  BED.forEach(([c, top, shape, colours, at, lift], n) => {
    // Up after each pouring, then slowly easing down again.
    const w = Math.max(bump(k, at, at + 8, at + 24, at + 36), bump(k, at + 42, at + 50, 86, 95));
    const t = top + round(lift * w), droop = w < .25 && (n === 1 || n === 2) ? 1 : 0;
    for (let r = 3; r < t - 4; r++) m.push(px(c, r, G));
    // Two leaves, their tips lifting as it drinks.
    const side = n % 2 ? 1 : -1;
    m.push(px(c + side, 4, L), px(c + 2 * side, 4 + (w > .5 ? 1 : 0), L), px(c - side, 5, G), ...stamp(shape, colours, c - 2 + droop, t));
  });
  return m;
}

function bed(s: Solids, k: number, thing?: Thing): Dot[] | void {
  if (thing) return;   // the upgrade's own bed is already drawn at its building
  const wood = "#b0743f", rim = "#d9a466", dark = "#8a5530";
  s.box(wood, 0, -.5, .06, 2.6, 1, .42);
  for (const q of [-1, 1]) {   // feet and corner posts
    s.box(dark, q * 1.22, -.55, 0, .22, .2, .56); s.box(dark, q * 1.22, .35, 0, .22, .2, .56);
  }
  s.box(rim, 0, -.56, .4, 2.3, .14, .12); s.box(rim, 0, .4, .4, 2.3, .14, .12);
  s.box("soil", 0, -.42, .4, 2.36, .82, .09);
  const seam = Array.from({ length: 20 }, (_, i) => px(i - 10, -1, dark, -.5));
  return [...seam, ...flowers(k)];
}

// The can: held level, half tipped, pouring. o outline, t tin, l light, d shade.
const CAN = { o: "#1f5a66", t: "#3fa3a6", l: "#a2e0d2", d: "#2e7f8a" };
/** The art, the pixel the hand holds, the pixel the water leaves from. */
const CANS: [string[], [number, number], [number, number]][] = [
  [["....ooo......",
    "...o...o.....",
    ".ooooooooo.oo",
    "o..olllllootl",
    "o..otttttotoo",
    "o..otttttto..",
    ".ooodddddo...",
    "...ooooooo..."], [0, 4], [12, 4]],
  [["..ooo........",
    ".o...o.......",
    "o..ooooo.....",
    "o.olllttooo..",
    "o.otttttttooo",
    ".oottttttootl",
    "...oddddo..oo",
    "....oooo....."], [0, 3], [12, 6]],
  [["..oo.........",
    ".o..oo.......",
    "o..oltoo.....",
    "o.oltttloo...",
    ".oottttttdo..",
    "...otttddotoo",
    "....oddo..otl",
    ".....oo....oo"], [0, 2], [12, 7]]];

const can = (k: number): Hold => (_s, _p, hands) => {
  const [, y] = hands[0], [u, v] = spot(hands[0]), t = tip(k);
  const [art, [gu, gv]] = CANS[t < .3 ? 0 : t < .75 ? 1 : 2];
  // It is lifted a little as it tips; a short arm stretches up to the handle.
  const u1 = Math.min(u, 5), v1 = Math.max(v, 11) + round(2.5 * t), c = u1 - gu, r = v1 + gv;
  const m: Dot[] = [];
  for (let q = v + 1; q < v1; q++) m.push(px(u1, q, "#38343f", y), px(u1 + 1, q, "#38343f", y));
  m.push(...stamp(art, CAN, c, r, y));
  // A few slow drops from the rose, down among the flowers.
  const mu = c + CANS[2][2][0], mv = r - CANS[2][2][1];
  for (const start of [20, 26, 32, 38, 69, 75, 81]) {
    const a = (k - start) / 10;
    if (0 <= a && a < 1) {
      const d = round(mv - (mv - 4) * a ** 1.6), du = mu + 1 + round(2.6 * a ** .7);
      m.push(px(du, d, "#2f8fd6", y), px(du + 1, d, "#2f8fd6", y), px(du, d + 1, "#d8f4ff", y));
    } else if (1 <= a && a < 1.25) m.push(px(mu + 2, 4, "#d8f4ff", y), px(mu + 4, 4, "#d8f4ff", y));
  }
  return m;
};

const HEART = ["a.a",
               "aaa",
               ".a."];
function pose(i: number, k: number): Pose {
  if (i === 0) return { arms: [[1, -.3, .28, .2 - .05 * tip(k)]], hold: can(k), blink: [3, 4, 55, 56].includes(k) };
  // Leans in, shuts its eyes over the scent, comes back content.
  const n = bump(k, 30, 44, 66, 80), smell = 46 <= k && k < 66;
  const love: Hold = (_s, p) => {
    const a = (k - 52) / 22;
    if (!(0 <= a && a < 1)) return [];
    return stamp(HEART, { a: "#e8637a" }, Math.floor(p.fx * .5 * 10) - 1 + round(Math.sin(a * 5)), 22 + round(6 * a));
  };
  return { dx: -.45 * n, dy: 0, arms: [[-1, .02, -.28, -.3], [1, .02, -.28, -.3]], hop: 0, hold: love, blink: smell || [12, 13, 88, 89].includes(k) };
}

export default {
  loop: 96,
  when: ["morning"],
  seats: [{ x: -2.4, y: -.05, face: 1 }, { x: 2.3, y: -.05, face: 3 }],
  least: 1,
  pose,
  stand: [{ x: 0, y: 0, draw: bed }],
} satisfies Act;
