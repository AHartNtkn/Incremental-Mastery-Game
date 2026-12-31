/** Watering the flower shop's long bed. Two come from the glasshouse with little cans and work in from the two ends,
 *  three drips a flower, one, two, three, and each flower stands a pixel taller with a shine. At the last one the second
 *  watches a butterfly and gives it the whole canful. It droops in a puddle with a tiny fed-up face. They gasp, kneel,
 *  dab it, hold an umbrella over it and bow. It shakes itself like a dog, all over them, and stands up tallest of all.
 *
 *  Everything is placed in the building's pixels: a column from the middle of its front, and a row up from the ground
 *  there. The blooms are copied from border.png and drawn again, higher. */
import type { Dot, Solids, V3 } from "../../../../../src/life/draw";
import type { Act, Body, Face, Hold, Pose } from "../../../../../src/life/figure";
import { mod, span, swing } from "../../../../../src/life/motion";
import { C45, line, px, stamp } from "../../../../../src/life/pixels";

const LOOP = 540;
const ease = (k: number, a: number, b: number) => swing(span(k, a, b));
const bump = (k: number, a: number, b: number, c: number, d: number) => ease(k, a, b) - ease(k, c, d);
const within = (k: number, a: number, b: number) => k >= a && k < b;
/** A path through [frame, value] points, easing from each to the next. */
const path = (k: number, points: [number, number][]) => {
  let v = points[0][1];
  for (let i = 1; i < points.length; i++) if (k > points[i - 1][0]) v += (points[i][1] - v) * ease(k, points[i - 1][0], points[i][0]);
  return v;
};

// ---- The bed ----

/** The blooms as border.png has them, rows 1 down to -2 (the leaves between left out), and the column of each's left. */
const PINK = { j: "#eeada4", k: "#d89898", e: "#8b7cac", q: "#b47a8f", b: "#83364f", d: "#b09078" };
const WHITE = { l: "#faf3e0", r: "#e6e3e3", u: "#b4abc2", B: "#c8c1c8", i: "#745f99", e: "#8b7cac", s: "#5e448b", d: "#b09078" };
const GOLD = { o: "#f9cc69", p: "#e3b347", m: "#d57c47", x: "#c39d63", C: "#a57c5f", f: "#724f40" };
const BLOOMS: [number, string[], Record<string, string>][] = [
  [-10, ["bcd", "jjk", "jjq", "..q"].map((r) => r.replace("c", ".")), PINK],
  [-6, [".dd.", "elli", "arlr".replace("a", "e"), ".Bu."], WHITE],
  [-2, [".bb.", "mnop".replace("n", "o"), "uaoo".replace(/[ua]/g, "o"), ".Cm."], GOLD],
  [4, ["bbg".replace("g", "."), "jjq", "jkq", ".bq"], PINK],
  [8, [".ee.", "elrs", "arlr".replace("a", "e"), ".Bu."], WHITE],
  [12, [".fh.", "moop", "uaoo".replace(/[ua]/g, "o"), ".xm."], GOLD],
  [18, [".bb.", "jjt".replace("t", "k"), "jkq", ".bq"], PINK],
  [22, [".dd.", "elri", "arlr".replace("a", "e"), ".Bu."], WHITE],
  [26, [".ff.", "oopc".replace("c", "."), "aoop".replace("a", "o"), ".xm."], GOLD],
];
const middle = (j: number) => BLOOMS[j][0] + 1;
/** The one that gets the lot. */
const SOAKED = 4;
/** When each flower's watering starts: the left one does 0 to 3, the right one 8 down to 5, a flower at a time. */
const FIRST = 58, EACH = 44;
const starts = (j: number) => FIRST + EACH * (j < SOAKED ? j : 8 - j);
/** When a flower's three drips leave the can, from its start, and how long each is in the air. */
const DRIPS = [9, 20, 31], FALL = 8;

// ---- Where each is ----

/** The rows their feet are on: at work at the bed's front edge, and walking past. */
const WORK = -6;
/** From a resident's middle to where its water falls, in pixels. */
const REACH = 18;
/** Seats, in units from the middle, which is (0, -1.2) of the building. */
const MID = -1.2, HOME = [[-4, 0], [-2.45, -.12]] as const;
const AT = WORK / C45 / 10 - MID;

/** The columns each passes through: [frame, column]. */
function columns(seat: number): [number, number][] {
  const q = seat ? 1 : -1, flowers = seat ? [8, 7, 6, 5] : [0, 1, 2, 3];
  const out: [number, number][] = [[0, HOME[seat][0] * 10], [seat ? 8 : 16, HOME[seat][0] * 10], [FIRST, middle(flowers[0]) + q * REACH]];
  flowers.forEach((j, n) => { if (n) out.push([starts(j), middle(flowers[n - 1]) + q * REACH], [starts(j) + 9, middle(j) + q * REACH]); });
  const last = middle(flowers[3]) + q * REACH, near = middle(SOAKED) + q * 11;
  if (seat) out.push([234, last], [246, middle(SOAKED) + REACH], [358, middle(SOAKED) + REACH], [368, near]);
  else out.push([350, last], [368, near]);
  out.push([430, near], [438, near + q * 2], [484, near + q * 2], [528, HOME[seat][0] * 10]);
  return out;
}
const COLUMNS = [columns(0), columns(1)];
function place(seat: number, k: number): [number, number] {
  const [hx, hy] = HOME[seat], away = seat ? bump(k, 8, 20, 48, 58) : 0;
  const t = seat ? ease(k, 46, 58) - ease(k, 500, 528) : ease(k, 16, 56) - ease(k, 488, 528);
  // The right one passes in front of the bed, clear of the left one, and only then steps up to it.
  return [path(k, COLUMNS[seat]) / 10, hy + (AT - hy) * t - .45 * away - .4 * (seat ? bump(k, 484, 496, 512, 524) : 0)];
}
const walking = (seat: number, k: number) => Math.abs(path(k + 1, COLUMNS[seat]) - path(k - 1, COLUMNS[seat])) > .5;

// ---- Things in the hand ----

const TINS = [{ o: "#1e3986", t: "#5596c4", l: "#b0d3db", d: "#3d6db5" }, { o: "#6f0f32", t: "#e16052", l: "#eeada4", d: "#c34a48" }];
/** Spout to the right, the handle's back in the third row's first pixel: level, and tipped to pour. */
const LEVEL = [
  ".ooo......",
  "o...o.....",
  "olllllo.oo",
  "otttttooo.",
  "otttto....",
  ".oooo....."];
const TIPPED = [
  ".oo.......",
  "o..olo....",
  "o.ottlo...",
  "oottttttoo",
  ".ootddo.oo",
  "...ooo...."];
/** A can with its handle at (column, row) from its holder, spout toward q. */
const can = (seat: number, q: number, tipped: boolean, column: number, row: number, y: number): Dot[] => {
  const art = tipped ? TIPPED : LEVEL, rows = q > 0 ? art : art.map((r) => [...r].reverse().join(""));
  return stamp(rows, TINS[seat], q > 0 ? column : column - 9, row + 2, y);
};
/** An arm from the shoulder to the pixel (column, row). */
function arm(s: Solids, [x, y, z]: V3, column: number, row: number) {
  const hx = (column + .5) / 10, hz = (row + .5) / 10 / C45 - y;
  for (let i = 0; i <= 10; i++) s.ball("black", x + (hx - x) * i / 10, y, z + (hz - z) * i / 10, .075);
}
const headTop = (s: Solids, p: Body) => Math.round((Math.max(...s.list.map((q) => q.hi[2])) + (p.pose.hop ?? 0)) * C45 * 10);

const holds = (seat: number, k: number): Hold => (s, p, hands) => {
  const q = seat ? -1 : 1, top = headTop(s, p), dots: Dot[] = [], y = hands[0][1] - .1;
  // A gasp.
  if (within(k, 340, 360)) {
    const up = k < 344 ? (k - 340) : 4;
    dots.push(...stamp([".oo.", "owwo", "owwo", "owwo", ".oo.", "owwo", ".oo."], { o: "#6f0f32", w: "#faf3e0" }, seat ? 2 : -6, top + 4 + up, y));
  }
  // The shake's water on their heads, running off.
  if (within(k, 436, 484)) {
    const run = Math.floor((k - 436) / 12);
    for (const [u, v] of [[-3, 0], [1, 1], [3, -2]]) dots.push(px(u, top + v - run * (u < 0 ? 1 : 2), "#b0d3db", y), px(u, top + v - 1 - run * (u < 0 ? 1 : 2), "#3d6db5", y));
  }
  if (within(k, 340, 362)) return dots;
  if (within(k, 362, 484)) {
    // The cans wait behind them.
    dots.push(...can(seat, -q, false, -q * 4, 1, hands[0][1] + .3));
    if (k >= 404) return dots;
    const out = ease(k, 364, 374);
    if (seat) {
      // Dab, dab, with a handkerchief.
      const dab = k >= 374 ? Math.round(1.2 * Math.max(0, Math.sin((k - 374) / 8 * Math.PI))) : 0;
      const c = -Math.round(3 + 2 * out) + dab, r = 5 - (dab ? 0 : 1);
      arm(s, hands[0], c + 1, r);
      dots.push(...stamp([".ooo.", "owwwo", "owpwo", "owwwo", ".ooo."], { o: "#5e448b", w: "#faf3e0", p: "#eeada4" }, c - 3, r + 2, y - .1));
    } else {
      arm(s, hands[0], Math.round(4 + 2 * out), 9);
    }
    return dots;
  }
  const flowers = seat ? [8, 7, 6, 5] : [0, 1, 2, 3];
  const pouring = flowers.some((j) => DRIPS.some((d) => within(k - starts(j), d - 2, d + 5))) || (seat === 1 && within(k, 246, 326));
  // Carried low, out and up to pour.
  const up = seat ? bump(k, 48, 58, 334, 342) : bump(k, 48, 58, 226, 236);
  const dip = bump(k, 0, 6, 10, 16);
  // Spout ahead: at home, out to either side of the pair; going back, the way they walk.
  const way = k < 12 || k >= 528 ? -q : k >= 484 ? -1 : q;
  const c = way * Math.round(4 + up), r = Math.round(6 + 4 * up - 2 * dip);
  arm(s, hands[0], c, r);
  dots.push(...can(seat, way, pouring, c, r, y));
  // A drop or two off a can just filled.
  if (within(k, 12, 24)) dots.push(px(c + way * 3, r - 4 - Math.floor((k - 12) / 2), "#7bb4e0", y));
  return dots;
};

function pose(seat: number, k: number): Pose {
  const [x, y] = place(seat, k), q = seat ? -1 : 1, walk = walking(seat, k) && !within(k, 430, 440);
  const to: Face = seat ? 3 : 1, back: Face = seat ? 1 : 3;
  let face: Face = to;
  if (k < 12 || k >= 532) face = 2;
  if (seat === 1 && within(k, 8, 52)) face = 1;
  if (k >= 484 && k < 532) face = 3;
  // Done with its four, the left one stands content.
  if (seat === 0 && within(k, 234, 344)) face = 0;
  // Eyes on the butterfly.
  if (seat === 1 && within(k, 256, 338)) face = 0;
  if (within(k, 404, 430)) face = 0;
  const pose: Pose = {
    face, dx: x - HOME[seat][0], dy: y - HOME[seat][1], hold: holds(seat, k),
    step: walk ? Math.floor(k / 5) % 4 : undefined,
    arms: [[face === 0 ? (seat ? -1 : 1) : face === 1 ? -1 : 1, 0, 0, 0]],
    blink: [30 + seat * 9, 31 + seat * 9, 140 + seat * 31, 141 + seat * 31, 500 + seat * 7, 501 + seat * 7].includes(k),
  };
  // A nod for each drip counted.
  for (const j of seat ? [8, 7, 6, 5] : [0, 1, 2, 3]) if (DRIPS.some((d) => within(k - starts(j), d, d + 4))) pose.hop = .15;
  if (seat === 0 && within(k, 244, 338)) pose.blink = within(k, 250, 300);
  if (seat === 0 && within(k, 300, 338)) pose.look = [1, 0];
  if (seat === 1 && within(k, 246, 326)) { pose.look = [1, 1]; pose.lean = .05 * bump(k, 256, 270, 316, 326); }
  if (seat === 1 && within(k, 326, 340)) { pose.face = to; pose.arms = [[to === 3 ? 1 : -1, 0, 0, 0]]; }
  if (within(k, 340, 362)) {
    pose.hop = .3 * bump(k, 340, 344, 347, 353);
    pose.arms = [[-1, .2, .05, .3], [1, .2, .05, .3]];
  }
  // Down on their knees.
  if (within(k, 366, 404)) { pose.sunk = .28; pose.face = to; pose.arms = [[to === 3 ? 1 : -1, 0, 0, 0]]; }
  // Sorry: heads over toward it, eyes shut, twice.
  if (within(k, 404, 430)) {
    const b = bump(k, 404, 409, 413, 417) + bump(k, 416, 421, 425, 430);
    pose.lean = .15 * q * b; pose.sunk = .28 * b; pose.blink = b > .5;
    pose.arms = [[-1, .02, .25, -.1], [1, .02, .25, -.1]];
  }
  // All over them.
  if (within(k, 432, 456)) {
    pose.lean = -.13 * q * bump(k, 432, 437, 448, 456); pose.blink = true;
    pose.arms = [[-1, .3, .1, .15], [1, .3, .1, .15]]; pose.face = 0;
  }
  if (within(k, 456, 484)) { pose.face = k < 464 ? 0 : to; pose.look = k < 464 ? undefined : [0, 1]; pose.hop = .2 * bump(k, 470, 474, 476, 480); }
  return pose;
}

// ---- The flowers ----

/** Dots at the building's pixels, for a piece that stands at column COL and row `row`. */
const COL = 10;
const at = (row: number) => (c: number, r: number, colour: string) => px(c - COL, r - row, colour);
const BACK = -4, FRONT = -10;

/** How far up a flower stands: one more after its three drips, down again at the end. */
const raised = (j: number, k: number) => (j !== SOAKED && k >= starts(j) + DRIPS[2] + FALL && k < 530 + (j % 3) * 3 ? 1 : 0);

const bloom = (put: ReturnType<typeof at>, j: number, up: number, shift = 0): Dot[] => {
  const [c, rows, colours] = BLOOMS[j];
  return rows.flatMap((row, i) => [...row].flatMap((q, n) => (q in colours ? [put(c + n + shift, 1 - i + up, (colours as Record<string, string>)[q])] : [])));
};
const sparkle = (put: ReturnType<typeof at>, c: number, r: number, big: boolean): Dot[] => [
  put(c, r, "#faf3e0"), ...[[1, 0], [-1, 0], [0, 1], [0, -1]].map(([u, v]) => put(c + u, r + v, "#ffeea2")),
  ...(big ? [[2, 0], [-2, 0], [0, 2], [0, -2]].map(([u, v]) => put(c + u, r + v, "#faf3e0")) : [])];

/** The soaked one's head: drooping with a face, and, happy, the same head held high. */
const SAD = [
  "...ooooo...",
  ".oowwwwwoo.",
  "owwwwwwwwwo",
  "owiiiwiiiwo",
  "owwiwwwiwwo",
  "owwwiiiwwwo",
  ".owiwwwiwo.",
  "..ooooooo.."];
const GLAD = [
  "...ooooo...",
  ".oowwywwoo.",
  "owwyyyyywwo",
  "owyiyyyiyyo",
  "oyiyiyiyiwo",
  "owyiyyyiywo",
  ".owyiiiywo.",
  "..owwwwwo..",
  "...ooooo..."];
const FACE = { o: "#5e448b", w: "#faf3e0", i: "#2b2140", y: "#f9cc69" };

/** How tall the soaked one's stem is: none while it droops, shooting up after its shake, and settling at the end. */
const tall = (k: number) => Math.round(path(k, [[0, 0], [452, 0], [462, 13], [468, 11], [502, 11], [528, 0]]));

function soaked(put: ReturnType<typeof at>, k: number): Dot[] {
  const c = middle(SOAKED), dots: Dot[] = [];
  if (k < 300 || k >= 529) return dots;
  // Where it was in the picture: leaves.
  const hide = () => { for (let u = -2; u <= 2; u++) for (let v = -1; v <= 1; v++) dots.push(put(c + u, v, (u + v) % 2 ? "#437454" : "#54924f")); };
  if (k < 320) return [...bloom(put, SOAKED, -Math.floor((k - 300) / 7))];
  hide();
  const h = tall(k);
  if (k < 430 || (k >= 446 && k < 452)) {
    // It has flopped forward over the bed's edge.
    const drop = Math.round(2 * ease(k, 320, 332));
    for (const [u, v] of [[0, 0], [0, 1], [1, 2], [2, 2], [3, 1]]) dots.push(put(c + u - 2, v - 1 + 1, "#54924f"));
    dots.push(...stamp(SAD, FACE, c - 5 - COL, 2 - drop - BACK));
    for (const [u, start] of [[-5, 0], [5, 9], [-2, 17]]) {
      const t = mod(k - start, 24) / 12;
      if (t < 1) dots.push(put(c + u, Math.round(-3 - 5 * t * t), "#5596c4"), put(c + u, Math.round(-2 - 5 * t * t), "#b0d3db"));
    }
  } else if (k < 446) {
    // Shaking like a dog: side to side, petals blurred.
    const w = [3, 0, -3, 0][Math.floor((k - 430) / 2) % 4];
    dots.push(...stamp(SAD, FACE, c - 5 + w - COL, 3 - BACK));
    for (const u of [-7, 7]) dots.push(put(c + u - w / 3, 0, "#faf3e0"), put(c + u - w / 3, -3, "#faf3e0"));
  } else {
    for (let r = 0; r < h; r++) dots.push(put(c, r, "#2d514a"), put(c + 1, r, "#72a759"));
    if (h > 4) for (const [u, v] of [[-1, 3], [-2, 4], [-3, 4], [2, 5], [3, 6], [4, 6]]) dots.push(put(c + u, v, "#72a759"), put(c + u, v - 1, "#437454"));
    if (h < 3) return [...dots, ...bloom(put, SOAKED, 0)];
    dots.push(...stamp(GLAD, FACE, c - 5 - COL, h + 7 - BACK));
    if (within(k, 464, 500) && (k - 464) % 14 < 9) {
      dots.push(...sparkle(put, c - 8, h + 7, (k - 464) % 14 > 3), ...sparkle(put, c + 8, h + 3, (k - 464) % 14 < 5));
    }
  }
  return dots;
}

function flowers(_s: Solids, k: number): Dot[] {
  const put = at(BACK), dots: Dot[] = [];
  BLOOMS.forEach((_, j) => {
    const up = raised(j, k);
    if (!up) return;
    const since = k - starts(j) - DRIPS[2] - FALL, [c] = BLOOMS[j];
    dots.push(...bloom(put, j, up), put(c + 1, 1, "#faf3e0"));
    if (since < 16) dots.push(...sparkle(put, middle(j), 5, since > 3 && since < 11));
  });
  return [...dots, ...soaked(put, k)];
}

// ---- The water, the puddle, the umbrella and the butterfly ----

const drop = (put: ReturnType<typeof at>, c: number, r: number): Dot[] => [
  put(c, r, "#7bb4e0"), put(c + 1, r, "#5b86c2"), put(c, r + 1, "#faf3e0"), put(c + 1, r + 1, "#7bb4e0"), put(c, r + 2, "#b0d3db")];

function water(_s: Solids, k: number): Dot[] {
  const put = at(FRONT), dots: Dot[] = [];
  // The puddle, spreading, and drying up at the end.
  const wide = Math.round(path(k, [[0, 0], [286, 0], [334, 10], [490, 10], [526, 0]]));
  if (wide > 1) {
    const c = middle(SOAKED);
    for (let u = -wide; u <= wide; u++) for (let v = -2; v <= 1; v++) {
      const d = (u / wide) ** 2 + ((v + .5) / 2) ** 2;
      if (d <= 1.1) dots.push(put(c + u, v - 8, d > .7 ? "#3d6db5" : (u + 2 * v) % 7 === 0 ? "#b0d3db" : "#5596c4"));
    }
  }
  // Three drips a flower.
  for (const j of [0, 1, 2, 3, 5, 6, 7, 8]) {
    const q = j < SOAKED ? 1 : -1, c = middle(j), from = c - q * 4;
    for (const d of DRIPS) {
      const t = (k - starts(j) - d) / FALL;
      if (t >= 0 && t < 1) dots.push(...drop(put, Math.round(from + (c - from) * t), Math.round(4 - 3 * t + 12 * t * (1 - t))));
      else if (t >= 1 && t < 1.4) dots.push(put(c - 3, 2, "#b0d3db"), put(c + 3, 2, "#b0d3db"), put(c - 2, 3, "#faf3e0"), put(c + 2, 3, "#faf3e0"));
    }
  }
  // The last one: one, two, three... and all the rest.
  const c = middle(SOAKED), from = c + 4;
  for (let start = 248; start < 278; start += 10) {
    const t = (k - start) / FALL;
    if (t >= 0 && t < 1) dots.push(...drop(put, Math.round(from + (c - from) * t), Math.round(4 - 3 * t + 12 * t * (1 - t))));
  }
  if (within(k, 276, 326)) {
    const thick = k < 318 ? 2 : 1, reach = Math.min(1, (k - 276) / 6), runs = (n: number) => (mod(n - Math.floor(k / 2), 4) === 0 ? "#faf3e0" : mod(n - Math.floor(k / 2), 4) === 2 ? "#5b86c2" : "#7bb4e0");
    for (let i = 0; i <= 14 * reach; i++) {
      const t = i / 14, x = Math.round(c + 7 - 7 * t), r = Math.round(4 - 2 * t + 16 * t * (1 - t));
      for (let w = 0; w <= thick; w++) dots.push(put(x, r - w, runs(i + w)));
    }
    // It runs off both sides of the flower, down to the puddle.
    if (reach === 1) for (const u of [-1, 1]) {
      for (let r = 0; r >= -7; r--) dots.push(put(c + u * (r > -2 ? 3 : 4), r, runs(-r)), ...(thick > 1 ? [put(c + u * (r > -2 ? 4 : 5), r - 1, runs(1 - r))] : []));
      const f = Math.floor(k / 3) % 3;
      dots.push(put(c + u * (6 + f), -5 - f, "#faf3e0"), put(c + u * (8 + f), -7, "#7bb4e0"));
    }
  }
  // The umbrella, held over it from the left.
  if (within(k, 368, 406)) {
    const open = Math.min(1, (k - 368) / 6), hand = c - 11 + 6, top = 5 + Math.round(2 * open);
    for (const [u, v] of line([hand, WORK + 9 - 2], [c, top])) dots.push(put(u, v, "#4e2c2f"));
    const rows = open < 1 ? ["..o..", ".oro.", ".owo.", "orwro", "o.o.o"]
      : ["......o......", "...ooorooo...", ".orrwwrwwrro.", "orrwwwrwwwrro", "orrwwwrwwwrro", "o.oo.ooo.oo.o"];
    dots.push(...stamp(rows, { o: "#6f0f32", r: "#e16052", w: "#faf3e0" }, c - Math.floor(rows[0].length / 2) - COL, top + rows.length - 1 - FRONT));
  }
  // The shake's spray, out to both sides.
  if (within(k, 432, 452)) for (let start = 432; start < 446; start += 3) {
    const t = (k - start) / 9;
    if (t < 0 || t >= 1) continue;
    for (const [u, v] of [[-14, 12], [-17, 4], [-9, 17], [14, 12], [17, 4], [9, 17]]) {
      const wob = (start % 2) * 2;
      dots.push(...drop(put, Math.round(c + u * t), Math.round(-1 + (v + wob) * t * (2 - t) - 5 * t * t)));
    }
  }
  return dots;
}

const WINGS = [
  [".ww...ww.", "waaw.waaw", "wawabawaw", "waaabaaaw", ".wwabaww.", ".waabaaw.", "..ww.ww.."],
  ["...w.w...", "..wawaw..", "..wabaw..", "..wabaw..", "..wabaw..", "...w.w...", "........."]];
function butterfly(_s: Solids, k: number): Dot[] | void {
  if (!within(k, 232, 352)) return;
  const home = middle(SOAKED) + 14;
  const c = path(k, [[232, 46], [262, home + 4], [282, home - 9], [304, home + 6], [322, home - 3], [352, 6]]) + Math.round(Math.sin(k / 9));
  const r = path(k, [[232, 40], [262, 21], [282, 27], [304, 22], [322, 25], [352, 46]]) + Math.round(1.5 * Math.sin(k / 6));
  return stamp(WINGS[Math.floor(k / 5) % 2], { w: "#faf3e0", a: "#f4964c", b: "#2b2140" }, Math.round(c) - 4 - COL, Math.round(r) - FRONT);
}

const stands = (row: number) => ({ x: COL / 10, y: row / C45 / 10 - MID });

export default {
  loop: LOOP,
  when: ["lunch", "morning"],
  seats: HOME.map(([x, y]) => ({ x, y, face: 2 as Face })),
  least: 2,
  pose: (seat, k) => pose(seat, mod(k, LOOP)),
  stand: [
    { ...stands(BACK), draw: (s: Solids, k: number) => flowers(s, mod(k, LOOP)) },
    { ...stands(FRONT), draw: (s: Solids, k: number) => water(s, mod(k, LOOP)) },
    { ...stands(FRONT), draw: (s: Solids, k: number) => butterfly(s, mod(k, LOOP)) },
  ],
} satisfies Act;
