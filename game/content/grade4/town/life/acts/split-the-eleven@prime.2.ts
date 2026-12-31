/** Split the eleven, on the red carpet of King Eleven's palace (prime.2). The baker marches in with eleven buns on a tray
 *  held high. Two plates: five, five, and one bun left on the tray. Three plates: three, three, three, and two left. All
 *  back on the one tray: eleven again, so they give up and crown the baker, who bows so low that the paper crown tumbles
 *  off, rolls away down the carpet, and everybody chases it.
 *
 *  The buns are placed pixel by pixel: (column, row) from seat 0's spot, a column right and a row up. */
import type { Dot, Solids, V3 } from "../../../../../src/life/draw";
import type { Act, Arm, Body, Face, Pose } from "../../../../../src/life/figure";
import { span, swing } from "../../../../../src/life/motion";
import { C45, px, stamp } from "../../../../../src/life/pixels";

const LOOP = 576;
const mix = (a: number, b: number, t: number) => a + (b - a) * t;
const ease = (k: number, a: number, b: number) => swing(span(k, a, b));
type At = [column: number, row: number];
const between = (a: At, b: At, t: number): At => [Math.round(mix(a[0], b[0], t)), Math.round(mix(a[1], b[1], t))];

// --- the things ---

const BUN = [".oo.", "ohyo", "oyyo", ".cc."], BUNS = { o: "#d57c47", h: "#ffeea2", y: "#f9cc69", c: "#8b5846" };
const bun = ([c, r]: At, y = 0) => stamp(BUN, BUNS, c - 2, r + 2, y);
/** A white plate, 18 by 11, and the tray, 33 by 13, about their middles. */
const oval = (w: number, h: number, cut: number[], face: string, rim: string, under: string, [c, r]: At): Dot[] =>
  Array.from({ length: h }, (_, j) => j).flatMap((j) => {
    const inset = cut[Math.min(j, h - 1 - j)] ?? 0;
    return Array.from({ length: w - 2 * inset }, (_, i) => {
      const side = i === 0 || i === w - 2 * inset - 1 || j === 0;
      return px(c - (w >> 1) + inset + i, r + (h >> 1) - j, j === h - 1 ? under : side ? rim : face);
    });
  });
const plate = (at: At) => oval(18, 11, [3, 1], "#faf3e0", "#b4abc2", "#745f99", at);
const tray = (at: At) => oval(33, 13, [2, 1], "#83364f", "#c39d63", "#4e2c2f", at);
/** The eleven places on the tray, six and five, from its middle; the two that are left over are near it. */
const ON_TRAY: At[] = [[-2, -3], [3, -3], [-12, -3], [-7, -3], [8, -3], ...[-12, -7, -2, 3, 8, 13].map((c): At => [c, 2])];
/** A plate's places: three in a row at the back (in the middle of an empty front when they are all), two in front. */
const PLATES: At[] = [[-22, -1], [22, -1], [0, -1]];
const onPlate = (p: number, i: number): At => {
  const [c, r] = PLATES[p];
  return i < 3 ? [c - 5 + 5 * i, r + 2] : [c - 2 + 5 * (i - 3), r - 3];
};

// --- where each bun is ---

/** 0 to 10: a place on the tray; else plate and place. */
type Where = number | [plate: number, place: number];
type Move = [start: number, frames: number, from: Where, to: Where];
const MOVES: Move[] = [
  // Two plates, one for you and one for you: five each.
  ...Array.from({ length: 10 }, (_, n): Move => [88 + 6 * n, 11, 10 - n, [n % 2, n >> 1]]),
  // Three plates: two from the left and one from the right to the middle, and one from the right back to the tray.
  [212, 12, [0, 3], [2, 0]], [222, 12, [0, 4], [2, 1]], [232, 12, [1, 3], [2, 2]], [242, 12, [1, 4], 1],
  // All back.
  ...Array.from({ length: 9 }, (_, n): Move => [316 + 3 * n, 14, [[2, 0, 1][n % 3], Math.floor(n / 3)], n + 2]),
];
/** Whether a tray place is filled, and the plates' places that are. */
function state(k: number) {
  const trayed = new Set(ON_TRAY.map((_, i) => i)), plated = new Map<string, At>(), flying: { from: Where; to: Where; t: number }[] = [];
  for (const [start, frames, from, to] of MOVES) {
    if (k < start) continue;
    if (typeof from === "number") trayed.delete(from); else plated.delete(`${from}`);
    if (k < start + frames) flying.push({ from, to, t: span(k, start, start + frames) });
    else if (typeof to === "number") trayed.add(to); else plated.set(`${to}`, onPlate(...to));
  }
  return { trayed, plated: [...plated.values()], flying };
}
/** The tray with the buns on it now, about a middle. */
const loaded = (at: At, k: number): Dot[] => [...tray(at), ...[...state(k).trayed].sort((a, b) => a - b).flatMap((i) => bun([at[0] + ON_TRAY[i][0], at[1] + ON_TRAY[i][1]]))];

// Overhead (about, for what flies to and from it) at the back of the stage and at seat 0, and where the tray lies once
// they give up, at the baker's side.
const UP: At = [0, 26], FRONT: At = [0, 21], DOWN: At = [-22, 0];
const SETDOWN = 352, PICKUP = 556, LAIN = SETDOWN + 18, TAKEN = PICKUP + 16;
/** Plates are out from, to. */
const OUT = [[76, 344], [76, 344], [204, 344]];

function ground(_s: Solids, k: number): Dot[] {
  const dots = OUT.flatMap(([a, b], p) => (k >= a && k < b ? plate(PLATES[p]) : []));
  dots.push(...state(k).plated.flatMap((at) => bun(at)));
  if (k >= LAIN && k < PICKUP) dots.push(...loaded(DOWN, k));
  return dots;
}

/** What is in the air, nearer us than everyone: its stand is at NEAR, so its rows are counted from there. */
const NEAR = -1.4142, LIFTED = 10;
const near = (dots: Dot[]): Dot[] => dots.map(([x, y, z, c]) => [x, y, z + LIFTED / (10 * C45), c]);
function air(_s: Solids, k: number): Dot[] {
  const dots: Dot[] = [];
  const spot = (w: Where): At => (typeof w === "number" ? [UP[0] + ON_TRAY[w][0], UP[1] + ON_TRAY[w][1]] : onPlate(...w));
  for (const { from, to, t } of state(k).flying) {
    const [c, r] = between(spot(from), spot(to), swing(t));
    dots.push(...bun([c, r + Math.round(5 * Math.sin(Math.PI * t))]));
  }
  if (k >= SETDOWN && k < LAIN) dots.push(...loaded(between(UP, DOWN, ease(k, SETDOWN, LAIN)), k));
  if (k >= PICKUP && k < TAKEN) dots.push(...loaded(between(DOWN, FRONT, ease(k, PICKUP, TAKEN)), k));
  if (k >= TIPS && k < CAUGHT) dots.push(...rolling(k));
  return near(dots);
}

// --- the paper crown ---

const PAPER = { k: "#8b5846", h: "#ffeea2", y: "#f9cc69", o: "#e3b347", r: "#e16052", b: "#5596c4" };
const CROWN = [".k...k...k.", "khk.khk.khk", "khhkhhhkhhk", "khhhhhhhhhk", "kyrryybyrrk", "kkkkkkkkkkk"];
const turn = (rows: string[]) => Array.from({ length: rows[0].length }, (_, i) => rows.map((row) => row[i]).reverse().join(""));
const TURNS = [CROWN, turn(CROWN), turn(turn(CROWN)), turn(turn(turn(CROWN)))];
/** The crown, its middle at the foot of it. */
const crown = ([c, r]: At, q = 0) => stamp(TURNS[q], PAPER, c - (TURNS[q][0].length >> 1), r + TURNS[q].length - 1);

const ON = 404, TIPS = 462, CAUGHT = 540;
/** Off the head, a bounce on the carpet, down to its end, away across the stage to the right and back again. */
function rolling(k: number): Dot[] {
  if (k < 478) {
    const t = span(k, TIPS, 478), [c, r] = between([0, 15], [3, 1], t * t);
    return crown([c, r], k < 468 ? 0 : 1);
  }
  const hop = (a: number, b: number, h: number) => (k >= a && k < b ? Math.round(h * Math.sin(Math.PI * span(k, a, b))) : 0);
  const at = k < 490 ? between([3, 1], [7, -3], span(k, 478, 490)) : k < 516 ? between([7, -3], [31, -3], swing(span(k, 490, 516))) : between([31, -3], [12, -3], swing(span(k, 516, 536)));
  const turned = k < 516 ? Math.floor((k - 478) / 5) % 4 : k < 536 ? (7 - Math.floor((k - 516) / 5)) % 4 : 0;
  return crown([at[0], at[1] + hop(478, 488, 4) + hop(488, 496, 2)], turned);
}

// --- the people ---

/** Seat 0 is the baker, seat 2 does the crowning. The others stand against the wall, the plates before them; the baker
 *  marches up the carpet from seat 0 to join them. All of it stays on the stage. */
const BACK = .85;
const SEATS = [{ x: 0, y: 0, face: 0 as Face }, { x: -2, y: BACK, face: 0 as Face }, { x: 1.9, y: BACK, face: 0 as Face }, { x: 3.42, y: BACK, face: 0 as Face }];
const HANG: Arm[] = [[-1, .06, 0, -.32], [1, .06, 0, -.32]];
const HIGH: Arm[] = [[-1, .24, .05, .42], [1, .24, .05, .42]];
const OFFER: Arm[] = [[-1, .06, .4, -.08], [1, .06, .4, -.08]];
const SHRUG: Arm[] = [[-1, .42, .05, .08], [1, .42, .05, .08]];
/** A hand out toward a side of the screen (-1 left), at a height; the other down. */
const point = (to: -1 | 1, up: number): Arm[] => [[to, .38, .1, up], [to === 1 ? -1 : 1, .06, 0, -.32]];
const clap = (k: number): Arm[] => { const w = k % 10 < 5 ? .02 : -.2; return [[-1, w, .36, .05], [1, w, .36, .05]]; };

/** Through the places of a path, [frame, x, y] from the seat; standing at each end of it. */
function path(k: number, way: [number, number, number][], still: Pose): Pose {
  let i = 0;
  while (i < way.length - 2 && k >= way[i + 1][0]) i++;
  const [t0, x0, y0] = way[i], [t1, x1, y1] = way[i + 1], t = Math.min(1, Math.max(0, span(k, t0, t1))), dx = x1 - x0, dy = y1 - y0;
  const at = { dx: mix(x0, x1, t), dy: mix(y0, y1, t) };
  if (k < t0 || k >= t1 || (!dx && !dy)) return { ...still, ...at };
  const face: Face = Math.abs(dx) > Math.abs(dy) * .8 ? (dx > 0 ? 1 : 3) : dy > 0 ? 2 : 0;
  return { ...at, face, step: Math.floor(k / 4) % 4, arms: still.arms, hold: still.hold, blink: still.blink };
}
/** The top of the head, from the solids that aren't limbs. */
const head = (s: Solids) => Math.max(...s.list.filter((p) => p.colour !== "#38343f").map((p) => p.hi[2]));

/** The baker's: the tray over their head, or the crown on it. */
const carry = (k: number) => (s: Solids, _p: Body): Dot[] => {
  if (k < SETDOWN || k >= TAKEN) return loaded([0, Math.round(head(s) * 10 * C45) + 7], k);
  if (k >= ON && k < TIPS) return crown([0, Math.round(head(s) * 10 * C45) - 1], 0);
  return [];
};

function baker(k: number): Pose {
  const blink = k % 67 < 3, hold = carry(k);
  if (k < SETDOWN) {
    // In they march, knees up; and show the eleven about.
    if (k < 6) return { face: 0, arms: HIGH, hold, blink };
    if (k < 54) return { face: 2, step: Math.floor(k / 6) % 4, hop: k % 12 < 6 ? .08 : 0, arms: HIGH, hold, dy: BACK * span(k, 6, 54) };
    const one = k >= 154 && k < 204, two = k >= 260 && k < 312;
    return { face: 0, dy: BACK, arms: HIGH, hold, blink, lean: one ? .07 * Math.sin(Math.PI * span(k, 164, 204)) : two ? -.09 * Math.sin(Math.PI * span(k, 268, 312)) : 0 };
  }
  if (k < ON) return { dy: BACK, face: k < 390 ? 0 : 1, arms: k < LAIN - 6 ? HIGH : HANG, hold, blink };
  if (k < 432) return { dy: BACK, face: 0, arms: k < 414 ? HANG : [[-1, .2, .2, .2], [1, .2, .2, .2]], hold, blink: k >= 416 && k < 428, hop: k >= 408 && k < 416 ? .15 * Math.sin(Math.PI * span(k, 408, 416)) : 0 };
  if (k < 482) {
    // The deep, deep bow: down they go, arms swept wide.
    const down = ease(k, 434, 458), gone = k >= TIPS + 8;
    return { dy: BACK, face: 0, sunk: .6 * down * (1 - ease(k, 470, 481)), lean: 0, blink: k >= 440 && !gone, arms: down > .3 ? [[-1, .45, -.05, -.18], [1, .45, -.05, -.18]] : HANG, hold };
  }
  return path(k, [[482, 0, BACK], [488, 0, BACK], [506, 0, -.3], [524, 2.2, -.3], [540, 1, -.3], [556, 0, 0]], { face: 0, arms: k >= PICKUP ? HIGH : k >= 540 && k < 546 ? SHRUG : [[-1, .1, .42, .05], [1, .1, .42, .05]], hold, blink });
}

/** The two with plates, at the left (-1) and the right (1). */
function friend(seat: 1 | 2, k: number): Pose {
  const side = seat === 1 ? -1 : 1, inward: Face = seat === 1 ? 1 : 3, blink = (k + seat * 23) % 59 < 3;
  let p: Pose = { face: 0, arms: HANG, blink };
  if (k >= 24 && k < 64) p = { face: inward, arms: HANG, blink, hop: seat === 2 && k >= 44 && k < 54 ? .15 * Math.sin(Math.PI * span(k, 44, 54)) : 0 };
  else if (k >= 64 && k < 154) p = { face: 0, arms: OFFER, blink };
  // One left over! The left one points up at it; the right one shrugs.
  else if (k >= 154 && k < 200) p = seat === 1 ? { face: 0, arms: point(1, .44), lean: .05, blink } : { face: 0, arms: SHRUG, lean: -.06, blink };
  else if (k >= 200 && k < 260) p = { face: 0, arms: OFFER, blink };
  // Two left over! Now both are put out.
  else if (k >= 260 && k < 308) p = { face: inward, arms: HIGH, blink, hop: .14 * Math.abs(Math.sin((k - 260) * Math.PI / 16 + (seat === 2 ? .8 : 0))) };
  else if (k >= 308 && k < 348) p = { face: 0, arms: OFFER, blink };
  if (seat === 2 && k >= 348 && k < 440) {
    // Out from behind their back comes a crown.
    const held = k >= 366 && k < ON;
    const hold = (_s: Solids, _b: Body, hands: V3[]) => {
      if (!held || !hands.length) return;
      const [a, b] = [hands[0], hands[hands.length - 1]], x = (a[0] + b[0]) / 2, z = (a[2] + b[2]) / 2, y = (a[1] + b[1]) / 2;
      return crown([Math.round(x * 10), Math.round((y + z) * C45 * 10)]);
    };
    const still: Pose = { face: k >= 390 && k < 418 ? 3 : 0, arms: held ? (k >= 390 ? [[-1, -.05, .3, .42], [1, -.05, .3, .42]] : [[-1, -.08, .45, .05], [1, -.08, .45, .05]]) : k >= 408 ? clap(k) : HANG, hold, blink };
    return path(k, [[372, 0, 0], [392, -.85, 0], [412, -.85, 0], [428, 0, 0]], still);
  }
  if (k >= 348 && k < 376) return { face: 0, arms: SHRUG, lean: side * .07, blink };
  if (k >= 376 && k < 462) p = { face: k < 408 ? inward : 0, arms: k >= 410 ? clap(k + seat * 3) : HANG, blink };
  else if (k >= 462 && k < 488) p = { face: k < 476 ? inward : 0, arms: HIGH, blink: false, hop: k >= 466 && k < 476 ? .25 * Math.sin(Math.PI * span(k, 466, 476)) : 0 };
  if (k >= 488) {
    const reach: Arm[] = [[-1, .1, .42, .05], [1, .1, .42, .05]];
    // The crowner gets there first and holds it up; the other comes puffing after.
    if (seat === 1) return path(k, [[496, 0, 0], [520, 1.6, -.6], [532, 2.4, -.6], [546, 1.2, -.6], [568, 0, 0]], { face: 0, arms: k >= 546 && k < 552 ? SHRUG : k < 568 ? reach : HANG, blink });
    const got = k >= CAUGHT && k < 566;
    const hold = (_s: Solids, _b: Body, hands: V3[]) => { if (got && hands.length) { const [x, y, z] = hands[hands.length - 1]; return crown([Math.round(x * 10), Math.round((y + z) * C45 * 10)]); } };
    return path(k, [[490, 0, 0], [514, 1.3, -.7], [526, 1.5, -.7], [540, -.3, -.9], [546, -.3, -.9], [566, 0, 0]], { face: 0, arms: got ? [[-1, .06, 0, -.32], [1, .3, .15, .4]] : k < CAUGHT ? reach : HANG, hold, blink });
  }
  return p;
}

/** Company: came without a plate. */
function extra(k: number): Pose {
  const blink = k % 71 < 3;
  if (k >= 100 && k < 154) return { face: 3, arms: HANG, blink };
  if (k >= 154 && k < 200) return { face: 3, arms: point(-1, .36), blink };
  if (k >= 260 && k < 312) return { face: 0, arms: OFFER, lean: .07, blink };
  if (k >= 348 && k < 376) return { face: 0, arms: SHRUG, blink };
  if (k >= 410 && k < 462) return { face: 3, arms: clap(k + 5), blink };
  if (k >= 462 && k < 494) return { face: 3, arms: point(-1, .2), hop: k >= 468 && k < 478 ? .2 * Math.sin(Math.PI * span(k, 468, 478)) : 0 };
  return path(k, [[494, 0, 0], [524, -.2, -.6], [538, -1, -.6], [544, -1, -.6], [568, 0, 0]], { face: 0, arms: HANG, blink });
}

export default {
  loop: LOOP,
  when: ["recess", "lunch"],
  seats: SEATS,
  least: 3,
  pose: (seat: number, k: number) => (seat === 0 ? baker(k) : seat === 3 ? extra(k) : friend(seat as 1 | 2, k)),
  flat: [ground],
  stand: [{ x: 0, y: NEAR, draw: air }],
} satisfies Act;
