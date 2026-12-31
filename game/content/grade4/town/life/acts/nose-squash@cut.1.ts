/** Choosing a ribbon at the shop's left window (buildings/cut.1, window-reels.py). Both hands and a nose against the glass:
 *  breath fogs it. They picture themselves in a red bow, and the red reel gleams; head on one side: yellow; then green;
 *  then all very quickly, and they scratch their head. One last close look, nose to the pane... and they turn round to us
 *  delighted, the nose flat and red. A round print stays on the glass. An elbow wipes it into a far bigger one, and they
 *  stroll off.
 *
 *  Places are pixels of the building's canvas (280 by 136): the left window's glass is columns 106 to 123, rows 93 to 103,
 *  and its reels (window-reels.png) are in rows 97 to 103. The one in the bubble is made from whoever is there. */
import { draw, Solids, type Dot, type V3 } from "../../../../../src/life/draw";
import type { Act, Arm, Body, Hold, Pose } from "../../../../../src/life/figure";
import { smooth, span } from "../../../../../src/life/motion";
import { px, spot, stamp } from "../../../../../src/life/pixels";

const LOOP = 300;
const within = (k: number, a: number, b: number) => k >= a && k < b;
/** 0 to 1 and back: up from a to a + n, down again by b. */
const hump = (k: number, a: number, b: number, n = 5) => Math.min(smooth(span(k, a, a + n)), smooth(span(k, b, b - n)));

// ---- The window. Columns and rows are the canvas's. ----

/** The stand of the glass is at the foot of the building's front, so its picture's (0, 0, 0) is here on the canvas. */
const GLASS_Y = .6, COL = 115, ROW = 108;
const at = (col: number, row: number, colour: string) => px(col - COL, ROW - 1 - row, colour);

type Hue = "red" | "yellow" | "green";
/** Each reel's columns, and its body plain and gleaming. */
const REELS: Record<Hue, { cols: [number, number]; lit: string }> = {
  red: { cols: [108, 110], lit: "#e16052" },
  yellow: { cols: [113, 116], lit: "#ffeea2" },
  green: { cols: [119, 121], lit: "#98ca6c" },
};
/** When each gleams. */
const GLEAMS: [Hue, number, number][] = [["red", 78, 92], ["yellow", 105, 119], ["green", 133, 147], ["red", 151, 159], ["green", 159, 167], ["yellow", 167, 175], ["red", 175, 183]];

/** A patch on the glass about (col, row), rx by ry: a pale rim and a mist inside. Nothing goes over the frame. */
function patch(col: number, row: number, rx: number, ry: number, rim: string, mist: string | undefined): Dot[] {
  const dots: Dot[] = [];
  for (let y = 93; y <= 103; y++) for (let x = 106; x <= 123; x++) {
    const d = Math.hypot((x - col) / rx, (y - row) / ry);
    if (d > 1) continue;
    if (d > 1 - 1.4 / Math.min(rx, ry)) dots.push(at(x, y, rim));
    else if (mist) dots.push(at(x, y, mist));
  }
  return dots;
}

/** Where the nose goes. */
const NOSE_COL = 115, NOSE_ROW = 99;
const PRINT = [".wwww.", "wwbbww", "wbwwbw", "wwbbww", ".wwww."];

function glass(k: number): Dot[] {
  const dots: Dot[] = [];
  const gleam = GLEAMS.find(([, a, b]) => within(k, a, b));
  if (gleam) {
    const { cols, lit } = REELS[gleam[0]];
    for (let x = cols[0]; x <= cols[1]; x++) for (let y = 98; y <= 102; y++) dots.push(at(x, y, x === cols[0] ? "#faf3e0" : lit));
  }
  // Breath, a little more with every breath out, and gone again.
  if (within(k, 20, 74)) {
    const grow = smooth(span(k, 20, 30)) * .45 + smooth(span(k, 34, 44)) * .3 + smooth(span(k, 48, 58)) * .25;
    const gone = smooth(span(k, 62, 74)), r = (2 + 8 * grow) * (1 - gone);
    if (r > 1.6) dots.push(...patch(NOSE_COL, NOSE_ROW, r, r * .65, "#e6e3e3", "#b0d3db"));
  }
  // The print, there behind their head from the moment of the squash.
  if (within(k, 222, 263)) dots.push(...stamp(PRINT, { w: "#faf3e0", b: "#b0d3db" }, NOSE_COL - 3 - COL, ROW - 1 - (NOSE_ROW - 2)));
  // Wiped: bigger with every stroke of the elbow, and at last it clears.
  if (within(k, 263, 299)) {
    const big = Math.min(3, Math.floor((k - 263) / 6)), clear = smooth(span(k, 287, 299));
    const rx = (4.5 + big * 1.5) * (1 - clear), ry = (3 + big * .7) * (1 - clear);
    if (rx > 1.5) {
      // thin enough to see the reels through
      dots.push(...patch(NOSE_COL, NOSE_ROW, rx, ry, "#e6e3e3", undefined));
      // streaks, round and round
      for (let i = -Math.floor(rx) + 2; i < rx - 1; i++) {
        const lift = Math.round(Math.sin(i * .6) * 1.4);
        for (const row of [NOSE_ROW - 1 + lift, NOSE_ROW + 1 + lift]) if (Math.abs(row - NOSE_ROW) < ry - .5 && NOSE_COL + i >= 106 && NOSE_COL + i <= 123) dots.push(at(NOSE_COL + i, row, i % 3 ? "#faf3e0" : "#b0d3db"));
      }
    }
  }
  return dots;
}

/** A star over the reel that gleams, nearer us than whoever is there. */
function sparkle(k: number): Dot[] {
  const gleam = GLEAMS.find(([, a, b]) => within(k, a, b));
  if (!gleam) return [];
  const [hue, a, b] = gleam, col = Math.round((REELS[hue].cols[0] + REELS[hue].cols[1]) / 2), row = 93;
  const r = Math.round((b - a > 10 ? 4 : 3) * Math.min(1, Math.sin((Math.PI * (k - a + 1)) / (b - a + 1)) * 1.5));
  const dots: Dot[] = [], put = (x: number, y: number, c: string) => void dots.push(at(x, y, c));
  for (let i = -r - 1; i <= r + 1; i++) { put(col + i, row - 1, "#461c7a"); put(col + i, row + 1, "#461c7a"); put(col - 1, row + i, "#461c7a"); put(col + 1, row + i, "#461c7a"); }
  for (let i = -r; i <= r; i++) { put(col + i, row, "#ffeea2"); put(col, row + i, "#ffeea2"); }
  if (r > 2) for (const [i, j] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) put(col + i, row + j, "#f9cc69");
  put(col, row, "#faf3e0");
  return dots;
}

// ---- The thought. ----

/** The resident's own solids, without its arms, turned round to face us and made smaller. */
function little(s: Solids, k: number, front: number): { dots: (c: number, r: number) => Dot[]; rows: number; eye: (z: number) => number } {
  const body = s.list.filter((q) => !(q.kind === "ball" && q.r === .075));
  const small = body.map((q) => {
    const lo: V3 = [-q.hi[0] * k, -q.hi[1] * k, q.lo[2] * k], hi: V3 = [-q.lo[0] * k, -q.lo[1] * k, q.hi[2] * k];
    if (q.kind === "poly") return { ...q, lo, hi, planes: q.planes.map(([n, d]): [V3, number] => [[-n[0], -n[1], n[2]], d * k]) };
    const c: V3 = [-q.c[0] * k, -q.c[1] * k, q.c[2] * k];
    if (q.kind === "ball") return { ...q, lo, hi, c, r: q.r * k };
    if (q.axis < 2) c[q.axis] -= q.length * k;
    return { ...q, lo, hi, c, r0: (q.axis < 2 ? q.r1 : q.r0) * k, r1: (q.axis < 2 ? q.r0 : q.r1) * k, length: q.length * k };
  });
  const p = draw((o) => { o.list = small; }, 24, 24, 19);
  let top = p.h, bottom = 0;
  for (let y = 0; y < p.h; y++) for (let x = 0; x < p.w; x++) if (p.data[(y * p.w + x) * 4 + 3] === 255) { top = Math.min(top, y); bottom = Math.max(bottom, y); }
  return {
    rows: bottom - top + 1,
    eye: (z) => bottom - (19 - 1 - spot([0, -front * k, z * k])[1]),
    // its lowest row at r, its middle at column c
    dots: (c, r) => {
      const dots: Dot[] = [];
      for (let y = top; y <= bottom; y++) for (let x = 0; x < p.w; x++) {
        const i = (y * p.w + x) * 4;
        if (p.data[i + 3] === 255) dots.push(px(c + x - 12, r + bottom - y, "#" + [0, 1, 2].map((j) => p.data[i + j].toString(16).padStart(2, "0")).join("")));
      }
      return dots;
    },
  };
}

const BOW = ["oo.....oo", "obbo.obbo", "obbbobbbo", "obbooobbo", "oo.....oo"];
const BOWS: Record<Hue, Record<string, string>> = {
  red: { o: "#6f0f32", b: "#e16052" },
  yellow: { o: "#8b5846", b: "#f9cc69" },
  green: { o: "#2d514a", b: "#72a759" },
};
const WEARS: [Hue, number][] = [["red", 48], ["yellow", 97], ["green", 125], ["red", 151], ["green", 159], ["yellow", 167], ["red", 175]];

/** Their front, from the solids, at a height. */
const frontAt = (s: Solids, z: number) => Math.max(.1, ...s.list.filter((q) => q.lo[2] <= z && q.hi[2] >= z && !(q.kind === "ball" && q.r <= .13)).map((q) => -q.lo[1]));
const headTop = (s: Solids) => Math.max(...s.list.map((q) => q.hi[2]));

/** The bubble, up and to the left of their head. `dx` is where they stand, so that it stays by the window's side. */
function thought(s: Solids, p: Body, k: number): Dot[] {
  if (!within(k, 44, 188)) return [];
  const top = headTop(s), eyes = p.eyeline ?? top * .65;
  // a little puff between their head and the cloud
  const puffs = [stamp(["ooo", "owo", "ooo"], { o: "#461c7a", w: "#faf3e0" }, -8, Math.min(21, Math.round(top * 7.07) + 9), -.6)];
  if (k < 47 || k >= 185) return puffs[0];
  const CX = -14, CY = 29, RX = 7.6, RY = 9, dots: Dot[] = [...puffs[0]];
  const inside = (x: number, y: number) => Math.hypot(x / RX, y / RY) <= 1 + .07 * Math.cos(Math.atan2(y, x) * 9);
  for (let y = -10; y <= 10; y++) for (let x = -9; x <= 9; x++) {
    if (!inside(x, y)) continue;
    const edge = !inside(x + 1, y) || !inside(x - 1, y) || !inside(x, y + 1) || !inside(x, y - 1);
    dots.push(px(CX + x, CY + y, edge ? "#461c7a" : "#faf3e0"));
  }
  const me = little(s, Math.min(.62, 1.55 / top), frontAt(s, eyes));
  const foot = CY - Math.round((me.rows + 2) / 2), crown = foot + me.rows - 1;
  dots.push(...me.dots(CX, foot));
  const row = foot + me.eye(eyes);
  for (const q of [-2, 1]) dots.push(px(CX + q, row, "#2b2140"), px(CX + q, row + 1, "#2b2140"));
  const hue = WEARS.filter(([, f]) => f <= Math.max(k, 48)).pop()![0];
  dots.push(...stamp(BOW, BOWS[hue], CX - 4, crown + 3));
  return dots;
}

// ---- Them. ----

/** A round red nose pressed flat, happy shut eyes over it and a grin under it. */
function face(s: Solids, p: Body): Dot[] {
  const top = headTop(s), eyes = p.eyeline ?? top * .65, [x] = p.at(eyes), front = frontAt(s, eyes - .2);
  const r = spot([x, -front, eyes])[1], col = Math.round(x * 10), y = -front - .05;
  return [
    // ^ ^ over the eyes the kind has shut
    ...stamp([".k..k.", "k.kk.k"], { k: "#2b2140" }, col - 3, r + 2, y),
    ...stamp([".rrrr.", "rwwrrr", ".oooo."], { o: "#6f0f32", r: "#e16052", w: "#eeada4" }, col - 3, r, y),
    ...stamp(["k..k", ".kk."], { k: "#2b2140" }, col - 2, r - 3, y),
    px(col - 4, r - 1, "#eeada4", y), px(col + 3, r - 1, "#eeada4", y),
  ];
}

const limb = (s: Solids, a: V3, b: V3) => { for (let i = 0; i < 7; i++) s.ball("black", a[0] + (b[0] - a[0]) * i / 6, a[1] + (b[1] - a[1]) * i / 6, a[2] + (b[2] - a[2]) * i / 6, .075); };

function hold(k: number): Hold {
  return (s, p, hands) => {
    const dots: Dot[] = [];
    if (within(k, 16, 184) || within(k, 212, 230)) {
      // flat pale palms on the pane
      if (within(k, 18, 64) || within(k, 214, 230)) for (const h of hands) { const [c, r] = spot(h); dots.push(...stamp(["ww", "ww"], { w: "#faf3e0" }, c - 1, r + 1, -.5)); }
      dots.push(...thought(s, p, k));
    } else if (within(k, 184, 210)) {
      dots.push(...thought(s, p, k));
      // Scratching: the elbow out, the hand working at the side of the head.
      const top = headTop(s), eyes = p.eyeline ?? top * .65, high = Math.min(top - .2, eyes + .55);
      const wide = Math.max(...s.list.filter((q) => q.lo[2] <= high && q.hi[2] >= high).map((q) => q.hi[0]));
      const shoulder: V3 = [Math.min(wide, .45), 0, Math.min(eyes - .3, 1.1)];
      const rub = within(k, 190, 207) ? [0, .12, .2, .12][Math.floor(k / 2) % 4] : 0;
      const elbow: V3 = [wide + .5, -.2, shoulder[2] - .1], hand: V3 = [wide + .05, -.35, high + .15 + rub];
      limb(s, shoulder, elbow);
      limb(s, elbow, hand);
      s.ball("#e6e3e3", ...hand, .16);
      // and what they can't decide
      if (within(k, 188, 208)) dots.push(...stamp([".ooo.", "oyyyo", "oo.yo", ".oyo.", ".ooo.", ".oyo.", ".ooo."], { o: "#461c7a", y: "#ffeea2" }, -7, Math.round(top * 7.07) + 8, -.5));
      if (within(k, 190, 207)) {
        const [c, r] = spot(hand), jig = Math.floor(k / 4) % 2;
        for (const [a, b] of [[3, 3 + jig], [4, 4 + jig], [5, 1 - jig], [6, 1 - jig], [1, 5], [1, 6]]) dots.push(px(c + a, r + b, "#2b2140", -.5));
      }
    }
    if (p.face === 0 && within(k, 230, 298)) dots.push(...face(s, p));
    return dots;
  };
}

/** Where they stand, in units right of their seat: aside for each reel, and past the print to wipe it. */
const WAY: [number, number][] = [[0, 0], [66, 0], [78, .4], [92, .4], [106, -.7], [120, -.7], [133, -.3], [147, -.3], [154, 0], [244, 0], [256, .9], [280, .9], [294, 0], [LOOP, 0]];
/** And how far toward the window. */
const NEAR: [number, number][] = [[0, 0], [10, 0], [18, .25], [182, .25], [190, 0], [210, 0], [218, .55], [229, .55], [234, 0], [LOOP, 0]];
/** Their head to one side. */
const TILT: [number, number][] = [[0, 0], [66, 0], [78, .12], [92, .12], [105, -.13], [120, -.13], [133, .12], [147, .12], [155, -.07], [163, .07], [171, -.07], [179, .07], [184, -.06], [208, -.06], [214, 0], [LOOP, 0]];
function path(way: [number, number][], k: number) {
  const n = way.findIndex(([f]) => f > k), [a, from] = way[n - 1], [b, to] = way[n];
  return from + (to - from) * smooth(span(k, a, b));
}

const BLINKS = [6, 56, 100, 141, 205, 240, 275];

function pose(k: number): Pose {
  const dx = path(WAY, k), dy = path(NEAR, k), lean = path(TILT, k);
  // Round to us, their eyes are shut with joy (and drawn over, in `face`).
  const q: Pose = { dx, dy, lean, blink: within(k, 230, 298) || BLINKS.some((b) => within(k, b, b + 3)), hold: hold(k) };
  if (Math.abs(path(WAY, (k + 1) % LOOP) - dx) > .02) q.step = Math.floor(k / 4) % 4;
  // Both hands on the glass.
  const up = within(k, 212, 232) ? hump(k, 212, 232, 6) : hump(k, 10, 186, 8);
  if (up > 0) q.arms = [[-1, .3 * up, .1, .2 * up], [1, .3 * up, .1, .2 * up]];
  // Round to us: a happy bounce, arms out.
  if (within(k, 230, 244)) {
    q.face = 0;
    q.hop = Math.abs(Math.sin((Math.PI * (k - 230)) / 7)) * .25;
    q.arms = [[-1, .36, 0, .22], [1, .36, 0, .22]];
  }
  if (within(k, 244, 260)) q.face = 0;
  // The elbow, round and round.
  if (within(k, 260, 282)) {
    const a = ((k - 260) / 6) * 2 * Math.PI, wipe: Arm = [1, .4 + .1 * Math.cos(a), .15, .08 + .14 * Math.sin(a)];
    q.arms = [wipe];
    q.lean = .07 + .03 * Math.cos(a);
  }
  // Off they stroll, pleased with it all.
  if (within(k, 282, 296)) { q.face = 0; q.arms = [[-1, .12, -.1, -.25], [1, .12, -.1, -.25]]; }
  return q;
}

export default {
  loop: LOOP,
  when: [],
  seats: [{ x: 0, y: 0, face: 2 }],
  least: 1,
  pose: (_seat, k) => pose(k),
  stand: [
    // The glass behind whoever is there, and the gleams before them.
    { x: 0, y: GLASS_Y, draw: (_s, k) => glass(k) },
    { x: 0, y: GLASS_Y - 1.6, draw: (_s, k) => sparkle(k).map(([x, y, z, c]): Dot => [x, y, z + 1.6, c]) },
  ],
} satisfies Act;
