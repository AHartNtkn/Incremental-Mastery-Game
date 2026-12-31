/** A small moment on the pencil shop's Story Floor, ice dancing on it: up to one end, then one long glide on one leg with
 *  arms out like a swan, a slow spin like a pencil in a sharpener, a curl of shaving unwinding from them as they turn,
 *  slower and slower, and a grand bow... to the wall. A peek over the shoulder, there we are, and they bow again the right
 *  way round. */
import type { Dot, Solids } from "../../../../../src/life/draw";
import type { Act, Arm, Body, Face, Pose } from "../../../../../src/life/figure";
import { span, swing } from "../../../../../src/life/motion";

/** The frames at which things happen. */
const BACK = 8, THERE = 36, GLIDE = 44, SPIN = 98, SPUN = 150, BOW = 156, UP = 180, PEEK = 186, SEEN = 202, TURN = 208, AGAIN = 214, RISE = 244, HOME = 252, LOOP = 288;
/** From the seat: where the glide starts, at the floor's left end, and where it spins, right of the door. */
const LEFT = -1.6, RIGHT = 2;

const ease = (k: number, a: number, b: number) => swing(span(k, a, b));
function X(k: number) {
  if (k < BACK) return 0;
  if (k < GLIDE) return LEFT * ease(k, BACK, THERE);
  // One push, and all the rest of the way on it, slowing.
  if (k < SPIN) { const t = span(k, GLIDE, SPIN); return LEFT + (RIGHT - LEFT) * (1 - (1 - t) ** 1.8) ; }
  return RIGHT * (1 - ease(k, HOME, LOOP - 6));
}

/** The turns of the spin: each facing held longer than the one before. It ends facing the wall. */
const TURNS: [number, Face][] = [[SPIN, 0], [101, 1], [104, 2], [107, 3], [111, 0], [115, 1], [120, 2], [126, 3], [133, 0], [141, 1], [SPUN - 1, 2]];
/** How far round, in radians, never stopping between the facings. */
function turned(k: number) {
  if (k <= SPIN) return 0;
  for (let i = 1; i < TURNS.length; i++) if (k < TURNS[i][0]) return (i - 1 + (k - TURNS[i - 1][0]) / (TURNS[i][0] - TURNS[i - 1][0])) * Math.PI / 2;
  return (TURNS.length - 1) * Math.PI / 2;
}

/** Takes away the legs a kind stands on, to draw them as a dancer's. Gives their length. */
function unleg(s: Solids) {
  let h = 0;
  s.list = s.list.filter((q) => {
    if (q.colour !== BLACK) return true;
    if (q.kind === "cone" && q.axis === 2 && q.c[2] < .35) { h = Math.max(h, q.length); return false; }
    return !(q.kind === "ball" && q.r > .08 && q.hi[2] < .35);
  });
  return h;
}
const BLACK = "#38343f";
/** Half the width of the body, a little below the eyes. */
const wide = (s: Solids, z: number) => Math.max(.2, ...s.list.filter((q) => q.colour !== BLACK && q.lo[2] <= z && q.hi[2] >= z - .3).map((q) => Math.max(q.hi[0], -q.lo[0])));
const limb = (s: Solids, a: [number, number, number], b: [number, number, number], r = .075) => {
  for (let i = 0; i <= 10; i++) s.ball("black", a[0] + (b[0] - a[0]) * i / 10, a[1] + (b[1] - a[1]) * i / 10, a[2] + (b[2] - a[2]) * i / 10, r);
};
const foot = (s: Solids, x: number, y: number, z: number) => s.ball("black", x, y, z, .13, .75);

/** One leg straight down, the other raised out behind, `high` 0 to 1. */
function oneLeg(s: Solids, p: Body, high: number) {
  const h = unleg(s) || .4, w = wide(s, h + .5);
  limb(s, [.08, -.05, h + .05], [.08, -.05, .08]); foot(s, .13, -.08, .08);
  const tip: [number, number, number] = [-w - .12 - .3 * high, -.1, .1 + (h + .2) * high];
  limb(s, [-.12, -.05, h + .06], tip, .11); s.ball("black", tip[0] - .08, tip[1], tip[2] + .08, .15);
  p.pose.hop = 0;
}
/** A curtsy's legs: feet crossed, one toe pointed out to the side. */
function curtsy(s: Solids) {
  unleg(s);
  const w = wide(s, .8);
  limb(s, [.12, -.1, .35], [-.08, -.3, .08]); foot(s, -.12, -.32, .08);
  limb(s, [-.1, .05, .35], [w + .2, -.1, .07]); foot(s, w + .26, -.12, .08);
}

/** Swan's arms: out wide, the tips turned up, slowly beating. */
const wings = (lift: number, out = .48): Arm[] => [[-1, out, 0, lift], [1, out, 0, lift]];
const tips = (s: Solids, hands: [number, number, number][]) => { for (const [x, y, z] of hands) s.ball("black", x + Math.sign(x) * .08, y, z + .1, .07); };

/** An eye looking back over the shoulder, at the edge of the back of the head. */
function peek(s: Solids, p: Body, open: boolean): Dot[] {
  // A kind that draws its own eyes has no eyeline: near the top of it, then.
  const z = p.eyeline ?? .7 * Math.max(...s.list.map((q) => q.hi[2])), x = Math.round(wide(s, z) * 10) / 10 - .3, m: Dot[] = [];
  for (let i = -1; i <= 2; i++) for (let j = -1; j <= 2; j++) if (!((i === -1 || i === 2) && (j === -1 || j === 2))) m.push([x + i * .1 + .05, -.5, z + j * .142, open || j === 0 ? "#faf3e0" : "#a5626a"]);
  if (open) m.push([x + .15, -.5, z, "#2b2140"], [x + .15, -.5, z + .142, "#2b2140"]); else for (let i = 0; i < 3; i++) m.push([x + i * .1, -.5, z, "#2b2140"]);
  return m;
}

function pose(_seat: number, k: number): Pose {
  const p: Pose = { dx: X(k) };
  if (k < BACK) return { ...p, face: k < 4 ? 1 : 3 };
  // Back to the far end, on little steps.
  if (k < THERE) return { ...p, face: 3, step: Math.floor((k - BACK) / 3) % 4 };
  if (k < GLIDE) {
    // A breath in, and the arms open.
    const a = ease(k, THERE + 1, GLIDE);
    return { ...p, face: 0, blink: k >= THERE + 4, arms: wings(-.25 + .4 * a, .2 + .28 * a), hold: (s, _p, hands) => tips(s, hands) };
  }
  if (k < SPIN) {
    const high = ease(k, GLIDE, GLIDE + 10) - ease(k, SPIN - 7, SPIN), beat = .24 + .13 * Math.sin((k - GLIDE) * Math.PI / 16);
    return { ...p, face: 0, lean: .05 * high, blink: k > GLIDE + 14 && k < SPIN - 10, arms: wings(beat), hold: (s, body, hands) => { tips(s, hands); oneLeg(s, body, high); } };
  }
  if (k < BOW) {
    let face: Face = 2;
    for (const [at, f] of TURNS) if (k >= at) face = f;
    const fast = 1 - ease(k, SPIN + 8, SPUN);
    // Up on the toes, arms held close and high while it is fast, and let out as it slows.
    const arms: Arm[] = face % 2 ? [[-1, .06, .28, .1], [1, .1, -.36, .18]] : wings(.1 + .25 * fast, .46 - .2 * fast);
    return { ...p, face, hop: k < SPUN ? .06 + .06 * fast : 0, arms, hold: (s, _p, hands) => { if (!(face % 2)) tips(s, hands); } };
  }
  // The grand bow, down and up again, arms swept wide and low.
  const bow = (from: number, to: number, face: Face): Pose => {
    const down = k >= from + 5 && k < to - 4, part = k >= from + 2 && k < to - 1;
    const a = ease(k, from, from + 8) - ease(k, to - 7, to);
    return { ...p, face, sit: down, hop: down ? -.08 : part ? -.14 : 0, blink: down,
      // One hand swept up and away, the other laid across the middle.
      arms: a > .05 ? [[-1, .2 + .28 * a, 0, -.1 + .45 * a], [1, .2 - .42 * a, .34 * a, -.15]] : [], hold: (s, _p, hands) => { tips(s, hands); if (down) curtsy(s); } };
  };
  if (k < UP) return bow(BOW, UP, 2);
  if (k < TURN) {
    if (k < PEEK) return { ...p, face: 2 };
    // Over the shoulder... oh!
    return { ...p, face: 2, lean: k < SEEN ? .06 * ease(k, PEEK, PEEK + 5) : .06, hop: k >= SEEN ? .16 * Math.sin(Math.PI * span(k, SEEN, TURN)) : 0, hold: (s, body) => peek(s, body, k >= PEEK + 4 && !(k >= PEEK + 11 && k < PEEK + 13)) };
  }
  if (k < AGAIN) return { ...p, face: k < TURN + 3 ? 1 : 0 };
  if (k < RISE) return bow(AGAIN, RISE, 0);
  if (k < HOME) return { ...p, face: 0, blink: k === RISE + 3 };
  if (k < LOOP - 6) return { ...p, face: 3, step: Math.floor((k - HOME) / 3) % 4 };
  return { ...p, face: 1 };
}

const PALE = "#faf3e0", ICE = "#b0d3db", WOOD = "#e4bd83", LINE = "#8b5846", RED = "#e16052";
/** The line the glide leaves on the boards, fading from its start. */
function trail(_s: Solids, k: number): Dot[] {
  const m: Dot[] = [], from = LEFT + 3.7 * Math.max(0, Math.min(1, span(k, SPIN - 12, SPIN + 22)));
  if (k < GLIDE || k > SPIN + 22) return m;
  for (let x = from; x < X(Math.min(k, SPIN)) - .35; x += .1) m.push([x, -.1, 0, Math.round(x * 10) % 5 ? ICE : PALE]);
  return m;
}

/** How much of the shaving is out, 0 to 1: it unwinds with the turning, and winds itself away at the end. */
const out = (k: number) => turned(Math.min(k, SPUN)) / turned(SPUN) * (1 - ease(k, RISE, HOME + 14));
/** The shaving: a ribbon from the waist, winding wider and lower, to lie on the floor. `side`: the half behind them or
 *  before them. It stays where the spin was. */
const shaving = (side: -1 | 1) => (_s: Solids, k: number): Dot[] => {
  const m: Dot[] = [], n = Math.round(150 * out(k));
  // While they spin it swings round with them, and afterwards settles.
  const swung = turned(Math.min(k, SPUN)), settle = ease(k, SPUN - 16, SPUN + 4);
  for (let i = 0; i <= n; i++) {
    const t = i / 150, a = swung - t * 13 + 1.2, r = .5 + .85 * t, x = r * Math.cos(a), y = .55 * r * Math.sin(a);
    if ((y > 0 ? 1 : -1) !== side) continue;
    const z = Math.max(0, .75 - 1.3 * t) * (1 - .8 * settle) + .05 * (1 - t);
    m.push([x, y, z + .142, WOOD], [x, y, z, i % 9 < 5 ? RED : LINE]);
    // Its loose end curls over.
    if (i === n) for (let j = 0; j < 8; j++) { const b = j * .9; m.push([x + .17 * Math.cos(b) * (1 - j / 14), y, z + .15 + .17 * Math.sin(b) * (1 - j / 14), j % 3 ? WOOD : RED]); }
  }
  return m;
};

/** A twinkle beside the bows, and a start of surprise. */
function marks(_s: Solids, k: number): Dot[] {
  const m: Dot[] = [];
  const t = k - (AGAIN + 10);
  if (t >= 0 && t < 16) { const x = -.95, z = 1.7, far = t > 3 && t < 12 ? 2 : 1; m.push([x, 0, z, PALE]); for (let i = 1; i <= far; i++) m.push([x - i * .1, 0, z, PALE], [x + i * .1, 0, z, PALE], [x, 0, z + i * .142, PALE], [x, 0, z - i * .142, PALE]); }
  if (k >= SEEN && k < TURN + 2) for (const x of [.8, .9]) for (const j of [0, 2, 3, 4, 5]) m.push([x, 0, 1.6 + j * .142, "#c34a48"]);
  return m;
}

export default {
  loop: LOOP,
  when: [],
  seats: [{ x: 0, y: 0, face: 1 }],
  least: 1,
  pose,
  stand: [
    { x: 0, y: .03, draw: trail },
    { x: RIGHT, y: .05, draw: shaving(1) },
    { x: RIGHT, y: -.05, draw: shaving(-1) },
    { x: X, y: -.1, draw: marks },
  ],
} satisfies Act;
