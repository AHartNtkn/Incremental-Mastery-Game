/** A small moment at the toss house: somebody winds up an enormous throw at hole 3, and the little flap behind it spits the
 *  bag straight back in a lazy arc on to their head, where it stays. They look under their arm, behind them, on tiptoe into
 *  the hole, far off to the horizon: everywhere but up. They shrug, walk back, and it slides off into their hand. Oh! */
import type { Dot, Solids, V3 } from "../../../../../src/life/draw";
import type { Act, Arm, Body, Face, Pose } from "../../../../../src/life/figure";
import { span, swing } from "../../../../../src/life/motion";

const LOOP = 300;
const mix = (a: number, b: number, t: number) => a + (b - a) * t;
/** A value that rests between moves: each [from, to, value] is eased to from the one before. */
const track = (k: number, start: number, moves: [from: number, to: number, value: number][]) => {
  let v = start;
  for (const [a, b, to] of moves) if (k > a) v = mix(v, to, swing(span(k, a, b)));
  return v;
};

/** The frames at which things happen. */
const WIND = 36, WHIP = 80, GONE = 92, SPIT = 106, BONK = 132, SLIP = 278, CAUGHT = 286;

/** Where they stand: at the seat, then well to the left of hole 3, then nearer it to peer in, and back. */
const X = (k: number) => track(k, 0, [[10, 30, -1.2], [184, 198, -.65], [212, 222, -.9], [254, 276, 0]]);
const walking = (k: number) => (k >= 10 && k < 30) || (k >= 184 && k < 198) || (k >= 212 && k < 222) || (k >= 254 && k < 276);

/** Hole 3 as targets.png has it, from the seat: its middle's height on screen, in units. */
const HOLE = 13 / 7.07;

// ---- The bag ----

const RED = "#d9483f", TIE = "#f9cc69";
/** A fat floppy bag with its foot at (x, y, z), squashed `flat` 0 to 1, shrunk `size` as it goes through. */
function bag(s: Solids, [x, y, z]: V3, flat = 0, size = 1): Dot[] {
  const r = .33 * size * (1 + .2 * flat), tall = .8 - .3 * flat, mid = z + r * tall;
  s.ball(RED, x, y, mid, r, tall);
  // its two corners, and the twine about its neck
  for (const q of [-1, 1]) s.ball(RED, x + q * r * .85, y, mid - r * tall * .45, r * .42);
  if (size < .7) return [];
  s.ball(TIE, x + .03, y, mid + r * tall, .09);
  // and a pale seam along its foot, to part it from a head of its own colour
  return [-2, -1, 0, 1, 2].map((i): Dot => [x + i * .1, y - r, mid - r * tall * .55, "#faf3e0"]).concat([[x, y - r, mid + .05, TIE]]);
}

/** A mark in cream with a shadow of ink, so that it shows on the wall and on the awning. */
const sign = (rows: string[], x: number, z: number): Dot[] => [1, 0].flatMap((under) => rows.flatMap((row, j) => [...row].flatMap((c, i): Dot[] =>
  c === "#" ? [[x + (i + under) * .1, -.5, z - (j + under) * .141, under ? "#2b2140" : "#faf3e0"]] : [])));

// ---- The arms that pose() can't give, drawn from the shoulder. ----

function limb(s: Solids, a: V3, b: V3) {
  for (let i = 0; i < 9; i++) s.ball("black", mix(a[0], b[0], i / 8), mix(a[1], b[1], i / 8), mix(a[2], b[2], i / 8), .075);
}
/** The throwing arm's angle, from straight ahead and up: two great windmills, a long pull back, and whip. */
const swingAt = (k: number) => track(k, -1.35, [[WIND, 48, Math.PI * .5 - .1], [48, 66, Math.PI * 2.5], [66, 76, Math.PI * 3.12], [WHIP, WHIP + 5, Math.PI * 2.15], [96, 104, Math.PI * 1.65]]);
const throwing = (k: number) => k >= WIND && k < 104;

/** The top of whoever it is, without their arms. */
const topOf = (s: Solids) => Math.max(...s.list.filter((q) => !(q.kind === "ball" && q.r === .075)).map((q) => q.hi[2]));

const hold = (k: number) => (s: Solids, p: Body, hands: V3[]): Dot[] => {
  const dots: Dot[] = [], dx = X(k), top = topOf(s), [hx] = p.at(top);
  const head: V3 = [hx, -.02, top - .03];
  if (throwing(k)) {
    const [x, y, z] = hands[0], a = swingAt(k), r = .55;
    const hand: V3 = [x + Math.cos(a) * r, y - .06, z + Math.sin(a) * r];
    limb(s, [x, y, z], hand);
    if (k < WHIP + 3) dots.push(...bag(s, [hand[0], hand[1] - .1, hand[2] - .2]));
  }
  // Out of their hand and into the hole.
  const from: V3 = [.55, -.4, 1.45], hole = (y: number): V3 => [-dx, y, HOLE - y - .17];
  if (k >= WHIP + 3 && k < GONE) {
    const t = span(k, WHIP + 3, GONE), to = hole(-.4);
    const at: V3 = [mix(from[0], to[0], t), -.4, mix(from[2], to[2], t) + .35 * Math.sin(Math.PI * t)];
    dots.push(...bag(s, at, 0, mix(1, .65, t)));
    for (let i = 1; i < 4; i++) dots.push([at[0] - .28 - .17 * i, -.4, at[2] + .12 - .03 * i, "#faf3e0"]);
  }
  // Back out, ever so gently, and down on to their head.
  if (k >= SPIT && k < BONK) {
    const t = span(k, SPIT, BONK), from = hole(-.4);
    const u = swing(t) * .5 + t * .5;
    dots.push(...bag(s, [mix(from[0], head[0], u), mix(from[1], head[1], u), mix(from[2], head[2], t * t) + 1.5 * Math.sin(Math.PI * t)], 0, mix(.6, 1, Math.min(1, t * 2.5))));
  }
  if (k >= BONK && k < SLIP) {
    const flat = k < BONK + 4 ? 1 : k < BONK + 8 ? 0 : k < BONK + 12 ? .5 : .2;
    // it jiggles as they walk
    dots.push(...bag(s, [head[0], head[1], head[2] + (walking(k) && Math.floor(k / 4) % 2 ? .05 : 0)], flat));
    if (k < BONK + 9) {
      const far = .45 + (k - BONK) * .035;
      for (const q of [-1, 1]) for (const [ax, az] of [[1, .1], [.8, .75]]) for (const d of [0, .1])
        dots.push([head[0] + q * ax * (far + d), -.45, head[2] + .2 + az * (far + d), "#faf3e0"]);
    }
  }
  // A question, beside their head, while they look.
  if ((k >= 148 && k < 166) || (k >= 238 && k < 252)) {
    const q = ["###.", "..#.", ".##.", ".#..", "....", ".#.."], x = hx - .95, z = top + .25;
    dots.push(...sign(q, x, z));
  }
  // It slides off the front of their head into their hand, and there it stays until the next throw.
  const low: V3 = [.02, -.62, hands[0][2] - .34];
  if (k >= SLIP || k < WIND) {
    const t = k >= SLIP ? span(k, SLIP, CAUGHT) : 1;
    // In the hand at the side they throw with, once they have turned to the hole.
    const inHand: V3 = [hands[0][0], hands[0][1] - .08, hands[0][2] - .2];
    const toss = k >= 30 && k < WIND ? .5 * Math.sin(Math.PI * span(k, 30, WIND)) : 0;
    if (t < 1) dots.push(...bag(s, [mix(head[0], low[0], t * t), mix(head[1], low[1], swing(t * 2)), mix(head[2], low[2], t * t)]));
    else {
      // Held in both hands, then let down to one side.
      const side = k >= SLIP ? swing(span(k, 290, 298)) : 1;
      dots.push(...bag(s, [mix(low[0], inHand[0], side), mix(low[1], inHand[1], side), mix(low[2], inHand[2], side) + toss], k >= CAUGHT && k < CAUGHT + 3 ? .8 : 0));
    }
  }
  // Oh!
  if (k >= CAUGHT + 2 && k < 297) dots.push(...sign(["##", "##", "##", "..", "##"], hx - .1, top + .95));
  // A hand shading the eyes, far off.
  if (k >= 224 && k < 238) {
    const [x, y, z] = hands[0], eyes = (p.eyeline ?? top - .4) + .24;
    const hand: V3 = p.face === 0 ? [hx - .12, -.55, eyes] : [hx + p.fx * .55, -.55, eyes];
    const elbow: V3 = p.face === 0 ? [x - .3, y - .1, mix(z, eyes, .4)] : [hx + p.fx * .25, -.55, Math.min(z, eyes) - .15];
    limb(s, [x, y, z], elbow);
    limb(s, elbow, hand);
    s.ball("black", hand[0] + (p.face === 0 ? .14 : p.fx * .08), hand[1], hand[2], .09);
  }
  return dots;
};

const down = (side: -1 | 1): Arm => [side, .12, 0, -.32];

function pose(_seat: number, k: number): Pose {
  const x = X(k), arms: Arm[] = [down(-1), down(1)];
  const p: Pose = { dx: x, arms, hold: hold(k), blink: [6, 7, 58, 59, 144, 145, 200, 201, 250, 251].includes(k) };
  const face = (f: Face) => (p.face = f);
  if (walking(k)) {
    p.step = Math.floor(k / 4) % 4;
    face(k >= 10 && k < 30 ? 3 : k >= 212 && k < 222 ? 3 : 1);
  }
  if (k >= 30 && k < 104) face(1);
  if (k < WIND && k >= 30) arms[0] = [-1, .1, .2, -.22];
  if (throwing(k)) {
    // The near arm is drawn in `hold`; this stub only finds its shoulder.
    p.arms = [[-1, 0, 0, 0], [1, .1, track(k, 0, [[WIND, 48, .2], [66, 76, .4], [WHIP, WHIP + 5, -.25], [96, 104, 0]]), track(k, -.32, [[66, 76, 0], [WHIP, WHIP + 5, -.25], [96, 104, -.32]])]];
    // Rocking with the windmills, right back, and through.
    p.lean = undefined;
    p.dx = x + track(k, 0, [[66, 76, -.25], [WHIP, WHIP + 5, .25], [96, 104, 0]]);
    p.hop = k >= WHIP + 1 && k < WHIP + 9 ? .2 * Math.sin(Math.PI * span(k, WHIP + 1, WHIP + 9)) : 0;
    p.blink = k >= 68 && k < 74;   // one great squeeze
  } else if (k >= 104 && k < BONK) {
    // In it went! They turn to us, very pleased, and see nothing of what follows.
    const t = swing(span(k, 108, 116));
    face(0);
    p.arms = [[-1, .12 + .24 * t, 0, -.32 + .62 * t], [1, .12 + .24 * t, 0, -.32 + .62 * t]];
    p.blink = k >= 116;
    p.hop = k >= 112 ? .14 * Math.abs(Math.sin((k - 112) * Math.PI / 10)) : 0;
  } else if (k >= BONK && k < 146) {
    // Bonk. Stock still.
    face(0);
    const t = 1 - swing(span(k, BONK, BONK + 8));
    p.arms = [[-1, .12 + .24 * t, 0, -.32 + .5 * t], [1, .12 + .24 * t, 0, -.32 + .5 * t]];
    p.sunk = k < BONK + 5 ? .14 : 0;
    p.blink = k < BONK + 5 || k === 143 || k === 144;
  } else if (k >= 146 && k < 164) {
    // Under one arm?
    const t = swing(span(k, 146, 152)) - swing(span(k, 160, 164));
    face(0);
    p.arms = [down(-1), [1, .12 + .35 * t, 0, -.32 + .7 * t]];
    p.lean = -.13 * t;
  } else if (k >= 164 && k < 184) {
    // Behind them? Round one way, then the other.
    face(k < 172 ? 3 : k < 176 ? 2 : 1);
    p.lean = k < 172 ? .1 : k < 176 ? 0 : -.1;
  } else if (k >= 198 && k < 212) {
    // Up on tiptoe, nose to the hole.
    const t = swing(span(k, 198, 203)) - swing(span(k, 208, 212));
    face(1);
    p.hop = .3 * t;
    p.arms = [[-1, .12, -.3 * t, -.32 + .14 * t], [1, .12, -.3 * t, -.32 + .14 * t]];
    p.dx = x + .1 * t;
  } else if (k >= 224 && k < 238) {
    // Off over the hills? One way, and the other.
    face(k < 231 ? 3 : 0);
    p.arms = [[-1, 0, 0, 0], down(1)];
  } else if (k >= 238 && k < 254) {
    // No idea.
    const t = swing(span(k, 238, 243)) - swing(span(k, 249, 254));
    face(0);
    p.arms = [[-1, .12 + .3 * t, 0, -.32 + .36 * t], [1, .12 + .3 * t, 0, -.32 + .36 * t]];
  } else if (k >= 276 && k < 298) {
    face(0);
    if (k >= SLIP + 2) {
      // Hands meet under it.
      const t = 1 - swing(span(k, 290, 298));
      p.arms = [[-1, mix(.12, -.16, t), .25 * t, -.32 + .1 * t], [1, mix(.12, -.16, t), .25 * t, -.32 + .1 * t]];
      p.hop = k >= CAUGHT + 1 && k < CAUGHT + 7 ? .2 * Math.sin(Math.PI * span(k, CAUGHT + 1, CAUGHT + 7)) : 0;
    }
  }
  return p;
}

// ---- The flap in hole 3 ----

const EDGE = "#7c2938", WOOD = "#d7ae76", LIT = "#f9cc69";
/** Dots over the hole's own pixels: `rows` from its top (row 0), each a letter a pixel about its middle. */
const plate = (rows: string[], from = 0): Dot[] => rows.flatMap((row, j) => [...row].flatMap((c, i): Dot[] => c === "." ? [] :
  [[(i - row.length / 2 + .5) / 10, 0, (14.5 - from - j) / 7.07, c === "e" ? EDGE : c === "l" ? LIT : WOOD]]));
const SHUT = ["eeeeee", "ellwwe", "ewwwwe", "eeeeee"];
const HALF = ["eeeeee", "ellwwe", "eeeeee"];
/** Swung right out at us, below the hole. */
const OUT = ["eeeeee", "ellllllle", ".elwwwwwe.", ".eeeeeee."];

function flap(_s: Solids, k: number): Dot[] {
  if (k >= GONE && k < GONE + 2) return plate(HALF);
  if (k >= GONE + 2 && k < SPIT - 2) {
    // It thinks about it, with a shudder.
    const shake = k >= GONE + 6 && k % 4 < 2 ? .1 : 0;
    return plate(SHUT).map(([x, y, z, c]): Dot => [x + shake, y, z, c]);
  }
  if (k >= SPIT - 2 && k < SPIT + 6) return plate(OUT, 2);
  // and flaps to and fro before it lies still
  if ((k >= SPIT + 9 && k < SPIT + 12) || (k >= SPIT + 15 && k < SPIT + 17)) return plate(HALF);
  return [];
}

export default {
  loop: LOOP, when: [],
  seats: [{ x: 0, y: 0, face: 2 }], least: 1,
  pose,
  stand: [{ x: 0, y: .6, draw: (s, k) => flap(s, k).map(([x, y, z, c]): Dot => [x, y - .6, z, c]) }],
} satisfies Act;
