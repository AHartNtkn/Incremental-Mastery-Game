/** Watering the butterfly house's two nectar flowers, one each, the same on both sides: a splash left, a splash right,
 *  both together, and each flower stands a pixel taller each time. Then one splash too many on the right. They stare.
 *  The left one thinks, walks all the way over with its can held level, and solemnly empties the last drop on the
 *  friend's head. Even. They shake on it, two drips fall, and both go back to their places.
 *
 *  All of the building is in its own units here: (x, y) from the middle of its front. The flowers' heads are copied from
 *  flowers.png and drawn again, higher. The right pot's caterpillar is left alone: the water arcs
 *  over it into the flower. No arm stretches: the cans are held out at chest height, on tiptoe to pour. */
import type { Dot, Solids } from "../../../../../src/life/draw";
import type { Act, Body, Face, Hold, Pose } from "../../../../../src/life/figure";
import { mod, span, swing } from "../../../../../src/life/motion";
import { C45, px, stamp, type Spot } from "../../../../../src/life/pixels";

const LOOP = 504;
const ease = (k: number, a: number, b: number) => swing(span(k, a, b));
const bump = (k: number, a: number, b: number, c: number, d: number) => ease(k, a, b) - ease(k, c, d);
/** A path through [frame, value] points, easing from each to the next. */
const path = (k: number, points: [number, number][]) => {
  let v = points[0][1];
  for (let i = 1; i < points.length; i++) if (k > points[i - 1][0]) v += (points[i][1] - v) * ease(k, points[i - 1][0], points[i][0]);
  return v;
};
const within = (k: number, spans: [number, number][]) => spans.some(([a, b]) => k >= a && k < b);

/** The seats (building.json has seat 0's), and where they stand to water: a step in and back, clear of the caterpillar. */
const HOME = [4, -1.3] as const, SPOT = [2.7, 0] as const;
/** Where the left one stands to even things up, a can's length off, and then steps in to shake hands. */
const NEAR = .9, SHAKE = 1.35;
/** The flowers, in the building's pixels: their column, out from the middle, and the top row of their heads. */
const FLOWER = 53, TOP = 11;

// ---- Where each is ----

function leftAt(k: number): [number, number] {
  const x = path(k, [[0, -HOME[0]], [30, -SPOT[0]], [276, -SPOT[0]], [332, NEAR], [386, NEAR], [396, SHAKE], [438, SHAKE], [488, -HOME[0]]]);
  const y = path(k, [[0, HOME[1]], [30, SPOT[1]], [438, SPOT[1]], [488, HOME[1]]]);
  return [x, y];
}
function rightAt(k: number): [number, number] {
  return [path(k, [[0, HOME[0]], [30, SPOT[0]], [444, SPOT[0]], [472, HOME[0]]]), path(k, [[0, HOME[1]], [30, SPOT[1]], [444, SPOT[1]], [472, HOME[1]]])];
}

// ---- The splashes ----

/** When each can pours into its flower, from and to. The right one's third is the one too many. */
const POURS: [[number, number][], [number, number][]] = [[[44, 62], [128, 146]], [[86, 104], [128, 146], [180, 198]]];
const pouring = (side: 0 | 1, k: number) => POURS[side].reduce((v, [a, b]) => v + bump(k, a - 10, a, b, b + 10), 0);
/** How many pixels taller a flower stands: one more after each splash, and down again at the very end. */
const perk = (side: 0 | 1, k: number) => {
  const up = POURS[side].filter(([a]) => k >= a + 14).length;
  return Math.max(0, up - Math.max(0, Math.floor((k - 478) / 6)));
};

// ---- The cans ----

const TIN = { o: "#6f0f32", t: "#e16052", l: "#eeada4", d: "#c34a48" };
/** Spout to the right, held by the handle at its back, the fourth row's first pixel: level, and tipped. */
const LEVEL = [
  "..ooo......",
  ".o...o.....",
  "olllllo..ll",
  "otttttooooo",
  "otttttto...",
  "odddddo....",
  ".ooooo....."];
const TIPPED = [
  ".oo........",
  "o..o.......",
  "o..olo.....",
  "o.ottlloo..",
  ".oottttttoo",
  "...odddo.ol",
  "....ooo..oo"];
/** Where a hand is from the middle of its holder, in pixels out and up: low at the side, and out to pour. Every kind's
 *  shoulder is within an arm's length of both. */
const LOW = [5, 5] as const, OUT = [6, 9] as const;
/** The end of the spout from the hand: so far along, and up when level or (down) when tipped. */
const SPOUT = 10, UP_LEVEL = 1, UP_TIPPED = -3;

/** A can held at (column, row) from its holder's middle and feet, pointing q (1 right, -1 left), and the arm to it if it
 *  is held. */
function can(s: Solids, shoulder: [number, number, number], q: number, tipped: boolean, column: number, row: number, deep: number, held = true): Dot[] {
  const art = tipped ? TIPPED : LEVEL, rows = q > 0 ? art : art.map((r) => [...r].reverse().join(""));
  const [sx, sy, sz] = shoulder, hx = (column + .5) / 10, hz = (row + .5) / 10 / C45 - sy;
  for (let i = 0; held && i <= 10; i++) s.ball("black", sx + (hx - sx) * i / 10, sy, sz + (hz - sz) * i / 10, .075);
  return stamp(rows, TIN, q > 0 ? column : column - art[0].length + 1, row + 3, sy + deep);
}

/** A falling drop, two pixels of blue with a glint. */
const drop = (c: number, r: number, y: number): Dot[] => [px(c, r, "#7bb4e0", y), px(c + 1, r, "#3d6db5", y), px(c, r + 1, "#faf3e0", y)];

/** How far onto its toes each is, in units, to pour. */
const toes = (side: 0 | 1, k: number) => .14 * pouring(side, k) + (side ? 0 : .28 * bump(k, 340, 352, 380, 390));

/** A flower's water, drawn with the flower: an arc from the spout into its heart, and what flies off. */
function splash(side: 0 | 1, k: number): Dot[] {
  const q = side ? 1 : -1, dots: Dot[] = [];
  // The spout's end, as it is when tipped, from the building's middle.
  const from: Spot = [q * (Math.round(SPOT[0] * 10) + OUT[0] + SPOUT), OUT[1] + UP_TIPPED + 1];
  const column = q * FLOWER, row = 6 + perk(side, k), base = -10;
  for (const [a, b] of POURS[side]) for (let start = a; start < b; start += 3) {
    const t = (k - start) / 11;
    if (t >= 0 && t < 1) dots.push(...drop(Math.round(from[0] + (column - from[0]) * t) - q * FLOWER, Math.round(from[1] + (row - from[1]) * t + 18 * t * (1 - t)) - base, -1));
    else if (t >= 1 && t < 1.5) for (const [u, v, colour] of [[-3, 1, "#7bb4e0"], [-4, 2, "#faf3e0"], [3, 1, "#7bb4e0"], [4, 2, "#faf3e0"], [0, 3, "#faf3e0"]] as const) dots.push(px(u, row + v - base, colour, -1));
  }
  return dots;
}

// ---- Heads, and what goes on them ----

const headTop = (s: Solids, p: Body) => Math.round((Math.max(...s.list.map((q) => q.hi[2])) + (p.pose.hop ?? 0)) * C45 * 10);

/** The left one's thought: dots rising one by one, and then a drop. */
function thought(k: number, top: number): Dot[] {
  const out: Dot[] = [];
  if (k >= 250) out.push(...stamp(["oo", "oo"], { o: "#4d2b73" }, -5, top + 3, -1));
  if (k >= 256) out.push(...stamp([".oo.", "owwo", "owwo", ".oo."], { o: "#4d2b73", w: "#faf3e0" }, -8, top + 8, -1));
  if (k >= 262) out.push(...stamp([
    "..ooooooo..",
    ".owwwwwwwo.",
    "owwwwbwwwwo",
    "owwwwbwwwwo",
    "owwwbbbwwwo",
    "owwbbbbbwwo",
    "owwbwbbbwwo",
    "owwbbbbbwwo",
    ".owwbbbwwo.",
    "..ooooooo.."], { o: "#4d2b73", w: "#faf3e0", b: "#3d6db5" }, -14, top + 19, -1));
  return out;
}

// ---- The left one ----

const leftHolds = (k: number): Hold => (s, p, hands) => {
  const dots: Dot[] = [];
  if (k >= 244 && k < 276) {
    // The can set down behind, a hand to the chin.
    dots.push(...can(s, hands[0], -1, false, -5, 3, .3, false), ...thought(k, headTop(s, p)));
    return dots;
  }
  if (k >= 394 && k < 440) {
    dots.push(...clasp(s, hands[0], k, SHAKE * -10), ...can(s, hands[0], -1, false, -5, 3, .3, false));
    return dots;
  }
  const q = k >= 276 && k < 438 ? 1 : -1;
  // Held low at its side; out to pour; carried level and careful. Before the handshake it goes round behind.
  const up = bump(k, 30, 42, 66, 76) + bump(k, 114, 126, 150, 162), carry = bump(k, 274, 282, 390, 394), over = bump(k, 334, 348, 380, 388);
  const lift = Math.min(1, Math.max(up, over)), away = ease(k, 386, 394);
  let column = q * (LOW[0] + (OUT[0] - LOW[0]) * Math.max(lift, carry)), row = LOW[1] + (OUT[1] - LOW[1]) * lift + 2 * carry * (1 - lift);
  column += away * (-5 - column); row += away * (3 - row);
  const tipped = pouring(0, k) > .7 || within(k, [[352, 378]]);
  dots.push(...can(s, hands[0], away > .5 ? -1 : q, tipped, Math.round(column), Math.round(row), -.1));
  return dots;
};

function leftPose(k: number): Pose {
  const [x, y] = leftAt(k);
  const walking = within(k, [[2, 28], [278, 330], [440, 486]]);
  let face: Face = 3;
  if (within(k, [[2, 26]])) face = 2;
  if (within(k, [[188, 244], [276, 440]])) face = 1;
  if (within(k, [[244, 276]])) face = 0;
  if (within(k, [[488, 490]])) face = 0;
  const pose: Pose = {
    hop: toes(0, k), face, dx: x + HOME[0], dy: y - HOME[1], hold: leftHolds(k),
    step: walking ? Math.floor(k / 5) % 4 : undefined,
    arms: [[face === 1 ? -1 : 1, 0, 0, 0], [face === 1 ? 1 : -1, 0, 0, 0]],
    blink: within(k, [[20, 22], [100, 102], [168, 170], [226, 229], [266, 272], [296, 330], [384, 392], [496, 498]]),
  };
  // Chin in hand.
  if (within(k, [[244, 276]])) {
    pose.arms = [[1, -.3, .2, .22], [-1, 0, 0, 0]];
    pose.lean = -.06 * bump(k, 244, 252, 266, 272);
    pose.hop = k >= 268 && k < 276 ? .12 * Math.sin(Math.PI * (k - 268) / 8) : 0;
  }
  // The handshake.
  if (k >= 394 && k < 440) pose.lean = .02 * Math.sin((k - 394) / 3);
  return pose;
}

// ---- The friend ----

/** Their hand out to the middle between them, and the two hands held there, going up and down. */
const MIDDLE = (SHAKE + SPOT[0]) / 2;
function clasp(s: Solids, shoulder: [number, number, number], k: number, x0: number): Dot[] {
  const pump = k >= 398 && k < 430 ? [0, 1, 2, 1, 0, -1, -2, -1][Math.floor((k - 398) / 2) % 8] : 0;
  const c = Math.round(MIDDLE * 10) - Math.round(x0), r = 7 + pump;
  const [sx, sy, sz] = shoulder, reach = ease(k, 393, 399) - ease(k, 432, 438);
  const hx = sx + (c / 10 - sx) * reach, hz = sz + (r / 10 / C45 - sy - sz) * reach;
  for (let i = 0; i <= 10; i++) s.ball("black", sx + (hx - sx) * i / 10, sy - .05, sz + (hz - sz) * i / 10, .075);
  s.ball("black", hx, sy - .05, hz, .14);
  if (reach < .9) return [];
  // The two hands, and little strokes above and below them while they shake.
  const dots = [px(c - 1, r, "#8d7165", -1), px(c, r, "#8d7165", -1)], still = r - pump;
  if (k >= 398 && k < 430) for (const [u, v] of [[-2, 4], [1, 4], [-2, -4], [1, -4]] as const) dots.push(px(c + u, still + v, "#faf3e0", -1), px(c + u + (u < 0 ? -1 : 1), still + v + (v < 0 ? -1 : 1), "#faf3e0", -1));
  return dots;
}

const LANDS = 368;
const rightHolds = (k: number): Hold => (s, p, hands) => {
  const top = headTop(s, p), dots: Dot[] = [];
  // The last drop: it swells at the spout, is flicked up, and comes down on their head.
  const spout = Math.round(NEAR * 10) + OUT[0] + SPOUT - Math.round(SPOT[0] * 10), from = OUT[1] + 2 + UP_TIPPED;
  if (k >= 354 && k < LANDS) {
    const t = k < 358 ? 0 : (k - 358) / (LANDS - 358), high = Math.max(from, top) + 5;
    const c = Math.round(spout * (1 - t)), r = Math.round((1 - t) * (1 - t) * from + 2 * t * (1 - t) * (2 * high - (from + top) / 2) + t * t * (top + 1));
    dots.push(...stamp([".oo.", ".ow.", "obwo", "obbo", ".oo."].slice(k < 356 ? 2 : 0), { o: "#1e3986", b: "#5b86c2", w: "#faf3e0" }, c - 1, k < 356 ? r + 1 : r + 3, -1));
  }
  // Splat, and it sits on their head like a little cap until they have shaken hands.
  if (k >= LANDS && k < LANDS + 10) {
    const f = Math.floor((k - LANDS) / 3);
    for (const q of [-1, 1]) dots.push(px(q * (4 + f), top + 2 - f, "#faf3e0", -1), px(q * (3 + f), top + 3 - f, "#7bb4e0", -1), px(q * (6 + f), top - f, "#5b86c2", -1));
  }
  if (k >= LANDS && k < 440) dots.push(...stamp([".bwbb.", "bbbbbb", "b....b"], { b: "#5b86c2", w: "#faf3e0" }, -3, top + 1, -1));
  // Two drips, one and then the other.
  for (const [start, q] of [[404, -1], [420, 1]] as const) {
    const t = (k - start) / 14;
    if (t >= 0 && t < 1) dots.push(...drop(q * 5 - (q < 0 ? 1 : 0), Math.round((top - 1) * (1 - t * t)), -1));
    else if (t >= 1 && t < 1.4) dots.push(px(q * 4, 0, "#7bb4e0", -1), px(q * 7, 0, "#7bb4e0", -1), px(q * 5, 1, "#faf3e0", -1));
  }
  // Their own can waits behind them while they are dripped on and shake.
  if (k >= 340 && k < 440) {
    if (k >= 394) dots.push(...clasp(s, hands[0], k, SPOT[0] * 10));
    dots.push(...can(s, hands[0], 1, false, 5, 3, .3, false));
    return dots;
  }
  const up = bump(k, 72, 84, 108, 118) + bump(k, 114, 126, 150, 162) + bump(k, 166, 178, 202, 214);
  const q = within(k, [[214, 394]]) ? -1 : 1, h = Math.min(1, up);
  dots.push(...can(s, hands[0], q, pouring(1, k) > .7, Math.round(q * (LOW[0] + (OUT[0] - LOW[0]) * h)), Math.round(LOW[1] + (OUT[1] - LOW[1]) * h), -.1));
  return dots;
};

function rightPose(k: number): Pose {
  const [x, y] = rightAt(k);
  const walking = within(k, [[2, 28], [446, 470]]);
  let face: Face = 1;
  if (within(k, [[2, 26]])) face = 2;
  if (within(k, [[214, 440]])) face = 3;
  if (within(k, [[212, 214], [440, 442]])) face = 0;
  const flinch = bump(k, LANDS, LANDS + 3, LANDS + 6, LANDS + 14);
  return {
    face, dx: x - HOME[0], dy: y - HOME[1], hold: rightHolds(k), hop: toes(1, k),
    // Down they sit, head bowed, to be given it.
    sit: k >= 342 && k < 388,
    step: walking ? Math.floor(k / 5) % 4 : undefined,
    lean: .05 * flinch + (k >= 394 && k < 440 ? -.02 * Math.sin((k - 394) / 3) : 0),
    arms: [[face === 1 ? -1 : 1, 0, 0, 0], [face === 1 ? 1 : -1, 0, 0, 0]],
    // Happy with that extra splash, eyes shut; then caught.
    blink: within(k, [[40, 42], [182, 208], [234, 237], [320, 322], [LANDS, LANDS + 18], [486, 488]]),
  };
}

// ---- The flowers, perking up ----

/** The head of a flower of flowers.png, its top row first, the same on both pots; its sixth letter is the middle column. */
const HEAD = [
  "....aa.......",
  "...bcca......",
  "dddcccefda...",
  "bccccccegcca.",
  "dcccccceegccef",
  "dccceeeegcccef",
  "acceeggbeceegf",
  "deegghhhieegbf",
  "dccchhhhijccef",
  "acceihhiigcegf",
  ".aeegiijgeegf.",
  "..fbbceegbbf..",
].map((row, i) => (i < 4 || i > 9 ? "." + row : "." + row).padEnd(15, "."));
const PETALS = { a: "#7c2938", b: "#8b5846", c: "#f4964c", d: "#724f40", e: "#d57c47", f: "#4e2c2f", g: "#a57c5f", h: "#f9cc69", i: "#e3b347", j: "#c39d63" };

function flower(side: 0 | 1, k: number): Dot[] {
  const up = perk(side, k);
  if (!up) return splash(side, k);
  // The stand's own row 0 is the building's row -10. Column -7 of it is the head's left edge less one.
  const base = 10, dots: Dot[] = [];
  // What the head has left below it: a longer stem, and the leaves reaching after it.
  for (let r = 0; r < up; r++) dots.push(
    ...stamp(r === 0 ? [".kllsllk."] : [".klssk."], { k: "#2d514a", l: "#72a759", s: "#54924f" }, r === 0 ? -4 : -3, base + r));
  dots.push(...stamp(HEAD, PETALS, -7, base + TOP + up));
  // A glint as it lifts.
  for (const [a] of POURS[side]) if (k >= a + 14 && k < a + 28) dots.push(px(-4, base + TOP + up + 2, "#faf3e0"), px(-5, base + TOP + up + 1, "#ffeea2"), px(-3, base + TOP + up + 1, "#ffeea2"), px(-4, base + TOP + up, "#ffeea2"), px(-4, base + TOP + up + 1, "#faf3e0"));
  return [...dots, ...splash(side, k)];
}

export default {
  loop: LOOP,
  when: ["morning", "evening"],
  seats: [{ x: -HOME[0], y: 0, face: 3 }, { x: HOME[0], y: 0, face: 1 }],
  least: 2,
  pose: (seat, k) => (seat === 0 ? leftPose(mod(k, LOOP)) : rightPose(mod(k, LOOP))),
  // Just behind the pots' own depth, so that the caterpillar stays in front of its flower.
  stand: ([0, 1] as const).map((side) => ({ x: (side ? 1 : -1) * FLOWER / 10, y: -.06, draw: (_s: Solids, k: number) => flower(side, mod(k, LOOP)) })),
} satisfies Act;
