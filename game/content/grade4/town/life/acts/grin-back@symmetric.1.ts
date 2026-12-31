/** A small moment at the butterfly house: someone looks up at its big smile, turns to us and shows the very same grin,
 *  as wide as their face holds. They tip it to one side and peep round: nothing. To the other: nothing. The moment they
 *  turn their back on it, the butterfly winks; they whirl round, too late, and narrow their eyes at it. Then a polite
 *  bow, and its antennae nod a pixel in answer.
 *  The house's face and antennae are only drawn over, with pixels as building.png has them, so both are as they were. */
import type { Dot } from "../../../../../src/life/draw";
import type { Act, Arm, Hold, Pose } from "../../../../../src/life/figure";
import { span, swing } from "../../../../../src/life/motion";
import { px, spot, stamp } from "../../../../../src/life/pixels";

const LOOP = 240;
const INK = "#0d021e", BLUSH = "#eeada4";
const ease = (k: number, a: number, b: number) => swing(span(k, a, b));
const bump = (k: number, a: number, b: number, c: number, d: number) => ease(k, a, b) - ease(k, c, d);
const within = (k: number, a: number, b: number) => k >= a && k < b;

/** The frames at which things happen. */
const WINK = 144, SEEN = 166, BOW = 198, NOD = 208;

// ---- whoever it is ----

/** Which way they face: each from its frame on, with a moment side on between front and back. */
const TURNS: [from: number, face: 0 | 1 | 2 | 3][] = [
  [0, 2], [22, 1], [25, 0],                 // turns to us
  [64, 3], [67, 2], [86, 1], [89, 0],       // peeps round at it, and back
  [110, 1], [113, 2], [132, 3], [135, 0],   // the other side, and back: it isn't going to
  [159, 1], [SEEN - 4, 2], [174, 3], [177, 0], // whirls round; then tells us about it
  [190, 1], [193, 2],
];
const facing = (k: number) => TURNS.reduce<0 | 1 | 2 | 3>((f, [from, face]) => (k >= from ? face : f), 2);
/** How the head is tipped: -1 to our left, 1 to our right. */
const tilt = (k: number) => -bump(k, 46, 54, 76, 84) + bump(k, 92, 100, 122, 130);
const narrow = (k: number) => within(k, 177, 190);

/** How much of the grin is out, 0 to 1. */
const grin = (k: number) => bump(k, 26, 40, 138, 144);

/** The butterfly's own smile, as wide as this face holds, placed by the body as it was drawn. */
const mouth = (k: number): Hold => (s, p) => {
  if (p.face !== 0) return [];
  const g = grin(k), flat = narrow(k), happy = within(k, 144, 159);
  if (g < .05 && !flat && !happy) return [];
  const solid = s.list.filter((q) => q.hi[0] - q.lo[0] > .2);
  const top = Math.max(...solid.map((q) => q.hi[2])), eye = p.eyeline ?? top - .33;
  const across = (z: number) => solid.filter((q) => q.lo[2] <= z && q.hi[2] >= z);
  const front = -Math.min(0, ...across(eye).map((q) => q.lo[1])), mid = p.at(1)[0];
  const half = Math.max(.27, ...across(eye - .2).map((q) => q.hi[0] - mid));
  const full = Math.max(3, Math.min(6, Math.floor(half * 10 + .3)));
  const c = Math.round(mid * 10), r = spot([0, -front, eye])[1];
  // Content, and none the wiser: a little smile. Suspicious: a straight line.
  if (flat) return [-2, -1, 0, 1].map((i) => px(c + i, r - 2, INK));
  if (happy || g < .3) return [px(c - 2, r - 1, INK), px(c - 1, r - 2, INK), px(c, r - 2, INK), px(c + 1, r - 1, INK)];
  const n = Math.round(3 + (full - 3) * ease(g, .3, 1)), dots: Dot[] = [], lean = tilt(k);
  for (let i = -n; i < n; i++) {
    const d = i < 0 ? -1 - i : i, up = Math.round(lean * -1.2 * (i + .5) / n);
    // Its corners turned up, a row of teeth, and the lip under them.
    if (d === n - 1) dots.push(px(c + i, r - 1 + up, INK));
    if (d < n - 1) dots.push(px(c + i, r - 2 + up, d === n - 2 ? INK : "#ffffff"));
    if (d < n - 2) dots.push(px(c + i, r - 3 + up, INK));
  }
  if (n >= 4 && g > .9) for (const q of [-1, 1]) for (const d of [n - 1, n]) {
    const i = q < 0 ? -1 - d : d;
    dots.push(px(c + i, r + Math.round(lean * -1.2 * (i + .5) / n), BLUSH));
  }
  return dots;
};

function pose(_: number, k: number): Pose {
  const lean = tilt(k);
  // Peeping round, the head stays tipped.
  const p: Pose = { face: facing(k), lean: .14 * lean, hold: mouth(k) };
  p.blink = within(k, 8, 11) || within(k, 34, 36) || within(k, 144, 159) || narrow(k) || within(k, 226, 229);
  // Up on tiptoe to see all of that smile.
  p.hop = .1 * bump(k, 6, 14, 18, 22) + .08 * bump(k, 68, 74, 80, 85) + .08 * bump(k, 114, 120, 126, 131);
  let arms: Arm[] | undefined;
  const both = (out: number, forward: number, up: number): Arm[] => [[-1, out, forward, up], [1, out, forward, up]];
  // Ta-da: hands a little out, low, well clear of the grin.
  const show = bump(k, 34, 42, 58, 64);
  if (show > .05) arms = both(.12 + .2 * show, 0, -.32 + .08 * show);
  // Content with that, hands behind their back and a little rock on the heels.
  if (within(k, 144, 159)) {
    arms = both(-.06, -.12, -.3);
    p.lean = .06 * Math.sin(2 * Math.PI * span(k, 144, 159));
  }
  // Aha! Too late.
  const jump = within(k, 159, 171) ? Math.sin(Math.PI * span(k, 159, 171)) : 0;
  if (jump) { p.hop = .4 * jump; arms = both(.12 + .28 * jump, 0, -.3 + .42 * jump); }
  if (narrow(k)) arms = both(-.14, .2, -.2);
  // The bow: down they go, a little away from us, one hand out and one across.
  const bow = bump(k, BOW - 2, BOW + 8, NOD + 10, NOD + 20);
  if (bow > .02) {
    p.sunk = .42 * bow;
    p.dy = .1 * bow;
    arms = [[-1, .12 + .34 * bow, 0, -.32 + .3 * bow], [1, .12 + .34 * bow, 0, -.32 + .3 * bow]];
  }
  p.arms = arms;
  return p;
}

// ---- the house ----

/** The pixel of building.png at column x, row y, from where its front's middle meets the ground: (140, 108). */
const at = (x: number, y: number, colour: string) => px(x - 140, 107 - y, colour);

/** The wink, over its eye on our right (columns 142 to 146, rows 69 to 75): the head's own two yellows, and a shut eye. */
function wink(k: number): Dot[] {
  if (!within(k, WINK + 4, WINK + 19)) return [];
  const dots: Dot[] = [];
  for (let y = 69; y <= 75; y++) for (let x = 142; x <= 146; x++) {
    if (y === 75 && x === 146) continue;
    dots.push(at(x, y, x === 146 ? "#e3b347" : "#f9cc69"));
  }
  // Half shut on the way down and up.
  const rows = k < WINK + 6 || k >= WINK + 17 ? ["#####"] : [".###.", "##.##", "#...#"];
  return [...dots, ...stamp(rows, { "#": INK }, 2, 107 - 71)];
}

/** The two pink tips of its antennae, pixel for pixel, their top left corners at columns 124 and 149 of row 45. */
const TIPS = [
  { x: 124, rows: ["...oo....", ".omeeeop.", "oeeeeeeo.", "oeeeeeddp", "oeeeeedsp", "oewgddsp.", "pdhddsm..", ".ppppp..."] },
  { x: 149, rows: ["..oo.....", "omeeoo...", "meeeedp..", "eeeeeedp.", "eeeeeddp.", "eewwddsp.", "dhidsspp.", ".ppppp..."] },
];
const PINKS: Record<string, string> = { e: "#eeada4", d: "#d89898", m: "#926e83", o: "#83364f", s: "#b47a8f", w: "#faf3e0", p: "#4d2b73", g: "#c8c1c8", h: "#e6e3e3", i: "#b4abc2" };
/** Its answer: two little nods. */
function nod(k: number): Dot[] {
  if (!within(k, NOD, NOD + 6) && !within(k, NOD + 11, NOD + 17)) return [];
  return TIPS.flatMap(({ x, rows }) => rows.flatMap((row, j) => [...row].flatMap((q, i) => (q in PINKS ? [at(x + i, 46 + j, PINKS[q])] : []))));
}

export default {
  loop: LOOP,
  when: [],
  seats: [{ x: 0, y: 0, face: 2 }],
  least: 1,
  pose,
  // The building's front is 1.3 behind the seat.
  stand: [{ x: 0, y: 1.3, draw: (_, k) => [...wink(k), ...nod(k)] }],
} satisfies Act;
