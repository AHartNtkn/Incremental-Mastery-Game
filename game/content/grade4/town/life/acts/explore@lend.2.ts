/** Exploring at the Cocoa Baths: where is the fourth quarter? One looks up at the roof and points, and the three quarters
 *  of the broken square light up one after another; three, says a hand. The friend, one huge eye in a magnifying glass,
 *  looks under the doormat, round the left corner and round the right. The first strolls over to lean on the door, and
 *  there beside their hand the quarter in it glows: it was there all along. Both see it, and at once both whistle and
 *  stroll off as if they had known.
 *
 *  Pixels here are columns right of and rows up from the middle of the building's front at the ground (building.png's
 *  column 140, row 107). The glow is drawn over the quarters themselves, and the two corners of the wrapper are copied
 *  from building.png (columns 114 to 119 and 160 to 165) to stand in front of whoever goes behind them. */
import type { Dot, Solids } from "../../../../../src/life/draw";
import type { Act, Body, Face, Pose } from "../../../../../src/life/figure";
import { smooth, span, swing } from "../../../../../src/life/motion";
import { C45, line, px, spot, stamp, type Spot } from "../../../../../src/life/pixels";

const LOOP = 408;
/** A pixel of depth, in units. */
const DEEP = 1 / (10 * C45);
/** Seat 0 is at the building's (0, -1.5): the building's y plus this is ours. */
const OUT = 1.5;

// ---- building.png's two front corners
const WALL = {a: "#1e3986", b: "#5b86c2", c: "#30151b", d: "#8b5846", e: "#3a2532", f: "#3d6db5", g: "#c8c1c8", h: "#745f99", i: "#4d2b73", j: "#ac98c4", k: "#8b7cac", l: "#171976", m: "#2f4f98", n: "#faf3e0", o: "#5596c4", p: "#7bb4e0", q: "#230820", r: "#4e2c2f", s: "#5e448b"};
const LEFT = ["abcdde", "abffaa", "abbffa", "abbbff", "agghig", "aggjjk", "agjjjk", "ajjjjj", "ljjjjj", "lmmmmm", "lmmmmm", "lmmmmm", "lmmmmm", "lmmmmm", "lmmmmm", "lmmmmm", "lmmmmm", "lmmmmm", "lmmmmm", "lmmnnn", "lmmggg", "lmmggo", "lmmggo", "lmmggo", "lmmggg", "lmmggo", "lmmggp", "lmmggp", "lmmggg", "mmmmmm", "mmmmmm", "mmmmmm"];
const RIGHT = ["qrrqml", "aaamma", "aaabba", "ffbbba", "ggsgga", "kgjjga", "gjjjja", "jjjjja", "jjjjjl", "mmmmml", "mmmmml", "mmmmml", "mmmmml", "mmmmml", "mmmmml", "mmmmml", "mmmmml", "mmmmml", "mmmmml", "nnnmml", "gggmml", "oggmml", "oggmml", "oggmml", "gggmml", "oggmml", "oggmml", "oggmml", "gggmml", "mmmmmm", "mmmmmm", "mmmmmm"];

/** What the upgrades put at the two corners, copied from their own images. */
const COPIED = {"a": "#2f4f98", "b": "#1e3986", "c": "#b4abc2", "d": "#130063", "e": "#8b5846", "f": "#5b86c2", "g": "#c8c1c8", "h": "#3d6db5", "i": "#171976", "j": "#b09078", "k": "#745f99", "l": "#7c2938", "m": "#9e3443", "n": "#4e0632", "o": "#ac98c4", "p": "#e6e3e3", "q": "#5e448b", "r": "#a48976", "s": "#ffeea2", "t": "#724f40", "u": "#e4bd83", "v": "#faf3e0", "w": "#3a2532", "x": "#0d021e", "y": "#30151b", "z": "#e9dabc", "A": "#e16052", "B": "#6f0f32", "C": "#4c3d48"};
const UPGRADES: [needs: string, column: number, row: number, art: string[]][] = [
  ["ladder-mug", -26, 13, ["a...", "a...", "a...", "bb..", "cbb.", "cbbc", "cbbc", "cb..", "bb..", "db..", "db..", "db..", "db..", "eb.."]],
  ["slide-mug", 25, 30, ["f", "f", "f", "f", "f", "f", "f", "a", "a", "a", ".", ".", ".", ".", ".", ".", ".", "a", "a", "a", "a", "g", "g", "g", "g", "h", "b", "i", "i", "i", "j"]],
  ["foil-balcony", 20, 31, ["g.....", "k.....", "g..aa.", "gbaa..", "cc....", "......", "......", "......", "......", "llllld", "mmmmnd", "oooond", "cpppnd", "qqqqqd"]],
  ["gold-stripe", -26, 17, ["rsssss", "tuuuuu", "tuuuuu", "tuuuuu"]],
  ["gold-stripe", 20, 17, ["sssssr", "uuuuut", "uuuuut", "uuuuut"]],
  ["window-boxes", -24, 6, ["vvvv", "vvvv", "ppvg", "ppgg", "ppgg", "npgg", "nnnn"]],
  ["window-boxes", 20, 6, ["vvvvb", "vvvvb", "pvgcb", "pggcb", "pggcb", "pggnb", "nnnnb"]],
  ["milk-carton", -22, 29, ["fh"]],
  ["peeled-corner", -26, 28, ["wwwwww", "xyyyyy", "xyyyyy", "xyyyyy", "xyyyyy", "xyyyyy", "xyyyyf", "xyyfvg", "xfaggg", "avgggg", "gggggg"]],
];

// ---- where each goes: [frame, x, y] in the building's units
type Way = [number, number, number][];
const FIRST: Way = [[0, 0, -1.5], [6, 0, -1.5], [28, -1.6, -1.3], [224, -1.6, -1.3], [258, -1.4, -.3], [330, -1.4, -.3], [368, -2.5, -1.2], [378, -2.5, -1.2], [404, 0, -1.5], [LOOP, 0, -1.5]];
const FRIEND: Way = [[0, 2.3, -1.4], [108, 2.3, -1.4], [128, 1.45, -.75], [164, 1.45, -.75], [180, -3, -.7], [188, -2.9, .3], [192, -2.35, .3], [204, -3, .3], [218, -3, .3], [226, -2.35, .3], [234, -3, -.7],
  [258, 2.9, -.7], [264, 2.8, .3], [268, 2.25, .3], [280, 2.9, .3], [292, 2.9, .3], [298, 3, .3], [304, 2.8, -.8], [316, 1.35, -.9], [330, 1.35, -.9], [368, 3, -1.3], [378, 3, -1.3], [404, 2.3, -1.4], [LOOP, 2.3, -1.4]];
function along(way: Way, k: number) {
  const n = Math.max(1, way.findIndex(([at]) => at > k)), [a, x0, y0] = way[n - 1], [b, x1, y1] = way[n], u = smooth(span(k, a, b));
  const moving = x0 !== x1 || y0 !== y1;
  return { x: x0 + (x1 - x0) * u, y: y0 + (y1 - y0) * u, moving, side: (x1 < x0 ? 3 : 1) as Face, step: moving ? Math.floor(k / 3) % 4 : undefined };
}

// ---- the glow
type Box = [left: number, foot: number, w: number, h: number];
const ROOF: Box[] = [[8, 41, 8, 8], [19, 41, 8, 8], [19, 50, 8, 7]];
const DOOR: Box = [-3, 3, 6, 5];
/** A square of chocolate lit from inside, as far as `u` of the way: first a warm edge, then all of it. */
function glow([c, r, w, h]: Box, u: number, halo: boolean): Dot[] {
  if (u <= 0) return [];
  const m: Dot[] = [];
  for (let i = 0; i < w; i++) for (let j = 0; j < h; j++) {
    const top = j >= h - 2, left = i < 2, low = j === 0 || i === w - 1, edge = i === 0 || j === 0 || i === w - 1 || j === h - 1;
    const full = low ? "#d57c47" : top ? "#ffeea2" : left ? "#f9cc69" : "#e3b347";
    if (u > .6) m.push(px(c + i, r + j, full));
    else if (u > .3) m.push(px(c + i, r + j, top ? "#d7ae76" : "#d57c47"));
    else if (edge) m.push(px(c + i, r + j, "#d57c47"));
  }
  if (halo && u > .6) {
    for (let i = 0; i < w; i++) m.push(px(c + i, r - 1, "#f9cc69"), px(c + i, r + h, "#ffeea2"));
    for (let j = 0; j < h; j++) m.push(px(c - 1, r + j, "#ffeea2"), px(c + w, r + j, "#f9cc69"));
    // Four little sparks off its corners.
    for (const [i, j] of [[-3, -3], [w + 2, -3], [-3, h + 2], [w + 2, h + 2]]) m.push(px(c + i, r + j, "#ffeea2"), px(c + i + (i < 0 ? 1 : -1), r + j + (j < 0 ? 1 : -1), "#f9cc69"));
  }
  if (halo && u > .8) {
    for (let i = -1; i <= w; i += 2) m.push(px(c + i, r - 2, "#f9cc69"), px(c + i, r + h + 1, "#f9cc69"));
    for (let j = 0; j <= h; j += 2) m.push(px(c - 2, r + j, "#f9cc69"), px(c + w + 1, r + j, "#f9cc69"));
  }
  return m;
}
/** When each quarter on the roof lights. */
const LIT = [36, 54, 72];
const lit = (k: number, from: number, to: number) => Math.min(span(k, from, from + 9), span(k, to, to - 12), 1);

/** The doormat, its right end turned up while somebody looks under it. */
function mat(k: number): Dot[] {
  const up = smooth(span(k, 136, 144)) - smooth(span(k, 158, 164)), m: Dot[] = [];
  for (let c = -8; c <= 7; c++) {
    const flap = c > -1 ? Math.round(up * (c + 1) * .65) : 0;
    for (let r = -5; r <= -1; r++) {
      const edge = r === -5 || r === -1 || c === -8 || c === 7;
      // Turned up, we see its dark underside, and the bare step beneath.
      m.push(px(c, r + flap, edge ? "#5e3b32" : flap > 1 ? "#724f40" : (c + r) % 3 ? "#c39d63" : "#a57c5f"));
    }
  }
  return m;
}

// ---- what is held
/** A pale hand edged in ink, three fingers spread so that they can be counted. */
function three([c, r]: Spot): Dot[] {
  const on = new Set<string>();
  for (let i = -2; i <= 2; i++) for (let j = 0; j < 3; j++) on.add(`${c + i},${r + j}`);
  for (let j = 3; j < 8; j++) for (const i of [-2 - Math.floor((j - 1) / 2), 0, 2 + Math.floor((j - 1) / 2)]) on.add(`${c + i},${r + j}`);
  const m: Dot[] = [];
  for (let i = c - 7; i <= c + 7; i++) for (let j = r - 1; j <= r + 8; j++) {
    if (on.has(`${i},${j}`)) m.push(px(i, j, "#faf3e0"));
    else if ([[1, 0], [-1, 0], [0, 1], [0, -1]].some(([a, b]) => on.has(`${i + a},${j + b}`))) m.push(px(i, j, "#2b2140"));
  }
  return m;
}

const NOTE = [".kk", ".k.", ".k.", "kk.", "kk."];
/** Notes floating up from beside a head: whistling. */
function notes(c: number, r: number, k: number, way: 1 | -1): Dot[] {
  if (k < 330 || k >= 376) return [];
  return [0, 12].flatMap((late) => {
    const t = (k - 330 - late) % 24;
    if (k - 330 < late) return [];
    const x = c + way * (5 + Math.floor(t / 4)), y = r + Math.floor(t / 2) + (t > 11 ? 1 : 0);
    const halo = NOTE.flatMap((row, j) => [...row].flatMap((q, i) => (q === "k" ? [[1, 0], [-1, 0], [0, 1], [0, -1]].map(([a, b]) => px(x + i + a, y - j + b, "#faf3e0")) : [])));
    return [...halo, ...stamp(NOTE, { k: "#171976" }, x, y)];
  });
}

/** The top of a head, in pixels. */
const crown = (s: Solids): Spot => {
  const top = s.list.reduce((a, q) => (q.hi[2] > a.hi[2] ? q : a));
  return spot([(top.lo[0] + top.hi[0]) / 2, (top.lo[1] + top.hi[1]) / 2, top.hi[2]]);
};

/** The magnifying glass at the eye, one huge eye in it, looking (dx, dy). */
function glass(s: Solids, p: Body, hand: Spot, [dx, dy]: [number, number], blink: boolean, cx: number): Dot[] {
  const eye = p.eyeline ?? Math.max(...s.list.map((q) => q.hi[2])) - .35;
  const front = Math.max(0, ...s.list.filter((q) => q.lo[2] <= eye && q.hi[2] >= eye).map((q) => -q.lo[1]));
  const cy = spot([0, -front, eye])[1];
  const m: Dot[] = [];
  const back = Math.hypot(hand[0] - cx, hand[1] - cy) || 1;
  for (const [c, r] of line(hand, [Math.round(cx + 5 * (hand[0] - cx) / back), Math.round(cy + 5 * (hand[1] - cy) / back)])) m.push(px(c, r, "#8b5846"), px(c + 1, r, "#4e2c2f"));
  for (let i = -6; i <= 6; i++) for (let j = -6; j <= 6; j++) {
    const q = Math.hypot(i, j);
    if (q > 5.6) continue;
    let colour = "#b0d3db";
    if (q > 4.5) colour = j - i > 3 ? "#f9cc69" : j - i < -3 ? "#8b5846" : "#d57c47";
    else if (blink) colour = j === 0 || (j === -1 && Math.abs(i) > 2 && Math.abs(i) < 5) ? "#0d021e" : "#eeada4";
    else if ((i / 4.2) ** 2 + (j / 3.5) ** 2 <= 1) {
      const u = i - dx, v = j - dy;
      colour = (u === -1 || u === 0) && v === 1 ? "#faf3e0" : Math.abs(u) <= 1 && Math.abs(v) <= 1 ? "#0d021e" : Math.hypot(u, v) < 2.7 ? "#3d6db5" : "#faf3e0";
    } else if ((i / 4.2) ** 2 + ((j - .9) / 3.5) ** 2 <= 1) colour = "#4e2c2f";   // the lid
    m.push(px(cx + i, cy + j, colour));
  }
  m.push(px(hand[0], hand[1], "#38343f"), px(hand[0] + 1, hand[1], "#38343f"));
  return m;
}

const BEHIND = [[-1, .04, -.14, -.3], [1, .04, -.14, -.3]] as NonNullable<Pose["arms"]>;
/** Both see it: a little start. */
const start = (k: number) => (k >= 312 && k < 320 ? .2 * Math.sin((Math.PI * (k - 312)) / 8) : 0);
const whistling = (k: number) => k >= 328 && k < 378;
const blinks = (k: number, ...at: number[]) => at.some((a) => k >= a && k < a + 2);

function first(k: number): Pose {
  const w = along(FIRST, k), pose: Pose = { dx: w.x, dy: w.y + OUT, step: w.step, blink: blinks(k, 100, 150, 246, 322, 390) };
  // Which way they face.
  pose.face = k < 6 ? 2 : k < 28 ? 3 : k < 82 ? 2 : k < 224 ? 0 : k < 250 ? 1 : k < 308 ? 0 : k < 330 ? 1 : k < 368 ? 3 : k < 378 ? 0 : k < 404 ? 1 : 2;
  pose.hop = start(k) + (whistling(k) && w.moving && w.step! % 2 ? .06 : 0);
  if (k >= 28 && k < 82) {
    // Pointing up at each as it lights, from one to the next.
    const n = smooth(span(k, 48, 54)) + smooth(span(k, 66, 72)), up = smooth(span(k, 28, 36));
    const out = .2 + .1 * Math.min(1, n), high = .42 + .1 * Math.max(0, n - 1);
    pose.arms = [[1, .06, 0, -.33], [-1, out * up, .1, -.3 + (high + .3) * up]];
    pose.hold = (_, p, hands) => {
      const [c, r] = spot(hands[1]);
      return up > .9 ? [px(c, r, "#38343f"), px(c + 1, r + 1, "#38343f"), px(c + 2, r + 2, "#38343f")] : [];
    };
  } else if (k >= 86 && k < 124) {
    pose.arms = [[-1, .06, 0, -.33], [1, .4, .1, .16]];
    pose.hold = (_, p, hands) => { const [c, r] = spot(hands[1]); return three([c + 4, r - 1]); };
  } else if (k >= 196 && k < 222) {
    // Where can it be? A shrug.
    const u = swing(span(k, 196, 204)) - swing(span(k, 214, 222));
    pose.arms = [[-1, .06 + .3 * u, 0, -.33 + .3 * u], [1, .06 + .3 * u, 0, -.33 + .3 * u]];
    pose.lean = -.08 * u;
  } else if (k >= 258 && k < 326) {
    // Propped on the door with one hand, at their ease.
    pose.lean = k < 308 ? .1 : .03;
    pose.arms = [[-1, .06, 0, -.33], [1, .4, 0, -.04]];
  } else if (whistling(k)) {
    pose.arms = BEHIND;
    const way = pose.face === 1 ? -1 : 1;
    pose.hold = (s) => { const [c, r] = crown(s); return notes(c, r - 7, k, way); };
  }
  return pose;
}

/** Where the big eye is looking. */
function gaze(k: number): [number, number] {
  if (k < 82) return [1, 1];
  if (k < 108) return [-1, 0];
  if (k >= 130 && k < 164) return k < 150 ? [-1, -1] : k < 157 ? [1, -1] : [-1, -1];
  if (k >= 180 && k < 232) return k < 210 ? [-1, 0] : [-1, -1];
  if (k >= 258 && k < 304) return k < 284 ? [1, 0] : [1, -1];
  if (k >= 304 && k < 330) return [-1, 0];
  return [0, 0];
}

function friend(k: number): Pose {
  const w = along(FRIEND, k), pose: Pose = { dx: w.x - 2.3, dy: w.y + OUT - .1, step: w.step, blink: blinks(k, 60, 118, 240, 346, 394) };
  pose.face = w.moving ? w.side : 0;
  // Behind a corner it faces us, and peeps out.
  const left = k >= 188 && k < 228, right = k >= 264 && k < 298;
  if (left || right) { pose.face = 0; pose.step = undefined; pose.lean = left ? -.1 : .1; }
  if (whistling(k) && k >= 368) pose.face = 0;
  const crouch = smooth(span(k, 128, 136)) - smooth(span(k, 158, 164));
  pose.sunk = .12 * crouch;
  if (crouch) pose.lean = -.12 * crouch;
  pose.hop = start(k);
  const searching = k >= 116 && k < 326, side = pose.face === 3 ? -1 : 1;
  if (searching) {
    pose.arms = [[-side as -1 | 1, .04, 0, -.32], [side, .22, .25, -.14]];
    const cx = left ? -3 : right ? 3 : pose.face === 3 ? -4 : pose.face === 1 ? 4 : crouch > .5 ? -3 : 2;
    pose.hold = (s, p, hands) => glass(s, p, spot(hands[1]), gaze(k), blinks(k, 112, 170, 320), cx);
  } else if (whistling(k)) {
    pose.arms = BEHIND;
    pose.hold = (s) => { const [c, r] = crown(s); return notes(c, r - 7, k - 6, pose.face === 3 ? 1 : -1); };
  } else {
    // The glass hangs by their side.
    pose.arms = [[-1, .06, 0, -.33], [1, .2, .08, -.24]];
    pose.hold = (_, p, hands) => {
      const [c, r] = spot(hands[1]);
      return [px(c, r - 1, "#8b5846"), px(c, r - 2, "#8b5846"), ...stamp([".ooo.", "obwbo", "obbbo", "obbbo", ".ooo."], { o: "#d57c47", b: "#b0d3db", w: "#faf3e0" }, c - 2, r - 3)];
    };
  }
  return pose;
}

/** A stand whose own pixel (0, 0) falls on the building's: `n` pixels of depth behind the front. */
const onFront = (n: number) => OUT + n * DEEP;
const back = (n: number, dots: Dot[]) => dots.map(([x, y, z, c]): Dot => [x, y, z - n * DEEP, c]);

export default {
  loop: LOOP,
  when: ["morning", "recess"],
  seats: [{ x: 0, y: 0, face: 2 }, { x: 2.3, y: .1, face: 0 }],
  least: 2,
  pose: (i, k) => (i === 0 ? first(k) : friend(k)),
  stand: [
    // On the building itself, behind everybody.
    { x: 0, y: onFront(18), draw: (_, k) => back(18, [...ROOF.flatMap((q, i) => glow(q, lit(k, LIT[i], 122), false)), ...glow(DOOR, lit(k, 284, 334), true), ...mat(k)]) },
    // The wrapper's two corners, in front of whoever is round them.
    { x: 0, y: onFront(0), draw: () => [...stamp(LEFT, WALL, -26, 31), ...stamp(RIGHT, WALL, 20, 31)] },
    ...UPGRADES.map(([needs, c, r, art], i) => {
      // Each a hair nearer than the last, and than the wall behind them.
      const n = -.01 * (i + 1);
      return { needs, x: 0, y: onFront(n), draw: () => back(n, stamp(art, COPIED, c, r)) };
    }),
  ],
} satisfies Act;
