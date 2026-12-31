/** Feed the snail, on the roof of the flowerpot castle. One fetches from the Snail Salad Patch: a tiddly leaf first (the
 *  friend shakes their head), then a whopper, carried proudly past the great snail, whose eyes go with it all the way.
 *  The friend calls; the snail stretches, and stretches, the picker inching backward with the leaf, until it takes it
 *  and over they go, bump, onto the grass. It munches, they giggle. */
import type { Dot, Solids, V3 } from "../../../../../src/life/draw";
import type { Act, Arm, Body, Face, Pose } from "../../../../../src/life/figure";
import { mod, span, swing } from "../../../../../src/life/motion";
import { px, spot, stamp } from "../../../../../src/life/pixels";
import { snail, type SnailPose } from "./great-snail@perimeter.1";

const LOOP = 384;
const ease = (k: number, a: number, b: number) => swing(span(k, a, b));
/** 0, eased up from a to b, held, and back down from c to d. */
const bump = (k: number, a: number, b: number, c: number, d: number) => ease(k, a, b) - ease(k, c, d);
const mix = (a: number, b: number, t: number) => a + (b - a) * t;
const clamp = (v: number, a: number, b: number) => Math.min(b, Math.max(a, v));
/** Eased through [frame, value] pairs. */
function path(keys: [number, number][], k: number): number {
  let i = 0;
  while (i < keys.length - 2 && k >= keys[i + 1][0]) i++;
  return mix(keys[i][1], keys[i + 1][1], ease(k, keys[i][0], keys[i + 1][0]));
}

// Places are the building's own x and y; this is where the activity's middle is there, and the roof lawn's height.
const OX = 1, OY = 3, ROOF = 2.68;
const SEATS: { x: number; y: number; face: Face }[] = [{ x: 2.7 - OX, y: 4.3 - OY, face: 3 }, { x: .35 - OX, y: 1.5 - OY, face: 0 }];
/** The great snail, as in building.json. */
const SNAIL = { x: -.8, y: 5.35, z: 2.6 };

/** When: off to the bed, the little leaf, the big one out, the walk back, the offer, the snail has it, gone, up again. */
const GO = 18, BED = 72, TINY = 82, TOSS = 106, PULL = 122, OUT = 136, MARCH = 150, THERE = 214, GRAB = 286, GONE = 352, RISE = 350, HOME = 378;

// Where the picker is.
const PICK_X: [number, number][] = [[GO, 2.7], [BED, -2.4], [MARCH, -2.4], [THERE, 3], [232, 3.05], [240, 3.5], [250, 3.5], [258, 4], [268, 4], [278, 4.6], [GRAB, 4.6], [GRAB + 14, 3.95], [RISE + 12, 3.95], [HOME, 2.7]];
const PICK_Y: [number, number][] = [[GO, 4.3], [BED, 3.95], [MARCH, 3.95], [MARCH + 16, 4.25], [THERE, 4.3], [GRAB, 4.3], [GRAB + 14, 2.6], [RISE, 2.6], [RISE + 14, 4.2], [HOME, 4.3]];
const pickX = (k: number) => path(PICK_X, k), pickY = (k: number) => path(PICK_Y, k);

/** How far the snail reaches: in three long pulls, the last the longest, and slowly home again with its mouth full. */
const stretch = (k: number) => path([[208, 0], [228, .35], [232, .35], [246, .8], [250, .8], [264, 1.3], [268, 1.3], [GRAB - 2, 1.7], [GRAB + 10, 1.75], [GONE + 8, 0]], k);
const low = (k: number) => .15 * bump(k, 208, 226, 330, 356);
/** The snail's mouth, building x and height above the lawn. */
const mouthAt = (k: number): [number, number] => [1.6 + stretch(k), SNAIL.z + 1.23 - ROOF - low(k)];

// ---- the leaf

// A frilly lettuce leaf, wider than a face, with a pale rib and veins.
const BIG = [
  ".....oo.....",
  "..oooLLooo..",
  ".oLLLLcLLLo.",
  ".oLcLLcLLLo.",
  "oLLLcLcLLcgo",
  "oLLLLccLcLgo",
  ".oLcLLccLgo.",
  "oLLLcLcLgggo",
  "oLLLLccggggo",
  ".oLLLcgggoo.",
  "..oggcgggo..",
  "...oocooo...",
  ".....c......",
  ".....s......",
];
const SMALL = [
  "..oo..",
  ".oLLo.",
  "oLcLgo",
  "oLLcgo",
  ".ocgo.",
  "..s...",
];
const GREEN = { o: "#2d514a", L: "#a5da74", g: "#72a759", c: "#faf3e0", s: "#436156" };

/** A leaf with its middle at p. `eaten` from 0 to 1 takes round bites out of it from the left. */
function leaf(rows: string[], [x, y, z]: V3, eaten = 0): Dot[] {
  const [c, r] = spot([x, y, z]), w = rows[0].length, h = rows.length, dots: Dot[] = [];
  const left = c - (w >> 1), top = r + (h >> 1), edge = eaten * (w + 2);
  rows.forEach((row, j) => [...row].forEach((q, i) => {
    if (!(q in GREEN)) return;
    // The bitten edge is scalloped.
    const front = edge - [0, 1, 1.6, 1, 0][j % 5];
    if (eaten > 0 && i < front) return;
    const colour = eaten > 0 && i < front + 1 ? "#ffeea2" : GREEN[q as keyof typeof GREEN];
    dots.push(px(left + i, top - j, colour, y));
  }));
  return dots;
}

/** A thin stalk, pixel by pixel. */
function stalk(a: V3, b: V3): Dot[] {
  return Array.from({ length: 9 }, (_, i): Dot => [mix(a[0], b[0], i / 8), mix(a[1], b[1], i / 8), mix(a[2], b[2], i / 8), "#436156"]);
}

/** What the picker holds at frame k. */
function held(k: number, s: Solids, p: Body, hands: V3[]): Dot[] {
  if (!hands.length || k >= GRAB) return [];
  const h = hands[0];
  if (k >= TINY && k < TOSS + 8) {
    // The tiddly one: up for a look, and tossed back over the edge of the bed.
    const t = clamp((k - TOSS) / 8, 0, 1);
    return leaf(SMALL, [h[0] + .05 + .5 * t, h[1] - .2, h[2] + .25 + .7 * t * (1 - t) * 2 - .8 * t * t]);
  }
  if (k < PULL) return [];
  // The big one: comes up out of the bed to one side, is carried high like a banner, then held out to the snail.
  const rise = ease(k, PULL, OUT), offer = ease(k, THERE, THERE + 14), turn = p.face === 3 ? -1 : 1;
  const high: V3 = [h[0] + turn * (p.face === 0 ? .4 : .2), h[1] - .15, h[2] + mix(-.2, .7, rise)];
  const out: V3 = [-.9, -.1, 1.3 + .04 * Math.sin(k / 3) * bump(k, 268, 274, 280, GRAB)];
  const at: V3 = [mix(high[0], out[0], offer), mix(high[1], out[1], offer), mix(high[2], out[2], offer)];
  return [...stalk(h, [at[0] - (offer > .5 ? -.15 : .05), at[1], at[2] - .5]), ...leaf(BIG, at)];
}

// ---- the two

const arm = (side: -1 | 1, out: number, forward: number, up: number): Arm => [side, out, forward, up];
const both = (out: number, forward: number, up: number): Arm[] => [arm(-1, out, forward, up), arm(1, out, forward, up)];

/** Little strokes of laughter by a head, now on one side and now on the other. */
function giggles(k: number, p: Body, from: number): Dot[] {
  const dots: Dot[] = [], z = p.eyeline ?? 1.5;
  for (let t = from, n = 0; t < GONE - 6; t += 11, n++) {
    const a = (k - t) / 12;
    if (a < 0 || a >= 1) continue;
    const q = n % 2 ? 1 : -1, [c, r] = spot([q * .65, -.4, z + .35 + .35 * a]);
    dots.push(...stamp(q > 0 ? ["..a", ".a.", "...", "aa."] : ["a..", ".a.", "...", ".aa"], { a: "#faf3e0" }, c - 1, r + 2, -.4));
  }
  return dots;
}

function picker(k: number): Pose {
  const p: Pose = { dx: pickX(k) - SEATS[0].x - OX, dy: pickY(k) - SEATS[0].y - OY, blink: mod(k - 7, 61) < 2 };
  p.hold = (s, b, hands) => [...held(k, s, b, hands), ...(k >= GRAB + 16 ? giggles(k, b, GRAB + 20) : [])];
  if (k < GO) return p;
  if (k < BED) { p.step = Math.floor(k / 3) % 4; p.face = 3; return p; }
  if (k < MARCH) {
    p.face = 0;
    // Down among the lettuces: one quick dip for a little one, a long heave for the big one.
    p.sunk = .3 * bump(k, BED + 2, TINY, TINY + 2, TINY + 10) + .42 * bump(k, TOSS + 4, TOSS + 12, PULL, PULL + 8);
    if (k < TINY) p.arms = both(-.05, .35, mix(0, -.32, ease(k, BED, TINY)));
    else if (k < TOSS + 8) {
      p.arms = [arm(1, .2, .2, mix(-.3, .1, ease(k, TINY, TINY + 10)))];
      p.blink = k >= TINY + 16 && k < TINY + 19;
    } else if (k < PULL) {
      // A tug, and another.
      p.arms = both(-.05, .35, -.32 + .1 * Math.max(0, Math.sin((k - TOSS - 8) / 8 * Math.PI * 2)));
      p.blink = true;
    } else {
      const up = ease(k, PULL, OUT);
      p.arms = [arm(1, .3 * up + .05, .15, mix(-.3, .34, up))];
      p.hop = .25 * Math.sin(Math.PI * clamp((k - OUT + 4) / 12, 0, 1));
      p.blink = k >= OUT + 4;
    }
    return p;
  }
  if (k < THERE) {
    // Proud: slow high steps, chin up, eyes shut now and then with the glory of it.
    p.face = 1; p.step = Math.floor(k / 4) % 4;
    p.arms = [arm(-1, .1, .34, .3)];
    p.hop = .07 * Math.abs(Math.sin((k - MARCH) / 8 * Math.PI)) * bump(k, MARCH, MARCH + 8, THERE - 8, THERE);
    p.blink = mod(k - MARCH, 32) >= 22;
    return p;
  }
  if (k < GRAB) {
    p.face = 3;
    p.arms = [arm(1, .05, .42, .08)];
    // Inching back, then up on tiptoe at the very end.
    for (const [a, b] of [[232, 240], [250, 258], [268, 278]]) if (k >= a && k < b) p.step = Math.floor(k / 2) % 4;
    p.hop = .1 * bump(k, 276, 280, 282, GRAB);
    return p;
  }
  if (k < RISE) {
    // Over backward: up come the arms, down with a bump, and round to us to laugh.
    const t = clamp((k - GRAB) / 12, 0, 1);
    p.hop = .55 * Math.sin(Math.PI * t) + .06 * Math.max(0, Math.sin((k - GRAB - 12) / 6 * Math.PI)) * bump(k, GRAB + 11, GRAB + 12, GRAB + 16, GRAB + 18);
    p.sit = k >= GRAB + 6;
    p.face = k < GRAB + 12 ? 3 : 0;
    if (k < GRAB + 14) { p.arms = both(.3, .05, mix(.08, .35, bump(k, GRAB, GRAB + 6, GRAB + 10, GRAB + 14))); p.blink = k >= GRAB + 12; }
    else {
      const g = bump(k, GRAB + 14, GRAB + 22, RISE - 10, RISE);
      p.lean = .09 * g * Math.sin((k - GRAB) / 16 * Math.PI * 2);
      p.arms = both(-.18 * g, .24, -.24 + .08 * g);
      p.blink = mod(k - GRAB, 30) < 22;
    }
    return p;
  }
  // Up, round the corner of the strawberries, and back to where it began.
  if (k < HOME) { p.step = Math.floor(k / 3) % 4; p.face = k < RISE + 12 ? 2 : 3; }
  return p;
}

/** Notes of the call, sailing up to the snail. */
function call(k: number): Dot[] {
  const dots: Dot[] = [];
  for (const t of [200, 212, 232, 250, 268]) {
    const a = (k - t) / 16;
    if (a < 0 || a >= 1) continue;
    const [c, r] = spot([.55 + .9 * a, -.3, 1.6 + 1.3 * a]);
    dots.push(...stamp(["..ooo.", "..oaao", "..oaoa", ".ooao.", "oaaao.", "oaaao.", ".ooo.."], { o: "#4d2b73", a: a < .75 ? "#ffeea2" : "#c8c1c8" }, c, r, -.3));
  }
  return dots;
}

function friend(k: number): Pose {
  const p: Pose = { blink: mod(k - 33, 57) < 2 };
  p.hold = (_s, b) => [...call(k), ...(k >= GRAB + 6 ? giggles(k, b, GRAB + 8) : [])];
  if (k < GO + 6) {
    // "Off you go, the lettuces are over there."
    const a = bump(k, 2, 10, GO, GO + 6);
    p.arms = [arm(-1, mix(.05, .42, a), .1, mix(-.3, .12, a))];
  } else if (k < TINY) p.face = k >= 40 ? 3 : 0;
  else if (k < TOSS + 10) {
    // That little thing? No, no. Then: that big!
    p.face = 0;
    const no = bump(k, TINY + 6, TINY + 10, TOSS - 4, TOSS);
    p.lean = .1 * no * Math.sin((k - TINY) / 10 * Math.PI * 2);
    const wide = bump(k, TOSS - 6, TOSS, TOSS + 6, TOSS + 10);
    if (wide > 0) p.arms = both(mix(.05, .45, wide), .08, mix(-.3, 0, wide));
  } else if (k < OUT) p.face = 3;
  else if (k < 196) {
    // Claps for the whopper, and watches it go by.
    p.face = k < MARCH + 8 ? 3 : k < 176 ? 0 : 1;
    const c = bump(k, OUT, OUT + 6, MARCH, MARCH + 8);
    if (c > 0) { p.face = 0; p.arms = both(mix(.05, -.2 + .18 * Math.abs(Math.sin((k - OUT) / 8 * Math.PI)), c), .24, mix(-.3, -.05, c)); p.hop = .1 * c * Math.abs(Math.sin((k - OUT) / 12 * Math.PI)); }
  } else if (k < GRAB) {
    // "Yoo-hoo! Snail!" Hands round the mouth, then beckoning it on.
    p.face = 1;
    const up = bump(k, 196, 204, GRAB - 6, GRAB);
    const beck = k >= 222 ? .14 * Math.sin((k - 222) / 18 * Math.PI * 2) : 0;
    p.arms = [arm(-1, .05, mix(.05, .36 + beck * .5, up), mix(-.3, .14 + beck, up)), arm(1, .05, mix(.05, .3, up), mix(-.3, .04, up))];
    p.hop = .08 * (bump(k, 198, 203, 203, 208) + bump(k, 228, 233, 233, 238));
    p.dx = .12 * up;
  } else if (k < GONE + 6) {
    // Doubled up: rocking, a little bounce, hands on tummy.
    p.face = k < GRAB + 6 ? 1 : 0;
    const g = bump(k, GRAB + 4, GRAB + 12, GONE - 6, GONE + 6);
    p.lean = -.11 * g * Math.sin((k - GRAB - 4) / 20 * Math.PI * 2);
    p.hop = .07 * g * Math.abs(Math.sin((k - GRAB) / 10 * Math.PI));
    p.arms = both(mix(.05, -.2, g), .24 * g, -.3 + .06 * g);
    p.blink = g > .3 && mod(k - GRAB, 34) < 25;
  }
  return p;
}

// ---- the snail, and what it takes

/** Where the leaf is, in the building's x and above the lawn: in the picker's hands, seen from the snail. */
function leafSeen(k: number): [number, number] {
  if (k < PULL) return [pickX(k), .6];
  if (k < THERE) return [pickX(k) + (k < MARCH ? .7 : .8), mix(1.2, 2.2, ease(k, PULL, OUT))];
  return [mix(pickX(k) + .8, pickX(k) - .9, ease(k, THERE, THERE + 14)), mix(2.2, 1.3, ease(k, THERE, THERE + 14))];
}

function snailAt(k: number): SnailPose {
  const s = stretch(k), [lx, lz] = leafSeen(Math.min(k, GRAB));
  // Its eyes wake to the lettuces stirring, never leave the leaf, and close over the taste of it.
  const see = bump(k, BED + 4, BED + 18, GRAB, GRAB + 8), want = bump(k, PULL + 4, OUT, GRAB, GRAB + 8);
  const bliss = bump(k, GRAB + 14, GRAB + 22, GONE + 2, GONE + 12);
  const eye = (base: number, late: number) => {
    const dx = lx - (base + s);
    const blink = bump(k, 40 + late, 43 + late, 44 + late, 48 + late) + bump(k, 368 + late, 371 + late, 372 + late, 376 + late);
    return {
      lean: clamp(dx / 6, -.45, .45) * see,
      tall: .3 * want + .1 * bump(k, OUT - 2, OUT + 2, OUT + 8, OUT + 14),
      look: [clamp(dx / 1.2, -1, 1) * see, clamp((lz - 1.6) / .7, -.7, 1) * want - .5 * see * (1 - want)] as [number, number],
      shut: Math.min(1, blink + bliss),
    };
  };
  // Open for it, snap, and then slow happy chewing.
  const open = bump(k, 272, GRAB - 2, GRAB - 1, GRAB + 2);
  const chew = bump(k, GRAB + 6, GRAB + 12, GONE, GONE + 6) * (.3 - .3 * Math.cos((k - GRAB) / 14 * Math.PI * 2));
  return {
    breath: .5 - .5 * Math.cos(2 * Math.PI * k / 48),
    stretch: s, low: low(k),
    mouth: Math.max(open, chew, .25 * bump(k, OUT, OUT + 8, MARCH, MARCH + 6)),
    eyes: [eye(.95, 0), eye(1.9, 3)],
  };
}

/** The leaf once it is the snail's: drawn in bite by bite. */
function munched(k: number): Dot[] {
  if (k < GRAB || k >= GONE) return [];
  const [, mz] = mouthAt(k), eaten = path([[GRAB + 12, 0], [308, .15], [318, .15], [324, .34], [334, .34], [340, .52], [346, .52], [GONE, 1.05]], k);
  const dots = leaf(BIG, [0, 0, mz + .2 + .05 * Math.sin((k - GRAB) / 14 * Math.PI * 2)], eaten);
  // Crumbs at each bite.
  for (const t of [304, 320, 336, 348]) {
    const c = (k - t) / 9;
    if (c > 0 && c < 1) for (const [u, v] of [[-.3, .2], [.15, -.1], [.45, .35]]) dots.push([u * (.5 + c), 0, mz + v * c - .9 * c * c, "#98ca6c"]);
  }
  return dots;
}

function pose(i: number, k: number): Pose {
  k = mod(k, LOOP);
  return i === 0 ? picker(k) : friend(k);
}

const leafX = (k: number) => {
  const t = mod(k, LOOP), [mx] = mouthAt(t);
  return mx + mix(.4, .1, ease(t, GRAB + 12, GONE)) - OX;
};

export default {
  loop: LOOP,
  when: ["morning", "lunch"],
  instead: "great-snail@perimeter.1",
  seats: SEATS,
  least: 2,
  pose,
  stand: [
    { x: SNAIL.x - OX + .5, y: SNAIL.y - OY, draw: (s, k) => snail(s, snailAt(mod(k, LOOP)), [-.5, 0, SNAIL.z - ROOF]) },
    { x: leafX, y: 4.24 - OY, draw: (_s, k) => munched(mod(k, LOOP)) },
  ],
} satisfies Act;
