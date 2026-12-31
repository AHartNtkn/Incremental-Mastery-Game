/** On the middle roof of King Eleven's palace, somebody polishes the great flask with a sleeve and meets their own face
 *  in it, huge and wobbling like jelly. They pull three faces and the glass pulls each one back, bigger: puffed cheeks,
 *  crossed eyes with a tongue out, a long "oh". Then they stop, and the glass doesn't: it rolls its face upside down.
 *  The flask is only ever drawn over, so it is as it was once the face has gone. */
import type { Dot } from "../../../../../src/life/draw";
import type { Act, Arm, Body, Pose } from "../../../../../src/life/figure";
import { mod, span, swing } from "../../../../../src/life/motion";
import { px, spot } from "../../../../../src/life/pixels";

const LOOP = 288;
const ease = (k: number, a: number, b: number) => swing(span(k, a, b));
const bump = (k: number, a: number, b: number, c: number, d: number) => ease(k, a, b) - ease(k, c, d);
const within = (k: number, a: number, b: number) => k >= a && k < b;
const INK = "#2b2140";

// When the glass has a face, and when each of the three is pulled.
const SEEN = 82, GONE = 222;
const PUFF = [100, 118], CROSS = [126, 144], LONG = [152, 170];
const pulled = (k: number, [a, b]: number[]) => bump(k, a, a + 6, b - 6, b);
/** The glass's own turn: over it goes, stays, and comes round again. */
const roll = (k: number) => Math.PI * (ease(k, 184, 198) + ease(k, 210, 221));

// ---- the face in the flask ----

type Mood = "plain" | "puff" | "cross" | "long" | "own";
const mood = (k: number): Mood => within(k, PUFF[0] + 2, PUFF[1] - 2) ? "puff" : within(k, CROSS[0] + 2, CROSS[1] - 2) ? "cross"
  : within(k, LONG[0] + 2, LONG[1] - 2) ? "long" : within(k, 190, 218) ? "own" : "plain";

const oval = (a: number, b: number, x: number, y: number, rx: number, ry: number) => ((a - x) / rx) ** 2 + ((b - y) / ry) ** 2;

/** The colour of the face at (a, b) from its middle, in a face 13 by 9.5, or nothing for bare skin of glass. */
function feature(m: Mood, k: number, a: number, b: number): string | undefined {
  const side = a < 0 ? -1 : 1, x = Math.abs(a);
  // Eyes: shut tight when puffing, else big whites with a dark middle.
  if (m === "puff") {
    if (x > 2.5 && x < 7.5 && Math.abs(b - 2.6 - (1.4 - ((x - 5) / 2.2) ** 2)) < .75) return INK;
  } else {
    const ey = m === "long" ? 3.6 : 2.4;
    // Crossed, they meet at the nose; on its own the glass looks the way of whoever is looking.
    const look = m === "cross" ? -side * 1.4 : m === "plain" ? .9 * side : 0;
    if (oval(a, b, side * 5 + (m === "plain" ? .9 : look), ey - (m === "cross" ? .5 : 0), 1.5, 1.8) <= 1) return INK;
    if (oval(a, b, side * 5, ey, 3, 3.3) <= 1) return "#ffffff";
    if (oval(a, b, side * 5, ey, 3.9, 4.2) <= 1) return "#6f6aa8";
    if (m === "long" && x > 2.5 && x < 7.5 && Math.abs(b - 8 + ((x - 5) / 2.2) ** 2) < .7) return INK;
  }
  if (m === "puff") {
    if (oval(a, b, side * 8.3, -2.2, 3.6, 3.2) <= 1) return oval(a, b, side * 8.3 - 1, -1.2, 1.2, 1) <= 1 ? "#ffd3c8" : "#ee8781";
    if (oval(a, b, 0, -3.6, 1.9, 2) <= 1) return oval(a, b, 0, -3.6, .8, .9) <= 1 ? "#c34a48" : INK;
    return;
  }
  if (m === "long") {
    if (oval(a, b, 0, -3.8, 2.9, 4.6) <= 1) return oval(a, b, 0, -3.8, 1.8, 3.4) <= 1 ? (b < -5 ? "#e16052" : "#8c2f45") : INK;
    return;
  }
  if (m === "cross" || m === "own") {
    // A wide mouth and a long tongue, which wags.
    const wag = 1.3 * Math.sin(2 * Math.PI * k / 16) * Math.min(1, Math.max(0, (-b - 3) / 3));
    if (x < 6.5 && Math.abs(b + 2.6 - (m === "own" ? (x / 4) ** 2 : 0)) < .8) return INK;
    if (b < -2.6 && oval(a - wag, b, 0, -3.4, 2.9, 4.6) <= 1) return Math.abs(a - wag) < .6 && b > -6 ? "#c34a48" : "#ee6a66";
    if (b < -2.6 && oval(a - wag, b, 0, -3.4, 3.9, 5.6) <= 1) return INK;
  } else if (x < 4.4 && Math.abs(b + 4.6 - (x / 3.2) ** 2) < .8) return INK;
  if (oval(a, b, side * 9, -1.8, 2.1, 1.4) <= 1) return "#f2a9a4";
}

/** The two 1s on the flask's label, pixel for pixel as building.png has them, in its ink on its white. Just before a
 *  face comes, and just after it goes, they are drawn over wobbling like something seen in water, and settle exactly back.
 *  While the face is there they are covered, so that no stumps of them stick out under its chin. */
const ONE = [...Array(3).fill("...###..."), ...Array(3).fill("######..."), ...Array(6).fill("...###..."), ...Array(3).fill("#########")];
const digits = (colour: string, wave: (r: number) => number = () => 0): Dot[] => [-11, 1].flatMap((left) => ONE.flatMap((row, j) =>
  [...row].flatMap((q, i) => (q === "#" ? [px(left + i + wave(20 - j), 20 - j, colour)] : []))));
function label(k: number): Dot[] {
  const covered = digits("#c8c1c8");
  if (k >= SEEN && k < GONE) return covered;
  const amp = 2.6 * (within(k, SEEN - 12, SEEN) ? ease(k, SEEN - 12, SEEN) : within(k, GONE, GONE + 14) ? 1 - ease(k, GONE, GONE + 14) : 0);
  return amp ? [...covered, ...digits("#171976", (r) => Math.round(amp * Math.sin(r * .55 - k * .42)))] : [];
}

/** The reflection, its middle at column 0 and row CY above the stand's own place. */
const CY = 16;
function reflection(k: number): Dot[] {
  if (k < SEEN || k >= GONE) return [];
  const grown = .6 + .4 * Math.min(ease(k, SEEN, SEEN + 10), 1 - ease(k, GONE - 8, GONE));
  const puff = pulled(k, PUFF), long = pulled(k, LONG);
  const rx = grown * (13 + 2.4 * puff - 3.6 * long), ry = grown * (10.5 - 1.2 * puff + .9 * long);
  // It quivers like jelly, most as it comes, changes and goes.
  const jolt = [SEEN + 8, PUFF[0] + 3, PUFF[1] - 2, CROSS[0] + 3, CROSS[1] - 2, LONG[0] + 3, LONG[1] - 2, 219]
    .reduce((s, t) => s + (k < t - 4 ? 0 : k < t ? (k - t + 4) / 4 : Math.max(0, 1 - (k - t) / 14)), 0);
  const amp = .55 + 1.5 * Math.min(1, jolt), turn = roll(k), c = Math.cos(turn), s = Math.sin(turn), m = mood(k), dots: Dot[] = [];
  for (let j = -12; j <= 12; j++) {
    const shift = Math.round(amp * Math.sin(j * .55 - k * .42));
    for (let i = -18; i <= 18; i++) {
      const u = (i - shift) / rx, v = j / ry, d = u * u + v * v;
      if (d > 1) continue;
      const a = u * 13, b = v * 9.5;
      let colour = d > .8 ? "#6f6aa8" : feature(m, k, a * c + b * s, b * c - a * s);
      // The shine on the glass stays put while the face turns.
      colour ??= d > .5 && a < -4 && b > 2 ? "#ffffff" : d > .6 && b < 0 ? "#a5c6d8" : "#cfe6e8";
      dots.push(px(i, CY + j, colour));
    }
  }
  return dots;
}

/** Little stars where the sleeve has been, before the face comes. */
function gleam(k: number): Dot[] {
  const dots: Dot[] = [];
  for (const [at, c, r] of [[40, 9, 22], [56, 5, 13], [68, 12, 15], [78, 7, 20]]) {
    const n = Math.round(2.6 * Math.max(0, Math.sin(Math.PI * span(k, at, at + 16)))) * (within(k, at, at + 16) ? 1 : 0);
    if (!n) continue;
    dots.push(px(c, r, "#ffffff"));
    for (let i = 1; i <= n; i++) for (const [a, b] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) dots.push(px(c + a * i, r + b * i, i < n ? "#ffffff" : "#ffd84a"));
  }
  return dots;
}

// ---- whoever it is ----

/** A "!" above the head, with a dark edge so that it shows against glass. */
function shout(p: Body): Dot[] {
  const [u, v] = spot([0, 0, (p.eyeline ?? 1.4) + .95]), ink: Dot[] = [], fill: Dot[] = [];
  for (const r of [0, 3, 4, 5, 6]) {
    for (let a = -1; a <= 2; a++) for (let b = -1; b <= 1; b++) ink.push(px(u + a, v + r + b, INK, -.5));
    for (const a of [0, 1]) fill.push(px(u + a, v + r, "#ffd84a", -.5));
  }
  return [...ink, ...fill];
}

function pose(_: number, k: number): Pose {
  // Up to the glass, a start back, a great jump, and a wary creep up to see.
  const near = bump(k, 10, 22, 84, 96), start = bump(k, 84, 90, 96, 106), away = bump(k, 200, 208, 266, 280), peek = bump(k, 228, 240, 252, 262);
  const walking = within(k, 10, 22) || within(k, 228, 240) || within(k, 266, 280);
  const jump = Math.sin(Math.PI * span(k, 200, 214)) * (within(k, 200, 214) ? 1 : 0);
  const puff = pulled(k, PUFF), cross = pulled(k, CROSS), long = pulled(k, LONG);
  const o: Pose = {
    dx: -.25 * near + .15 * start + .4 * away - .45 * peek,
    step: walking ? Math.floor(k / 3) % 4 : undefined,
    // Sinking to puff, leaning side to side to cross their eyes, up on tiptoe for the long one.
    sunk: .15 * puff,
    hop: .8 * jump + .28 * long,
    lean: .13 * cross * Math.sin(2 * Math.PI * k / 20),
    blink: within(k, 180, 183) || within(k, 244, 247) || within(k, 249, 252) || (!within(k, 90, 228) && mod(k, 80) < 3),
  };
  let arms: Arm[] | undefined;
  const rub = bump(k, 22, 30, 74, 82), turn = 2 * Math.PI * (k - 26) / 18;
  if (rub > .05) arms = [[1, 0, .2 + rub * (.18 + .1 * Math.cos(turn)), -.2 + rub * (.42 + .17 * Math.sin(turn))]];
  // Both fists to the cheeks; hands flapping by the ears; hands drawing the chin down.
  if (puff > .3) arms = [[1, .08, .22 * puff, .12 * puff], [-1, .08, .22 * puff, .12 * puff]];
  if (cross > .3) {
    const flap = .08 * Math.sin(2 * Math.PI * k / 10);
    arms = [[1, .25, -.05, .4 * cross + flap], [-1, .25, .15, .3 * cross - flap]];
  }
  if (long > .3) arms = [[1, .05, .3, .1 - .35 * ease(k, 156, 164)], [-1, .05, .3, .1 - .35 * ease(k, 156, 164)]];
  if (within(k, 201, 224)) {
    const up = bump(k, 201, 205, 216, 224);
    arms = [[1, .3, -.1, -.2 + .6 * up], [-1, .2, .25, -.2 + .5 * up]];
    o.lean = .1 * up;
  }
  // Is that all right, then? A shrug.
  if (within(k, 254, 268)) {
    const up = bump(k, 254, 258, 262, 268);
    arms = [[1, .3 * up, .1, -.22 + .25 * up], [-1, .3 * up, .1, -.22 + .25 * up]];
  }
  o.arms = arms;
  // The sleeve: a soft white cuff at the hand that rubs.
  o.hold = (s, p, hands) => {
    if (rub > .5 && hands.length) s.ball("white", hands[0][0], hands[0][1] - .04, hands[0][2], .14);
    return within(k, 201, 226) ? shout(p) : [];
  };
  return o;
}

export default {
  loop: LOOP,
  when: [],
  seats: [{ x: 0, y: 0, face: 3 }],
  least: 1,
  pose,
  // The flask's middle is 1.6 to the left of the seat, a little behind whoever stands there.
  stand: [{ x: -1.6, y: .2, draw: (_, k) => [...label(k), ...gleam(k), ...reflection(k)] }],
} satisfies Act;
