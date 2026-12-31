/** A small moment on the dance floor of the butterfly house (buildings/symmetric.1): over the fold line and back, feet
 *  together, a little quicker each time, counting a lucky star for every hop... and the fifth comes down with a foot on
 *  each side. Which half? A look at the left foot, a look at the right. Lean, lean, arms going round, the feet creeping
 *  apart, down into the splits. A look at us. Then both feet in at once, and there they are on tiptoe on the very line,
 *  perfectly in the middle, as symmetrical as the house.
 *
 *  The line is the row of purple marks down the middle of the deck (dance-boards.py), at x = 0 of the building: the
 *  activity's middle is on it, and its one seat is .55 to the left, where building.json puts them.
 *
 *  A pose can't part anyone's legs, so for the splits their own are taken out of their picture and others drawn from the
 *  hips, which come down as far as that body allows. */
import type { Dot, Solids } from "../../../../../src/life/draw";
import { MATERIALS } from "../../../../../src/life/draw";
import type { Act, Arm, Body, Face, Hold, Pose } from "../../../../../src/life/figure";
import { span, smooth, swing } from "../../../../../src/life/motion";
import { px, spot, stamp } from "../../../../../src/life/pixels";

/** Where they stand before and after, from the line. */
const SEAT = -.55;
/** How far to each side the hops land, and how far apart the feet end up: half of it. */
const SIDE = .5, OPEN = .45, WIDE = 1;
/** How far toward us of their seat they play, so that their feet show on the boards and not against the dark door. */
const FRONT = -.35;

/** The hops: when each leaves the ground, how long it is in the air, from where to where. */
const HOPS: [at: number, long: number, from: number, to: number][] = [
  [10, 11, SEAT, SIDE], [25, 10, SIDE, -SIDE], [38, 9, -SIDE, SIDE], [49, 8, SIDE, -SIDE], [59, 8, -SIDE, 0],
];
/** The frames at which things happen. */
const SPLIT = 67, LEFT = 82, MID = 94, RIGHT = 98, AHEAD = 110, SLIDE = 116, STUCK = 164, READY = 190, PULL = 196, LAND = 205, DONE = 242, HOME = 246, THERE = 257;
const LOOP = 264;

const ease = (k: number, a: number, b: number) => swing(span(k, a, b));
const arc = (k: number, a: number, b: number) => (k > a && k < b ? Math.sin(Math.PI * span(k, a, b)) : 0);
const both = (out: number, up: number): Arm[] => [[-1, out, 0, up], [1, out, 0, up]];

const STAR = ["..e..", ".eae.", "eabae", ".eae.", "..e.."], GOLD = { e: "#a5626a", a: "#e3b347", b: "#ffffff" };
const top = (s: Solids) => Math.max(...s.list.map((q) => q.hi[2]));

/** One lucky star over their head for each hop landed; they scatter when the fifth goes wrong. */
const counting = (k: number): Hold => (s) => {
  const n = HOPS.slice(0, 4).filter(([at, long]) => k >= at + long).length;
  if (!n || k >= SPLIT + 8) return [];
  const [, r] = spot([0, 0, top(s) + .22]), fall = k < SPLIT ? 0 : k - SPLIT;
  return Array.from({ length: n }, (_, i) => i).flatMap((i) => (fall > 3 && (i + k) % 2 ? [] : stamp(STAR, GOLD, -12 + 6 * i + Math.round((i - 1.5) * fall * .7), r + 4 - fall)));
};

/** Twinkles to either side, each the mirror of one across from it. */
const twinkles = (k: number): Hold => (s) => {
  const [, r] = spot([0, 0, top(s) - .5]);
  return ([[9, 3, 0], [12, -5, 7], [8, 10, 14]] as const).flatMap(([c, up, late]): Dot[] => {
    const t = (k - LAND - late + 21) % 21;
    if (k < LAND + late || t >= 15) return [];
    // A speck, a star, a speck.
    return [-1, 1].flatMap((q) => stamp(t >= 3 && t < 12 ? STAR : [".e.", "eae", ".e."], GOLD, q * c - (t >= 3 && t < 12 ? 2 : 1), r + up + (t >= 3 && t < 12 ? 2 : 1)));
  });
};

/** Their legs apart: `open` to each side of the line, the hips `low` down if there is room, and `at` the body from the line. */
const astride = (open: number, low: number, at: number): Hold => (s, p: Body) => {
  const arm = (q: (typeof s.list)[number]) => q.kind === "ball" && q.r === .075;
  // Their own legs: black ones for most; a magnet's, the scissors' or a hamster's are whatever small and round is low down.
  let legs = s.list.filter((q) => q.colour === MATERIALS.black && q.hi[2] < .85 && ((q.kind === "ball" && q.r === .13) || (q.kind === "cone" && q.r0 < .1)));
  if (!legs.length) legs = s.list.filter((q) => q.kind !== "poly" && !arm(q) && q.lo[2] < .6 && q.hi[2] < 1.2 && (q.kind === "ball" ? q.r <= .21 : false));
  // Legs of another colour are drawn again in it, the hamster's pink deepened to show on the boards.
  const own = legs.length ? legs[legs.length - 1].colour : MATERIALS.black, colour = own === MATERIALS.pink ? "#a5626a" : own;
  s.list = s.list.filter((q) => !legs.includes(q));
  // As low as the lowest of the body lets them.
  const bottom = Math.min(...s.list.filter((q) => !arm(q)).map((q) => q.lo[2]));
  const down = Math.min(low, Math.max(0, bottom - .1)), hip = Math.max(.25, bottom + .08 - down);
  p.pose.hop = -down;
  for (const q of [-1, 1] as const) {
    const foot = q * open - at, from = q * .14;
    for (let i = 0; i <= 12; i++) s.ball(colour, from + (foot - from) * i / 12, 0, hip + (.1 - hip) * i / 12 + down, .085);
    s.ball(colour, foot + q * .07, 0, .09 + down, .14, .7);
  }
};

const hopping = (k: number): Pose => {
  let x = SEAT, air = 0, dip = 0;
  for (const [at, long, from, to] of HOPS) {
    if (k >= at - 2 && k < at) dip = -.1;
    if (k >= at) x = from + (to - from) * swing(span(k, at, at + long));
    if (k >= at && k < at + long) air = .5 * arc(k, at, at + long);
    if (k >= at + long && k < at + long + 2) dip = -.1;
  }
  const n = HOPS.findIndex(([at, long]) => k >= at && k < at + long + 3);
  return { dx: x - SEAT, face: 0, hop: air || dip, arms: both(.42, air ? .14 : -.02), blink: n >= 0 && n < 4 && k >= HOPS[n][0] + HOPS[n][1] };
};

/** Straddling the line, their body `at` from it. */
const straddle = (open: number, low: number, at: number, rest: Pose): Pose => ({ ...rest, dx: at - SEAT, hold: astride(open, low, at) });

function pose(_seat: number, k: number): Pose {
  // Out toward the front of the boards with the first hop, and back with the last.
  return { ...moves(k), dy: FRONT * (ease(k, HOPS[0][0], HOPS[0][0] + HOPS[0][1]) - ease(k, HOME, THERE)) };
}

function moves(k: number): Pose {
  if (k < 6) return { blink: k === 3 || k === 4 };
  if (k < HOPS[0][0] - 2) return { face: 0, arms: both(.3, -.14) };
  if (k < SPLIT - 3) return { ...hopping(k), hold: counting(k) };
  if (k < SPLIT) {
    // The fifth: feet flying apart in the air.
    const t = span(k, SPLIT - 4, SPLIT);
    return { ...hopping(k), hold: (s, p, hands) => { const hop = p.pose.hop ?? 0; astride(.17 + (OPEN - .17) * t, 0, p.pose.dx! + SEAT)(s, p, hands); p.pose.hop = hop; return counting(k)(s, p, hands); } };
  }
  if (k < LEFT) {
    // Freeze. Not a finger moves.
    const jolt = k < SPLIT + 3 ? .08 : 0;
    const p = straddle(OPEN, .2 + jolt, 0, { face: 0, arms: both(.42, .1), blink: k === LEFT - 5 || k === LEFT - 4 });
    return { ...p, hold: (s, b, hands) => { p.hold!(s, b, hands); return counting(k)(s, b, hands); } };
  }
  if (k < SLIDE) {
    // Down at one foot, then at the other.
    const left = k < MID, side = k >= LEFT && k < MID ? 3 : k >= RIGHT && k < AHEAD ? 1 : 0;
    const at = -.16 * (ease(k, LEFT, LEFT + 4) - ease(k, MID - 2, MID + 3)) + .16 * (ease(k, RIGHT, RIGHT + 4) - ease(k, AHEAD - 2, AHEAD + 3));
    const arms: Arm[] = side ? [[-1, .06, .4, -.08], [1, .06, -.4, -.08]] : both(.42, .08);
    return straddle(OPEN, .2, at, { face: side as Face, arms, blink: k === (left ? LEFT + 7 : RIGHT + 7) });
  }
  if (k < STUCK) {
    // Which half? This one, that one; round go the arms, and apart creep the feet.
    const t = span(k, SLIDE, STUCK), a = (k - SLIDE) / 24 * Math.PI * 2, much = .4 + .6 * Math.min(1, t * 1.6), end = 1 - ease(k, STUCK - 8, STUCK);
    const sway = Math.sin(a) * much * end, turn = (k - SLIDE) / 12 * Math.PI * 2;
    const arms = ([-1, 1] as const).map((q): Arm => {
      const r = turn * q + (q > 0 ? Math.PI : 0);
      return [q, .3 + .14 * Math.cos(r) * end, 0, .1 * (1 - end) + .36 * Math.sin(r) * end];
    });
    // In little slips rather than one smooth slide.
    const slipped = (swing(span(t, 0, .25)) + swing(span(t, .33, .58)) + swing(span(t, .66, .92))) / 3;
    return straddle(OPEN + (WIDE - OPEN) * slipped, .2 + .4 * slipped, .24 * sway, { face: 0, lean: .15 * sway, arms });
  }
  // Stuck. A look at us.
  if (k < READY) return straddle(WIDE, .6, 0, { face: 0, arms: both(.44, .02), blink: (k >= STUCK + 11 && k < STUCK + 14) || (k >= STUCK + 18 && k < STUCK + 21) });
  if (k < PULL) return straddle(WIDE, .6, 0, { face: 0, arms: both(.3, -.2), blink: true });
  if (k < PULL + 4) {
    // Both feet at once!
    const t = smooth(span(k, PULL - 1, PULL + 3));
    const p = straddle(WIDE + (.17 - WIDE) * t, .6 * (1 - t), 0, { face: 0, arms: both(.34, -.2 + .5 * t) });
    return { ...p, hold: (s, b, hands) => { p.hold!(s, b, hands); b.pose.hop = (b.pose.hop ?? 0) + .2 * t; } };
  }
  if (k < LAND) return { dx: -SEAT, face: 0, hop: .14 + .4 * arc(k, PULL + 1, LAND), arms: both(.32, .3) };
  if (k < DONE) {
    // On the very line, up on tiptoe.
    const up = ease(k, LAND + 2, LAND + 8);
    return { dx: -SEAT, face: 0, hop: k < LAND + 2 ? -.08 : .14 * up, arms: both(.3 + .04 * up, .12 + .28 * up), blink: k >= LAND + 8 && k < DONE - 8, hold: twinkles(k) };
  }
  if (k < HOME) return { dx: -SEAT, face: 0, arms: both(.3, -.16) };
  if (k < THERE) return { dx: -SEAT * (1 - ease(k, HOME, THERE)), face: 3, hop: .3 * arc(k, HOME, THERE), arms: [[-1, .1, .34, -.14], [1, .1, -.34, -.14]] };
  return { face: k < THERE + 3 ? 0 : 1, hop: k < THERE + 2 ? -.08 : 0 };
}

export default {
  loop: LOOP,
  when: [],
  seats: [{ x: SEAT, y: 0, face: 1 }],
  least: 1,
  pose,
} satisfies Act;
