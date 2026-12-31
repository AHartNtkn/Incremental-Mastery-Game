/** Snap and stir, at the cocoa baths lend.2: the recipe wants three quarters of a square and there is only one. A shake of
 *  the head, a chop, and the whole square falls into four: five quarters in a row. Three go plop, plop, plop into the giant
 *  mug, where a friend on a crate stirs with a spoon taller than they are, and the two left over are a snack each.
 *
 *  Pictures on the ground and in the air are placed by (column, row up) from the building's (0, 0, 0) on screen. */
import { MATERIALS, type Dot, type Solids } from "../../../../../src/life/draw";
import type { Act, Arm, Body, Face, Pose } from "../../../../../src/life/figure";
import { mod, span, swing } from "../../../../../src/life/motion";
import { C45, line, px, round, spot, stamp, type Spot } from "../../../../../src/life/pixels";

const LOOP = 420;
const mix = (a: number, b: number, t: number) => a + (b - a) * t;
const ease = (k: number, a: number, b: number) => swing(span(k, a, b));
const between = (k: number, a: number, b: number) => k >= a && k < b;

/** building.json: where seat 0 stands (on the wafer floor, so .4 up). */
const AT = { x: -1.5, y: -1.3, z: .4 };
/** The crate the friend stirs from, left of the mug and its handle, from seat 0; and how high it is. */
const BOX = { x: -4.1, y: .5, high: 2.2 };
/** The friend's own place, on the floor in front of the crate. */
const HOME = { x: -4.1, y: -.5 };
/** Where the friend comes for their snack. */
const SNACK = { x: -1.55, y: .05 };

// The frames at which things happen.
const THINK = 24, SHAKE = 66, CHOP = 124, TOSS = [164, 194, 224], FLY = 20, DOWN = 266, GIVE = 310, EAT = 326, FULL = 374, NEW = 384;
/** When each tossed quarter goes in. */
const PLOPS = TOSS.map((t) => t + FLY);

// ---- the chocolate ----

const CHOC = { k: "#30151b", l: "#b09078", m: "#8b5846", d: "#5e3b32" };
/** A quarter of a square: bevelled, eight pixels each way. Four of them side by side are the whole square. */
const QUARTER = ["kkkkkkkk", "klllllmk", "klmmmmdk", "klmmmmdk", "klmmmmdk", "klmmmmdk", "kmdddddk", "kkkkkkkk"];
const quarter = (c: number, r: number, cut = -99): Dot[] => stamp(QUARTER.slice(0, Math.max(0, r - cut + 1)), CHOC, c, r);
/** The five places in the row, by their left columns, and their top row. */
const SLOTS = [-25, -15, -5, 5, 15], ROW = -13;
/** The whole square, its quarters in the order they fly to the first four places. */
const WHOLE: Spot[] = [[-25, -9], [-25, -17], [-17, -9], [-17, -17]];
const LONE: Spot = [SLOTS[4], ROW];
/** Where a tossed one leaves the hand, and where it goes into the cocoa. */
const HAND: Spot = [-24, 6], MUG: Spot[] = [[-38, 14], [-35, 12], [-39, 11]];

const arc = (a: Spot, b: Spot, t: number, high: number): Spot => [round(mix(a[0], b[0], t)), round(mix(a[1], b[1], t) + 4 * high * t * (1 - t))];

/** The board the pieces lie on: cream, with the blue band of the mugs round it. */
function board(): Dot[] {
  const m: Dot[] = [], L = -28, R = 25, T = -6, B = -26;
  for (let r = T; r >= B; r--) for (let c = L; c <= R; c++) {
    const x = Math.min(c - L, R - c), y = Math.min(T - r, r - B);
    if (x + y < 2) continue;
    m.push(px(c, r, r === B ? "#4d2b73" : x === 0 || y === 0 || x + y === 2 ? "#461c7a" : x === 1 || y === 1 ? "#5b86c2" : "#faf3e0"));
  }
  return m;
}

/** A burst of short strokes round the square as it breaks. */
function snap(k: number): Dot[] {
  if (!between(k, CHOP, CHOP + 12)) return [];
  const out = k < CHOP + 4 ? 0 : k < CHOP + 8 ? 2 : 4, m: Dot[] = [];
  for (const [dx, dy] of [[-1, 0], [1, 0], [-.75, .75], [.75, .75], [-.75, -.75], [.75, -.75], [0, 1]]) {
    for (let i = 0; i < 4; i++) m.push(px(round(-17 + dx * (10 + out + i)), round(-17 + dy * (10 + out + i)), i < 2 ? "#f4964c" : "#d9483f"));
  }
  return m;
}

/** The five quarters, wherever each is while it is on the board. */
function lying(k: number): Dot[] {
  const m: Dot[] = [];
  if (k >= NEW) {
    // A new square and one odd quarter are set down for next time.
    const a = ease(k, NEW, NEW + 14), b = ease(k, NEW + 16, NEW + 30);
    for (const [c, r] of WHOLE) m.push(...quarter(c, r + round(14 * (1 - a))));
    if (k >= NEW + 16) m.push(...quarter(LONE[0], LONE[1] + round(14 * (1 - b))));
    return m;
  }
  const t = ease(k, CHOP, CHOP + 14);
  WHOLE.forEach((from, i) => {
    if (i < 3 && k >= TOSS[i]) return;
    if (i === 3 && k >= GIVE) return;
    const at = t > 0 ? arc(from, [SLOTS[i], ROW], t, 3) : from;
    m.push(...quarter(...at));
  });
  if (k < GIVE) m.push(...quarter(LONE[0], LONE[1] + (between(k, 50, 62) ? round(3 * Math.sin(Math.PI * span(k, 50, 62))) : 0)));
  return m;
}

// ---- in the air, and in the cocoa ----

function flying(k: number): Dot[] {
  const m: Dot[] = [];
  TOSS.forEach((from, i) => {
    const to = MUG[i];
    if (between(k, from, from + 8)) m.push(...quarter(...arc([SLOTS[i], ROW], HAND, ease(k, from, from + 8), 2)));
    else if (between(k, from + 8, from + FLY)) m.push(...quarter(...arc(HAND, to, span(k, from + 8, from + FLY), 13)));
    else if (between(k, from + FLY, from + FLY + 6)) {
      // Into the cocoa: what is under it is hidden.
      const sink = round(8 * span(k, from + FLY, from + FLY + 6));
      m.push(...quarter(to[0], to[1] - sink, to[1] - 5));
    }
    const s = span(k, from + FLY, from + FLY + 16);
    if (s > 0 && s < 1) {
      const [c, r] = [to[0] + 4, to[1] - 5];
      for (const [dx, up] of [[-9, 8], [-5, 13], [1, 15], [6, 11], [10, 7]]) {
        const x = round(c + dx * s), y = round(r + 4 * up * s * (1 - s));
        m.push(px(x, y, "#8b5846"), px(x + 1, y, "#8b5846"), px(x, y + 1, "#faf3e0"), px(x + 1, y + 1, "#c39d63"));
      }
      const w = round(4 + 8 * s);
      for (let x = -w; x <= w; x++) { const y = round(2.5 * Math.sqrt(1 - (x / w) ** 2)); m.push(px(c + x, r - y, "#e9dabc"), px(c + x, r + y, "#c39d63")); }
    }
  });
  // The two snacks: one across to the friend, one up to the chopper's own mouth.
  if (between(k, GIVE, EAT)) {
    m.push(...quarter(...arc([SLOTS[3], ROW], [-27, -1], ease(k, GIVE, EAT - 2), 9)));
    m.push(...quarter(...arc(LONE, [-17, 0], ease(k, GIVE, EAT - 2), 8)));
  }
  return m;
}

// ---- what is in their heads ----

/** A thought over seat 0: a square with one quarter missing. It fills up as the three go in. */
function thought(k: number): Dot[] {
  const wish = between(k, THINK, 100), count = between(k, 150, DOWN);
  if (!wish && !count) return [];
  const from = wish ? THINK : 150, to = wish ? 100 : DOWN;
  const m: Dot[] = [], CX = -13, CY = 31;
  const puff = (c: number, r: number, rx: number, ry: number, colour: string, grow = 0) => {
    for (let y = -ry - grow; y <= ry + grow; y++) for (let x = -rx - grow; x <= rx + grow; x++) if ((x / (rx + grow + .4)) ** 2 + (y / (ry + grow + .4)) ** 2 <= 1) m.push(px(c + x, r + y, colour));
  };
  const trail = k >= from + 3, cloud = k >= from + 6 && k < to - 4;
  const small: [number, number, number][] = [[CX - 1, 14, 1], [CX + 1, 18, 2]];
  for (const [c, r, n] of small.slice(0, trail ? 2 : 1)) { puff(c, r, n, n, "#4d2b73", 1); puff(c, r, n, n, "#faf3e0"); }
  if (!cloud) return m;
  const puffs: [number, number, number, number][] = [[0, 0, 14, 10], [-10, 2, 6, 6], [10, 2, 6, 6], [-10, -3, 6, 6], [10, -3, 6, 6], [0, 6, 8, 6], [0, -5, 10, 6]];
  for (const [dx, dy, rx, ry] of puffs) puff(CX + dx, CY + dy, rx, ry, "#4d2b73", 1);
  for (const [dx, dy, rx, ry] of puffs) puff(CX + dx, CY + dy, rx, ry, "#faf3e0");
  // Top left, bottom left, top right: the three wanted. Bottom right stays empty.
  const places: Spot[] = [[CX - 8, CY + 8], [CX - 8, CY], [CX, CY + 8]];
  places.forEach(([c, r], i) => {
    if (wish || k >= PLOPS[i]) m.push(...quarter(c, r));
    else m.push(...stamp(QUARTER, { k: "#c39d63", l: "#e9dabc", m: "#e9dabc", d: "#e9dabc" }, c, r));
  });
  return m;
}

// ---- the spoon ----

/** Where its bowl is, under the cocoa. */
function bowl(k: number): Spot {
  const stir = between(k, 20, DOWN), a = stir ? (k - 20) / 36 * 2 * Math.PI : 0;
  return [-40 + round(3 * Math.sin(a)), 9 + round(1.5 * (1 - Math.cos(a)))];
}
/** A wooden spoon from its bowl `a` toward `b`, thirty-two pixels long, the handle three wide with a knob on its end. */
function spoon(a: Spot, b: Spot): Dot[] {
  const dx = b[0] - a[0], dr = b[1] - a[1], l = Math.hypot(dx, dr) || 1, top: Spot = [a[0] + round(dx / l * 32), a[1] + round(dr / l * 32)];
  const along = line(a, top), m: Dot[] = [];
  for (const [c, r] of along) m.push(px(c - 1, r - 1, "#4e2c2f"), px(c + 1, r + 1, "#4e2c2f"));
  for (const [c, r] of along) m.push(px(c, r, "#e4bd83"), px(c - 1, r, "#c39d63"));
  m.push(...stamp([".kk.", "keek", "kedk", ".kk."], { k: "#4e2c2f", e: "#e4bd83", d: "#a57c5f" }, top[0] - 2, top[1] + 2));
  // The ring it makes in the cocoa.
  for (let x = -4; x <= 4; x++) m.push(px(a[0] + x, a[1] - (Math.abs(x) < 3 ? 1 : 0), Math.abs(x) < 2 ? "#5e3b32" : "#e9dabc"));
  return m;
}
/** Seat 1 has the spoon between these frames. */
const HOLDS = [16, DOWN];
/** Left standing in the mug, leaning toward the crate. */
const standing = (k: number): Dot[] => (between(k, HOLDS[0], HOLDS[1]) ? [] : spoon(bowl(k), [-51, 30]));

// ---- the residents ----

/** Full cheeks, chewing: two round ones bulging out either side of the mouth, rimmed so that they show on any colour. */
const cheeks = (k: number) => (s: Solids, p: Body): Dot[] => {
  // The front of the body, not of the arms.
  const body = s.list.filter((q) => q.hi[2] > .7 && q.colour !== MATERIALS.black), front = -Math.min(...body.map((q) => q.lo[1]));
  // A kind that draws its own eyes has no eye line: they are about half a unit under its top.
  const eyes = p.eyeline ?? Math.max(...body.map((q) => q.hi[2])) - .55;
  const chew = Math.floor(k / 6) % 2, z = eyes - .28, m: Dot[] = [];
  for (const q of [-1, 1]) {
    const big = (q < 0) === (chew === 0);
    const rows = big ? [".oo.", "owpo", "oppo", ".oo."] : ["....", ".oo.", "owpo", ".oo."];
    rows.forEach((row, j) => [...row].forEach((ch, i) => {
      if (ch !== ".") m.push([((q < 0 ? -5 : 1) + i + .5) / 10, -front, z + (1 - j) / (10 * C45), ch === "w" ? "#faf3e0" : ch === "o" ? "#9e3443" : "#eeada4"]);
    }));
  }
  return m;
};

const arms = (out: number, forward: number, up: number): Arm[] => [[-1, out, forward, up], [1, out, forward, up]];
const HIGH = arms(.22, .05, .45), LOW = arms(.05, .4, -.2);

/** Seat 0: the one who thinks, chops and tosses. */
function chef(k: number): Pose {
  const p: Pose = { blink: k % 67 < 3 };
  if (k < THINK - 4) return { ...p, face: 3 };
  if (k < 48) return { ...p, face: 0, arms: [[1, .05, .15, .25]], lean: -.03 };
  if (k < SHAKE) return { ...p, face: 0, lean: .09, arms: [[1, .28, .25, -.25]] };   // a look at the one they have
  if (k < 96) {
    // No. One is not enough.
    const n = Math.floor((k - SHAKE) / 5) % 4, face: Face = n === 0 ? 3 : n === 2 ? 1 : 0;
    return { ...p, face, blink: true, lean: n === 0 ? -.06 : n === 2 ? .06 : 0, arms: arms(.42, .05, .05) };
  }
  if (k < 104) return { ...p, face: 0, blink: k < 100 };
  if (k < 110) return { ...p, face: 0, hop: .3 * Math.sin(Math.PI * span(k, 104, 110)), arms: [[1, .1, .05, .48]] };
  if (k < CHOP - 3) return { ...p, face: 0, arms: HIGH, lean: -.05 * ease(k, 110, 120) };
  if (k < CHOP + 8) return { ...p, face: 0, arms: arms(.02, .45, -.35), lean: .04, sit: false, blink: true, hop: 0 };
  if (k < 156) return { ...p, face: 0, arms: arms(.3, .02, -.22), hop: between(k, 140, 148) ? .2 * Math.sin(Math.PI * span(k, 140, 148)) : 0 };
  for (const from of TOSS) {
    if (between(k, from - 6, from + 2)) return { ...p, face: 0, arms: LOW, lean: -.05 };
    if (between(k, from + 2, from + 9)) return { ...p, face: 3, arms: arms(.08, .35, -.05), lean: .05 };
    if (between(k, from + 9, from + FLY + 4)) return { ...p, face: 3, arms: arms(.05, .35, .35), lean: -.07 };
  }
  if (k < DOWN) return { ...p, face: 3 };
  if (k < GIVE - 6) return { ...p, face: 0, arms: between(k, 270, 286) ? arms(.3, .1, .3) : [] };
  if (k < GIVE + 4) return { ...p, face: 0, arms: LOW, lean: -.06 };
  if (k < EAT) return { ...p, face: 0, arms: arms(.02, .35, .05) };
  if (k < FULL) return { face: 0, blink: k % 24 < 14, lean: .05 * Math.sin((k - EAT) / 6), arms: [[-1, .05, .25, -.2], [1, .05, .25, -.2]], hold: cheeks(k) };
  if (k < NEW - 2) return { ...p, face: 0 };
  if (k < NEW + 32) return { ...p, face: 0, arms: LOW, lean: k < NEW + 16 ? -.04 : .06 };
  return { ...p, face: k < NEW + 34 ? 0 : 3 };
}

/** Seat 1: up on the crate, stirring. */
function friend(k: number): Pose {
  const p: Pose = { blink: (k + 30) % 53 < 3 };
  const up = { dx: BOX.x - HOME.x, dy: BOX.y - HOME.y, hop: BOX.high };
  const floor = (at: { x: number; y: number }) => ({ dx: at.x - HOME.x, dy: at.y - HOME.y });
  if (k < 16) {
    const t = span(k, 2, 16);
    if (t <= 0) return { ...p, face: 1 };
    return { ...p, face: 1, dy: up.dy * ease(k, 2, 16), hop: BOX.high * swing(Math.min(1, t)) + .35 * Math.sin(Math.PI * Math.min(1, t)), arms: arms(.2, .2, .2) };
  }
  if (k < DOWN) {
    const at = bowl(k), plopped = PLOPS.some((t) => between(k, t, t + 10));
    const a = (k - 20) / 36 * 2 * Math.PI, sway = between(k, 20, DOWN) ? .05 * Math.sin(a) : 0;
    const jump = plopped ? .12 * Math.sin(Math.PI * mod(k - PLOPS[0], 30) / 10) : 0;
    return {
      ...up, face: 1, lean: sway, hop: BOX.high + jump, blink: p.blink || plopped, arms: [[1, .02, .35, .42], [-1, .02, .4, .25]],
      // From the bowl, in the mug, up through their hands.
      hold: (_s, body, hands) => {
        const h = body.pose.hop ?? 0, ox = (AT.x + BOX.x) * 10, oy = (AT.y + BOX.y + AT.z + h) * C45 * 10;
        const a0: Spot = [at[0] - round(ox), at[1] - round(oy)], grip = spot(hands[0]);
        // The dots go up with the hop, which is in `oy` already.
        return spoon(a0, [grip[0], Math.max(grip[1], a0[1] + 10)]);
      },
    };
  }
  if (k < DOWN + 16) {
    const t = ease(k, DOWN + 2, DOWN + 16);
    return { ...p, face: 0, dy: up.dy * (1 - t), dx: 0, hop: BOX.high * (1 - t) + .4 * Math.sin(Math.PI * t), arms: arms(.3, .05, .3) };
  }
  const go = DOWN + 16;
  if (k < go + 24) {
    const t = span(k, go, go + 24);
    return { ...p, face: 1, dx: (SNACK.x - HOME.x) * t, dy: (SNACK.y - HOME.y) * t, step: Math.floor(k / 3) % 4 };
  }
  if (k < GIVE) return { ...floor(SNACK), ...p, face: 1 };
  if (k < EAT) return { ...floor(SNACK), ...p, face: 1, arms: arms(.05, .4, .15) };
  if (k < FULL) return { ...floor(SNACK), face: 0, blink: (k + 12) % 24 < 14, lean: -.05 * Math.sin((k - EAT) / 6), arms: [[-1, .05, .25, -.2], [1, .05, .25, -.2]], hold: cheeks(k + 6) };
  if (k < FULL + 30) {
    const t = span(k, FULL, FULL + 30);
    return { ...p, face: 3, dx: (SNACK.x - HOME.x) * (1 - t), dy: (SNACK.y - HOME.y) * (1 - t), step: Math.floor(k / 3) % 4 };
  }
  return { ...p, face: 1 };
}

// ---- the things ----

/** Two crates, one on the other. */
function crate(s: Solids): Dot[] {
  const half = BOX.high / 2;
  for (const [z, x] of [[0, -.05], [half, .05]]) {
    s.box("wood", x, -.35, z, 1.15, .75, half);
    for (const up of [0, half - .14]) s.box("lightwood", x, -.39, z + up, 1.2, .1, .14);
    for (const side of [-.5, .5]) s.box("lightwood", x + side, -.39, z, .14, .1, half);
  }
  return [];
}

/** The jug of milk, by the crates. */
const JUG = [
  "..kkkkk....",
  ".kwwwwwkk..",
  "..kwwwgkkk.",
  "..kwwwgk.gk",
  ".kwwwwwgkgk",
  ".kbbbbbngk.",
  ".kbbbbbnk..",
  ".kwwwwwgk..",
  "..kkkkkk...",
];
const jug = (): Dot[] => stamp(JUG, { k: "#4d2b73", w: "#faf3e0", g: "#c8c1c8", b: "#5596c4", n: "#3d6db5" }, -66, -2);

/** A stand whose dots are placed by columns and rows from the building's (0, 0, 0), sorted as if at the building's y. */
function placed(y: number, column: number, row: number, dots: (k: number) => Dot[]) {
  const n = round((y - AT.y - AT.z) * C45 * 10) + round((AT.y + AT.z) * C45 * 10) + row;
  // The stand's own point is on the pixel (column, n).
  const sy = n / (10 * C45) - AT.y - AT.z;
  return { x: column / 10 - AT.x, y: sy, draw: (_s: Solids, k: number) => dots(k).map(([a, b, c, d]): Dot => [a - column / 10, b, c - n / (10 * C45), d]) };
}

export default {
  loop: LOOP,
  when: ["morning", "lunch"],
  seats: [{ x: 0, y: 0, face: 3 }, { x: HOME.x, y: HOME.y, face: 1 }],
  least: 2,
  pose: (seat, k) => (seat === 0 ? chef(k) : friend(k)),
  stand: [
    { x: BOX.x, y: BOX.y + .03, draw: crate },
    placed(-1.95, -61, 0, jug),
    // The board and what lies on it: in front of everyone.
    placed(-2.6, 0, 0, board),
    placed(-2.65, 0, 0, (k) => [...lying(k), ...snap(k)]),
    placed(-1.9, -44, 0, standing),
    placed(-3.2, -20, 0, flying),
    placed(-3.3, -13, 10, thought),
  ],
} satisfies Act;
