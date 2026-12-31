/** A small moment at the pencil tower's awning: someone jumps up to pat each red stripe in turn, from the right, moving
 *  along a hop at a time, and each patted stripe dips and springs back. The last one they miss, three times, each jump
 *  bigger than the one before. A look left, a look right; off comes a shoe, and up it goes: the stripe dips at last, and
 *  the shoe comes down on their own head. They turn to us with it up there, put it on and stroll back. */
import type { Dot, V3 } from "../../../../../src/life/draw";
import type { Act, Arm, Face, Hold, Pose } from "../../../../../src/life/figure";
import { mod, span, swing } from "../../../../../src/life/motion";
import { px, stamp } from "../../../../../src/life/pixels";

const LOOP = 300;
const mix = (a: number, b: number, t: number) => a + (b - a) * t;
const ease = (k: number, a: number, b: number) => swing(span(k, a, b));

/** building.json's `at`, and the middles of the four red stripes (awning.png), from the building's middle. */
const SEAT = { x: 1.3, y: -.8 }, STRIPES = [1.6, .3, -1.05, -2.35];
/** How far right of a stripe they stand to pat it, and how near the awning they come. */
const BESIDE = .65, NEAR = -.3, THROW_X = -1.35;
/** The height on screen (y + z) of a patting hand. */
const PAT_UP = 2.2;

/** The awning's red stripes, left to right (STRIPES runs right to left), as awning.png has them: the first column of each from the building's middle, its width, and
 *  its rows from the top (row 91 of the picture, 16 pixels up), a letter a pixel. */
const RED: [col: number, rows: string[]][] = [
  [-26, ["deeeee", "deeeee", "deeeee", "dddddd", "...ggg"]],
  [-13, ["eeeeee", "eeeeee", "eeeeee", "ddddee", "..gggg"]],
  [0, ["eeeeeee", "eeeeeee", "eeeeeee", "eeeeeee", "......."]],
  [13, ["eeeeeee", "eeeeeee", "eeeeeee", "ddddddd", "ggg.ggg"]],
];
const CLOTH = { d: "#6f0f32", e: "#e16052", g: "#b4abc2" };

// ---- The story's frames. ----

/** Each jump: its first frame, how long, the stripe, and how far short of the awning it falls, in units. */
const JUMPS: [at: number, long: number, stripe: number, short: number][] = [
  [22, 18, 0, 0], [52, 18, 1, 0], [82, 18, 2, 0],
  [112, 16, 3, .8], [134, 18, 3, .55], [158, 22, 3, .3],
];
const LOOK = 182, BACK = 204, BEND = 212, UP = 222, WIND = 228, THROWN = 236, HIT = 243, BONK = 257, TAKE = 274, ON = 286;
/** The moves along the ground: from frame, to frame, x, y (from the building's middle), and how high the little hop. */
const MOVES: [a: number, b: number, x: number, y: number, hop: number][] = [
  [8, 20, STRIPES[0] + BESIDE, NEAR, .2],
  [40, 50, STRIPES[1] + BESIDE, NEAR, .3],
  [70, 80, STRIPES[2] + BESIDE, NEAR, .3],
  [100, 110, STRIPES[3] + BESIDE, NEAR, .3],
  [BACK, BEND, THROW_X, SEAT.y, 0],
  [ON + 1, LOOP - 1, SEAT.x, SEAT.y, 0],
];

function place(k: number) {
  let x = SEAT.x, y = SEAT.y, hop = 0, walking = false;
  for (const [a, b, to, toy, h] of MOVES) {
    if (k <= a) break;
    const t = h ? swing(span(k, a, b)) : Math.min(1, span(k, a, b));
    walking = !h && k < b;
    hop = h * Math.sin(Math.PI * Math.min(1, span(k, a, b)));
    x = mix(x, to, t); y = mix(y, toy, t);
  }
  return { x, y, hop, walking };
}

/** How far through a jump, and which. */
const jumping = (k: number) => JUMPS.find(([a, long]) => k >= a && k < a + long);
const air = (t: number) => Math.sin(Math.PI * t) ** .8;

/** How many pixels a stripe is down. */
function dip(i: number, k: number) {
  for (const [a, long, stripe, short] of JUMPS) {
    const at = a + long / 2 - 1;
    if (!short && stripe === i && k >= at && k < at + 8) return 1;
  }
  return i === 3 && k >= HIT && k < HIT + 12 ? (k < HIT + 5 ? 2 : k < HIT + 8 ? 0 : 1) : 0;
}

const stripes = (k: number): Dot[] => RED.flatMap(([col, rows], n) => {
  const down = dip(3 - n, k);
  return down ? stamp(rows, CLOTH, col, 16 - down) : [];
});

// ---- The shoe. ----

const SHOE_INK = { k: "#230820", b: "#3d6db5", l: "#7bb4e0", w: "#faf3e0" };
const SHOES = [
  [".kkk....", ".kwbk...", ".klbkk..", "kbbbbblk", "wwwwwwww"],
  [".kww", "kkbw", "kbbw", "kblw", ".kbw", ".kbw", ".kkw", "..kw"],
  ["wwwwwwww", "klbbbbbk", "..kkblk.", "...kbwk.", "....kkk."],
  ["wk..", "wkk.", "wbk.", "wbk.", "wlbk", "wbbk", "wbkk", "wkk."],
];
/** The shoe with its middle at (x, up), up being its height on screen from the feet. */
const shoe = (x: number, up: number, turn = 0): Dot[] => {
  const rows = SHOES[mod(turn, 4)];
  return stamp(rows, SHOE_INK, Math.round(x * 10 - rows[0].length / 2), Math.round(up * 7.07 + rows.length / 2) - 1);
};

const SHINE = "#faf3e0", GOLD = "#ffeea2";

const worn = (k: number): Hold => (s, p, hands) => {
  const dots: Dot[] = [], at = place(k);
  // Their shadow stops at the wall.
  s.floor = [-3, 3, -3, -at.y];
  const top = Math.max(...s.list.map((q) => q.hi[2])), [sx, sy, sz] = hands[0];
  // The foot without its shoe shows a white sock.
  const feet = s.list.filter((q) => q.kind === "ball" && q.r === .13 && q.c[2] < .35).map((q) => (q as { c: V3 }).c);
  const foot: V3 = feet.sort((a, b) => a[0] - b[0])[0] ?? [-.17, 0, .08];
  const bare = k >= UP && k < ON;
  if (bare) {
    s.ball("white", foot[0], foot[1] - .04, foot[2] + .02, .15, .8);
    s.cyl("white", foot[0], foot[1], foot[2], .09, .25);
  }
  /** The arm, from the shoulder to the hand. */
  const reach = ([x, y, z]: V3) => {
    for (let i = 0; i < 9; i++) s.ball("black", mix(sx, x, i / 8), mix(sy, y, i / 8), mix(sz, z, i / 8), .075);
    s.ball("black", x, y, z, .11);
  };
  const down: V3 = [sx + Math.sign(sx || -1) * .12, sy, sz - .32];
  const toward = (to: V3, t: number) => reach([mix(down[0], to[0], t), mix(down[1], to[1], t), mix(down[2], to[2], t)]);
  const jump = jumping(k);
  // The stripe's bottom edge, from their feet.
  const cloth = PAT_UP - at.y;
  if (jump) {
    const [a, long] = jump, t = span(k, a, a + long), h = Math.min(1, air(t) * 1.3);
    toward([sx - .27, sy, sz + .47], h);
    // Pat: two little strokes beside the hand.
    if (!jump[3] && k >= a + long / 2 - 1 && k < a + long / 2 + 5) {
      const x = sx - .27, z = sz + .47;
      for (const d of [.22, .32]) dots.push([x - d, sy, z + d * .5, SHINE], [x + d * .4, sy, z + d * 1.5, SHINE]);
    }
    return dots;
  }
  // Where the shoe is held, high and toward the stripe.
  const high: V3 = [sx - .3, sy, sz + .42], low: V3 = [foot[0] - .12, foot[1], .3];
  if (k >= BEND && k < UP) {
    toward(low, ease(k, BEND, BEND + 6));
    if (k >= UP - 3) dots.push(...shoe(low[0], low[2]));
  } else if (k >= UP && k < THROWN) {
    const t = ease(k, UP, UP + 6), back = ease(k, WIND, THROWN - 2) * (1 - ease(k, THROWN - 2, THROWN));
    const hand: V3 = [mix(low[0], high[0], t) + .7 * back, sy, mix(low[2], high[2], t) - .1 * back];
    reach(hand);
    dots.push(...shoe(hand[0] - .05, hand[2] + .22));
  } else if (k >= THROWN && k < TAKE) {
    toward([sx - .45, sy, sz + .15], 1 - ease(k, THROWN + 8, THROWN + 16));
    // Up to the stripe, off it, and down on their own head.
    const hitX = STRIPES[3] - at.x, hitUp = cloth - .1, rest = top + .12;
    if (k < HIT) {
      const t = span(k, THROWN, HIT);
      dots.push(...shoe(mix(high[0] - .05, hitX, t), mix(high[2] + .22, hitUp, t) + .35 * Math.sin(Math.PI * t), Math.floor((k - THROWN) / 2)));
    } else if (k < BONK) {
      const t = span(k, HIT, BONK);
      dots.push(...shoe(mix(hitX, 0, t), mix(hitUp, rest, t * t) + .7 * Math.sin(Math.PI * t), 3 - Math.floor((k - HIT) / 3)));
      if (k < HIT + 4) for (const [dx, dz] of [[-.55, .1], [.55, .1], [-.45, .45], [.45, .45], [0, .55]]) dots.push([hitX + dx, 0, hitUp + dz, GOLD], [hitX + dx * 1.3, 0, hitUp + dz * 1.3, SHINE]);
    } else {
      const t = span(k, BONK, BONK + 7), bounce = t < 1 ? .3 * Math.sin(Math.PI * t) : 0;
      dots.push(...shoe(0, rest + bounce));
      if (k < BONK + 6) for (const q of [-1, 1]) for (const d of [.5, .65]) dots.push([q * d, 0, top, GOLD], [q * d * .9, 0, top + d * .5, GOLD]);
    }
  } else if (k >= TAKE && k < ON) {
    // Down from their head to their foot.
    const up = ease(k, TAKE, TAKE + 3), t = ease(k, TAKE + 3, ON - 4);
    const head: V3 = [sx * .5, sy, top - .05], hand: V3 = [mix(head[0], low[0], t), mix(head[1], low[1], t), mix(head[2], low[2], t)];
    toward(hand, up);
    if (k < ON - 3) dots.push(...shoe(mix(0, hand[0], up), mix(top + .12, hand[2] + .1, t)));
    else dots.push(...shoe(foot[0], foot[2] + .1));
  } else toward(down, 0);
  return dots;
};

function pose(_i: number, k: number): Pose {
  const at = place(k), jump = jumping(k);
  // The other arm hangs; the first is drawn by `worn`, from its shoulder.
  let face: Face = 2;
  const p: Pose = { dx: at.x - SEAT.x, dy: at.y - SEAT.y, hop: at.hop, hold: worn(k), blink: [4, 5, 130, 131, 196, 197, 262, 263, 270, 271].includes(k) };
  if (at.walking) { face = k > ON ? 1 : 3; p.step = Math.floor(k / 3) % 4; }
  if (k >= LOOK && k < BACK) {
    face = k < LOOK + 4 ? 2 : k < LOOK + 13 ? 3 : k < LOOK + 22 ? 1 : 2;
    p.blink = k === LOOK + 8 || k === LOOK + 17;
  }
  if (k >= BEND && k < UP) { face = 0; p.lean = -.12 * (ease(k, BEND, BEND + 6)); }
  if (k >= UP && k < HIT + 2) face = 0;
  if (k >= UP && k < THROWN) p.lean = .08 * ease(k, WIND, THROWN - 2) - .12 * (1 - ease(k, UP, UP + 6));
  if (k >= THROWN && k < HIT) p.lean = -.07;
  if (k >= HIT + 2 && k <= ON) face = 0;
  if (k >= BONK && k < BONK + 4) p.blink = true;
  if (k >= TAKE + 6 && k < ON) p.lean = -.1 * ease(k, TAKE + 6, ON - 4);
  p.face = face;
  p.arms = [[face === 2 ? 1 : -1, 0, 0, 0], [face === 2 ? -1 : 1, .12, 0, -.32] as Arm];
  if (jump) {
    // Every kind jumps just as high as brings its hand to the awning, or so much short of it.
    const [a, long, , short] = jump, h = air(span(k, a, a + long)), hold = p.hold!;
    p.hold = (s, body, hands) => {
      body.pose.hop = h * Math.max(.12, PAT_UP - at.y - (hands[0][2] + .47) - short);
      return hold(s, body, hands);
    };
    p.hop = 0;
  }
  return p;
}

export default {
  loop: LOOP, when: [],
  seats: [{ x: 0, y: 0, face: 2 }], least: 1,
  pose,
  // The awning's own stripes, drawn again a little lower when patted. Its point is the building's middle at the ground.
  stand: [{ x: -SEAT.x, y: -SEAT.y, needs: "awning", draw: (_s, k) => stripes(k) }],
} satisfies Act;
