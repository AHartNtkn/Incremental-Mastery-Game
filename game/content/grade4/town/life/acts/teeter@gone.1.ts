/** A small moment upstairs at the house that was partly rubbed out (buildings/gone.1): a tiptoe along the bare edge of
 *  the slate floor, where the wall used to be, past the sleeping chalk cat; a wobble; a grab at the chalk line of the
 *  wall that was drawn there, eyes shut for the fall... and it holds. A look, two tugs, then both feet off the floor for a
 *  happy swing, a hop down that leaves the line twanging, and a very proud puff of the chest.
 *
 *  The line is the upright at the right of building.png: three pixels wide, its columns 170 to 172 and rows 70 to 84
 *  (30 to 32 right of the front's middle, 24 to 38 up from the ground). Whoever pulls it bends it, so it is drawn over
 *  itself in their own picture, through their hand, with the slate behind it where it was. */
import type { Dot } from "../../../../../src/life/draw";
import type { Act, Arm, Hold, Pose } from "../../../../../src/life/figure";
import { span, swing } from "../../../../../src/life/motion";
import { line, px, spot, C45 } from "../../../../../src/life/pixels";

/** Where the seat is in the building (building.json). */
const AT = { x: 2.6, y: .1, z: 3.18 };
/** The frames at which things happen. */
const OFF = 8, FAR = 40, TURN = 50, BACK = 84, GRAB = 108, PEEP = 130, TUG = 144, UP = 166, DOWN = 214, LAND = 222, PROUD = 232, REST = 262;
const LOOP = 276;
/** From the seat: how far they tiptoe, and where they stand to hold the line. */
const END = -1.4, HOLD = -.3;

const ease = (k: number, a: number, b: number) => swing(span(k, a, b));
const CHALK = "#e6e3e3", EDGE = "#8b7cac", SHADE = "#745f99", SLATE = "#2d514a", HAND = "#2b2140";

/** The line's place: its left column from the front's middle, and its rows as pixel rows of the building's picture. */
const COL = 30, FOOT = -24, HEAD = -39;

/** How they hold the line: the hand up and out to our right. */
const GRIP: Arm = [1, .08, 0, .38];

/** The line pulled `bend` pixels sideways at row `at` (counted up from the floor), over where it was. */
function pulled(bend: number, at: number, col0: number, row0: number, hop: number): Dot[] {
  const rows = row0 - HEAD, dots: Dot[] = [], lift = (d: Dot): Dot => [d[0], d[1], d[2] - hop, d[3]];
  const offset = (r: number) => Math.round(bend * (r < at ? (r / at) ** 1.3 : Math.max(0, (rows - 1 - r) / Math.max(1, rows - 1 - at)) ** 1.3));
  const where = Array.from({ length: rows }, (_, r) => COL - col0 + offset(r));
  where.forEach((c, r) => {
    if (c !== COL - col0) for (let i = 0; i < 3; i++) dots.push(lift(px(COL - col0 + i, r, SLATE)));
  });
  where.forEach((c, r) => {
    // Wide enough to meet the row below, however far it is pulled.
    const below = where[r - 1] ?? c, a = Math.min(c, below + 1), b = Math.max(c, below - 1);
    for (let i = a; i <= b + 2; i++) dots.push(lift(px(i, r, i === a ? SHADE : i === b + 2 ? EDGE : CHALK)));
  });
  return dots;
}

/** Holding the line: `high` is how far off the floor the hand would have them, 0 for on their feet. */
const holding = (high: number, col0: number, row0: number): Hold => (s, p, hands) => {
  const hand = hands[hands.length - 1];
  // The short ones must rise further than the tall to clear the floor by the same.
  if (high) p.pose.hop = high * Math.min(.6, Math.max(.4, 1.85 - hand[2]));
  const hop = p.pose.hop ?? 0, [c, r] = spot(hand), at = Math.min(row0 - HEAD - 4, Math.max(3, r + Math.round(hop * C45 * 10)));
  const bend = c + col0 - (COL + 1), dots = pulled(bend, at, col0, row0, hop);
  // Their fist, round the front of it.
  for (const [i, j] of [[0, 0], [1, 0], [0, 1], [1, 1]]) { const d = px(c - 1 + i, at - 1 + j, HAND); dots.push([d[0], d[1], d[2] - hop, d[3]]); }
  return dots;
};

/** Let go of, it swings to and fro and settles. */
const twang = (k: number, col0: number, row0: number): Hold => (_s, p) => {
  const t = k - DOWN, bend = Math.round(3.4 * Math.cos(t * .9) * Math.max(0, 1 - t / 30));
  return bend ? pulled(bend, 10, col0, row0, p.pose.hop ?? 0) : [];
};

/** Arms out for balance, seen from the side: one ahead, one behind. */
const soar = (tip: number): Arm[] => [[-1, .04, .4, .05 + tip], [1, .1, -.46, .14 - tip]];

function moves(k: number): Pose {
  if (k < OFF) return { blink: k === 4 || k === 5 };
  if (k < FAR || (k >= TURN && k < BACK)) {
    // Tiptoe: slow, high little steps, up on their toes between them.
    const out = k < FAR, [a, b] = out ? [OFF, FAR] : [TURN, BACK], t = ease(k, a, b), n = Math.floor((k - a) / 4) % 4;
    return { dx: out ? END * t : END + (HOLD - END) * t, face: out ? 3 : 1, step: n, hop: n % 2 ? .1 : .02, arms: soar(.1 * Math.sin((k - a) / 4)) };
  }
  if (k < TURN) return { dx: END, face: k < TURN - 4 ? 0 : 1, blink: k === 44 || k === 45, arms: [[-1, .3, 0, -.08], [1, .3, 0, -.08]] };
  if (k < GRAB) {
    // Wobble: this way, that way, further each time, arms going round.
    const t = span(k, BACK, GRAB), much = .4 + .6 * t, a = (k - BACK) * .55, lean = -.15 * much * Math.sin(a * .9);
    const arms: Arm[] = ([-1, 1] as const).map((q): Arm => [q, .4, .1 * Math.cos(a * 1.6 + q), .1 + .3 * Math.sin(a * 1.6) * q]);
    return { dx: HOLD - .14 * much * Math.sin(a * .9), face: 0, lean, hop: .06 * Math.abs(Math.cos(a)), arms };
  }
  if (k < UP) {
    // Caught! Over they go to the left, eyes shut, waiting for the floor to leave... and it doesn't.
    let lean = -.15 * ease(k, GRAB, GRAB + 5), dx = HOLD - .2 * ease(k, GRAB, GRAB + 6);
    const up = ease(k, PEEP + 4, TUG);
    lean *= 1 - up; dx += .2 * up;
    // Two tugs to see.
    if (k >= TUG) {
      const tug = Math.max(0, Math.sin((k - TUG) / 11 * Math.PI * 2)) * (k < UP - 4 ? 1 : 0);
      lean = -.13 * tug; dx = HOLD - .3 * tug;
    }
    const stiff: Arm = [-1, .42, 0, k < PEEP ? .26 + .04 * (k % 4 < 2 ? 1 : -1) * (k < GRAB + 14 ? 1 : 0) : -.12];
    return { dx, face: 0, lean, blink: k < PEEP || k === PEEP + 6 || k === PEEP + 7, arms: [stiff, GRIP] };
  }
  if (k < DOWN) {
    // Off the floor: a swing to each side, a kick, and a wave.
    const rise = ease(k, UP, UP + 8) * (1 - ease(k, DOWN - 6, DOWN)), a = (k - UP - 6) / 22 * Math.PI * 2, sw = Math.sin(a) * rise;
    const wave: Arm = [-1, .4, 0, .12 + .2 * Math.sin((k - UP) / 3) * rise];
    return { dx: HOLD + .26 * sw, face: 0, lean: .12 * sw, step: rise > .9 ? (Math.floor((k - UP) / 6) % 2 ? 1 : 3) : undefined, blink: Math.cos(a) < -.6, arms: [wave, GRIP] };
  }
  if (k < LAND) {
    const t = span(k, DOWN, LAND);
    return { dx: HOLD + (-.35 - HOLD) * swing(t), face: 0, hop: .3 * Math.sin(Math.PI * t) + .2 * (1 - t), arms: [[-1, .4, 0, .25 * (1 - t)], [1, .4, 0, .25 * (1 - t)]] };
  }
  if (k < PROUD) return { dx: -.35, face: 0, hop: -.16 * Math.sin(Math.PI * span(k, LAND, PROUD)), blink: k < LAND + 5, arms: [[-1, .34, 0, -.1], [1, .34, 0, -.1]] };
  if (k < REST) {
    // Very proud: fists on hips, chest out, up on their toes, eyes closed.
    const puff = ease(k, PROUD, PROUD + 8) - ease(k, REST - 6, REST), arms: Arm[] = ([-1, 1] as const).map((q): Arm => [q, .24 + .06 * puff, .04, -.22]);
    return { dx: -.35, face: 0, hop: .14 * puff, blink: k < REST - 8, arms };
  }
  // A small step back to where they came in.
  return { dx: -.35 * (1 - ease(k, REST, LOOP - 4)), face: k < LOOP - 4 ? 1 : 0, step: k < LOOP - 4 ? Math.floor((k - REST) / 3) % 4 : undefined };
}

function pose(_seat: number, k: number): Pose {
  const p = moves(k), dx = p.dx ?? 0, col0 = Math.round((AT.x + dx) * 10), row0 = Math.round(-(AT.y + AT.z) * C45 * 10);
  // Their shadow falls on the slate only, not on past the edges of it.
  const floored = (h?: Hold): Hold => (s, body, hands) => {
    s.floor = [-AT.x - dx, 3.2 - AT.x - dx, -AT.y, 3 - AT.y];
    return h?.(s, body, hands);
  };
  if (k >= GRAB && k < DOWN) {
    const high = k < UP ? 0 : ease(k, UP, UP + 8) * (1 - .45 * ease(k, DOWN - 6, DOWN));
    return { ...p, hold: floored(holding(high, col0, row0)) };
  }
  return { ...p, hold: floored(k >= DOWN && k < DOWN + 30 ? twang(k, col0, row0) : undefined) };
}

export default {
  loop: LOOP,
  when: [],
  seats: [{ x: 0, y: 0, face: 0 }],
  least: 1,
  pose,
} satisfies Act;
