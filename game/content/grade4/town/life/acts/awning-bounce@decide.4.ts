/** A small moment at the wooden station (buildings/decide.4): a traveller in a hat, case in hand, waits at the edge of the
 *  lower platform, looks at the time, reads their ticket, and steps off, still reading, to where the train should be.
 *  Two treads on the air. A look down. A look at us. Down they go (the hat a little later) on to the yellow awning, boing,
 *  the case after them on to their head, boing again, softer, and they are sitting on the awning's edge, legs crossed, the
 *  case beside them. They lift their hat politely, as if this were how one gets off a train, and climb back up. */
import type { Dot, Solids, V3 } from "../../../../../src/life/draw";
import type { Act, Arm, Body, Face, Hold, Pose } from "../../../../../src/life/figure";
import { span, swing } from "../../../../../src/life/motion";
import { px } from "../../../../../src/life/pixels";

const LOOP = 276;
/** A row of pixels, in units up or away. */
const ROW = Math.SQRT2 / 10;
/** Rows are counted up from the building's foot, columns from the seat (the awning's middle). `at` is 2.2 up the screen
 *  (y + z). The platform's edge, the awning where one stands on it, and its front edge where one sits. */
const SEAT = 2.2, PLATFORM = 22, AWNING = 15, EDGE = 12;
/** The frames at which things happen. */
const TIME = 8, TICKET = 32, OFF = 58, HANG = 72, DOWN = 82, US = 92, DROP = 102, LAND = 108, AGAIN = 134, SAT = 154,
  SET = 160, LIFT = 174, DONE = 204, UP = 216, SPRING = 232, BACK = 250;

const ease = (k: number, a: number, b: number) => swing(span(k, a, b));
const within = (k: number, a: number, b: number) => k >= a && k < b;
const mix = (a: number, b: number, t: number) => a + (b - a) * t;
/** 0 up to 1 and down to 0, slow at the top. */
const arc = (t: number) => (t <= 0 || t >= 1 ? 0 : Math.sin(Math.PI * t) ** .8);

/** Where their feet (sitting, their underside) are: column and row. */
function place(k: number): [number, number] {
  if (k < OFF) return [0, PLATFORM];
  // Out past the edge on to nothing, hardly an inch lower.
  if (k < DROP) return [0, PLATFORM - 3 * ease(k, OFF, HANG)];
  if (k < LAND) return [0, mix(PLATFORM - 3, AWNING, span(k, DROP, LAND) ** 2)];
  if (k < AGAIN) return [0, AWNING + 13 * arc(span(k, LAND + 4, AGAIN)) - dip(k)];
  if (k < SAT) return [-2 * span(k, AGAIN + 3, SAT), mix(AWNING, EDGE, span(k, AGAIN + 3, SAT)) + 7 * arc(span(k, AGAIN + 3, SAT)) - (k < AGAIN + 3 ? dip(k) : 0)];
  if (k < UP) return [-2, EDGE - dip(k)];
  if (k < SPRING) return [-2 * (1 - ease(k, UP, SPRING - 6)), mix(EDGE, AWNING, ease(k, UP, UP + 8)) - dip(k)];
  if (k < BACK) return [0, mix(AWNING, PLATFORM, ease(k, SPRING, BACK)) + 6 * arc(span(k, SPRING, BACK))];
  return [0, PLATFORM];
}

/** How many rows the awning's front is pushed down under them. */
function dip(k: number): number {
  const after = (born: number, rows: number[]) => (k < born ? 0 : rows[Math.floor((k - born) / 2)] ?? 0);
  return after(LAND, [3, 4, 2]) + after(AGAIN - 1, [2, 3, 1]) + after(SAT - 1, [1, 2, 2, 1, 0, 1]) + after(SPRING - 6, [1, 3, 3]);
}

// ---- What is theirs: a hat, a case, a ticket and a watch. ----

const INK = "#2b2140", CREAM = "#faf3e0", RED = "#e16052", BROWN = "#5e3b32", TAN = "#d57c47";

/** A brown travelling hat with a pale band, its brim's middle at (x, y, z); shallow, so as to stay off their eyes. */
function hat(s: Solids, x: number, y: number, z: number) {
  s.box(BROWN, x, y - .14, z, .84, .3, .09);
  s.box("#ffeea2", x, y - .1, z + .09, .46, .24, .09);
  s.box("#8b5846", x, y - .1, z + .18, .46, .24, .27);
}
/** A leather case with two straps and a handle, standing on (x, y, z). */
function suitcase(s: Solids, x: number, y: number, z: number) {
  s.box(TAN, x, y - .14, z, .66, .28, .44);
  for (const q of [-.18, .18]) s.box(BROWN, x + q, y - .16, z, .1, .3, .46);
  for (const q of [-.12, .12]) s.box(INK, x + q, y - .05, z + .44, .08, .1, .14);
  s.box(INK, x, y - .05, z + .54, .32, .1, .08);
}

/** The height of their head's top (arms aside) and of their underside. */
function reach(s: Solids) {
  const body = s.list.filter((q) => !(q.kind === "ball" && q.r === .075));
  return { top: Math.max(...body.map((q) => q.hi[2])), under: Math.min(...body.map((q) => q.lo[1] + q.lo[2])) };
}

/** Where the case is: in the right hand, left hanging in the air, on its way down to their head, on it, or set down. */
function luggage(s: Solids, p: Body, hand: V3 | undefined, k: number, top: number, floor: number) {
  const held = (): V3 => [(hand?.[0] ?? .5) + .12, (hand?.[1] ?? 0) - .1, (hand?.[2] ?? .9) - .58];
  const onHead: V3 = [p.at(top)[0], -.02, Math.max(top, (p.eyeline ?? 0) + .36) + .24];
  const beside: V3 = [.95, -.15, floor];
  const between = (a: V3, b: V3, t: number, over = 0): V3 => [mix(a[0], b[0], t), mix(a[1], b[1], t), mix(a[2], b[2], t) + over * arc(t)];
  if (k < DROP || k >= UP + 8) return suitcase(s, ...held());
  // It stays up there a moment, and they go without it.
  const row = place(k)[1], left: V3 = [.85, -.1, (PLATFORM - 3 - row) * ROW + .55];
  if (k < LAND + 8) return suitcase(s, ...left);
  if (k < AGAIN - 2) {
    const t = span(k, LAND + 8, AGAIN - 2);
    return suitcase(s, ...between(left, onHead, t * t, .2));
  }
  if (k < SET) return suitcase(s, ...onHead);
  if (k < UP) return suitcase(s, ...between(onHead, beside, ease(k, SET, SET + 10), .25));
  suitcase(s, ...between(beside, held(), ease(k, UP, UP + 8), .2));
}

/** Legs crossed over the awning's edge, from their underside: one behind, one before, a shoe at each end. */
function crossed(under: number, k: number): Dot[] {
  const at = (c: number, r: number, colour: string): Dot => [(c + .5) / 10, -.5, under + (r + .5) * ROW + .5, colour];
  const swung = within(k, 166, 200) && Math.floor(k / 9) % 2 ? 1 : 0;
  return ([[-1, "#4c3d48", 0], [1, INK, swung]] as const).flatMap(([q, colour, kick]) => {
    const dots: Dot[] = [];
    for (let i = 0; i < 5; i++) for (const w of [0, 1]) dots.push(at(Math.round(q * (2.5 - i * 1.25)) - w, -i - 1 + (i > 2 ? kick : 0), colour));
    const c = -q * 3 - 1, r = -5 + kick;
    for (const [i, j] of [[0, 0], [1, 0], [0, -1], [1, -1], [-q, -1]]) dots.push(at(c + i + (q < 0 ? 0 : -1), r + j, INK));
    dots.push(at(c + (q < 0 ? 0 : -1), r, "#8b7cac"));
    return dots;
  });
}

const holding = (k: number): Hold => (s, p, hands) => {
  s.floor = [9, 9, 9, 9];   // a shadow would fall past the edge: theirs is drawn below
  const { top, under } = reach(s), sitting = k >= SAT && k < UP, dots: Dot[] = [];
  if (sitting) p.pose.hop = -under;
  const floor = sitting ? under : 0;
  luggage(s, p, hands[1], k, top, floor);

  // The hat: it follows a little late on the way down, is pressed by the case, and is lifted to us.
  const late = .5 * arc(span(k, DROP + 1, LAND + 8)) + .2 * arc(span(k, LAND + 8, LAND + 18));
  const lift = ease(k, LIFT, LIFT + 8) - ease(k, DONE - 8, DONE);
  const pressed = k >= AGAIN - 2 && k < SET + 3 ? .06 : 0;
  const on: V3 = [p.at(top)[0], -.03, Math.max(top - .06, (p.eyeline ?? 0) + .3) - pressed + late];
  // Lifted, it goes where the hand is.
  const off: V3 = hands[0] && lift ? [hands[0][0] - .06, hands[0][1] - .1, hands[0][2] + .02] : on;
  hat(s, mix(on[0], off[0], lift), mix(on[1], off[1], lift), mix(on[2], off[2], lift));

  if (within(k, TIME + 4, TICKET - 4) && hands[0]) {
    const [x, y, z] = hands[0];
    s.disc("brass", x, y - .12, z + .06, .19, .08);
    s.disc(CREAM, x, y - .16, z + .06, .12, .05);
    dots.push([x, y - .3, z + .06, INK], [x, y - .3, z + .2, INK]);
    if (within(k, TIME + 13, TIME + 17)) dots.push([x + .2, y - .3, z + .3, "#ffffff"]);
  }
  if (within(k, TICKET, DOWN - 2)) {
    // Held just under their eyes, so that they peep over it.
    const z = (p.eyeline ?? top - .4) - .52;
    s.box(CREAM, 0, -.72, z, .72, .06, .36);
    s.box(RED, 0, -.74, z + .22, .72, .03, .1);
    for (const i of [-2, -1, 0, 2]) dots.push([i / 10, -.76, z + .09, "#745f99"]);
  }
  if (sitting) dots.push(...crossed(under, k));
  return dots;
};

function pose(_seat: number, k: number): Pose {
  const [c, row] = place(k), blink = [4, 5, 28, 29, 96, 97, 166, 167, 210, 211, 268, 269].includes(k);
  const where: Pose = { dx: Math.round(c) / 10, dy: Math.round(row) * ROW - SEAT, blink, hold: holding(k) };
  /** The case hand, hanging. */
  const carry: Arm = [1, .16, 0, -.26], free: Arm = [-1, .08, 0, -.3], out: Arm[] = [[-1, .4, 0, .08], [1, .4, 0, .08]];
  if (k < TIME) return { ...where, arms: [free, carry] };
  // The time: wrist up, and a good look at it.
  if (k < TICKET - 4) return { ...where, arms: [[-1, .22, .22, .02], carry], look: k >= TIME + 6 ? [-1, -1] : undefined, lean: -.04 * ease(k, TIME + 4, TIME + 8) };
  if (k < TICKET) return { ...where, arms: [free, carry] };
  const reading: Arm[] = [[-1, -.08, .32, .02], carry];
  if (k < OFF) return { ...where, arms: reading, look: [within(k, 44, 50) ? 1 : -1, -1] };
  // Off they stroll, nose in the ticket, and on the air they go on strolling.
  if (k < HANG) return { ...where, arms: reading, look: [0, -1], step: Math.floor((k - OFF) / 4) % 4 };
  if (k < DOWN - 2) return { ...where, arms: reading, look: [within(k, 76, DOWN) ? 1 : -1, -1], blink: k === 74 };
  // ...what train?
  if (k < US) return { ...where, arms: [free, carry], look: [0, -2], lean: .1 * ease(k, DOWN, DOWN + 4) };
  if (k < DROP) return { ...where, arms: [free, carry], blink };
  if (k < LAND) return { ...where, arms: [[-1, .28, 0, .3], [1, .28, 0, .3]] };
  if (k < LAND + 5) return { ...where, arms: [[-1, .36, 0, -.14], [1, .36, 0, -.14]], blink: true };
  if (k < AGAIN - 2) return { ...where, arms: out, lean: .06 * Math.sin(2 * Math.PI * span(k, LAND + 4, AGAIN)), look: k >= AGAIN - 14 ? [0, 1] : undefined };
  if (k < SAT) return { ...where, arms: [[-1, .42, 0, -.08], [1, .42, 0, -.08]], blink: k < AGAIN + 6 };
  const rest: Arm[] = [[-1, .18, 0, -.3], [1, .18, 0, -.3]];
  if (k < UP) {
    const sat: Pose = { ...where, legs: "none" };
    // A moment with the case still on their head; then it comes down beside them.
    if (k < SET) return { ...sat, arms: rest, look: [0, 1] };
    if (k < LIFT) return { ...sat, arms: k < SET + 10 ? [[-1, .2, 0, .2], [1, .4, 0, .15]] : rest, look: within(k, 170, LIFT) ? [1, -1] : undefined };
    if (k < DONE) {
      // Good day to you.
      const bow = ease(k, LIFT + 8, LIFT + 14) - ease(k, DONE - 12, DONE - 6);
      return { ...sat, arms: [[-1, .44, .05, .34], rest[1]], lean: -.09 * bow, blink: within(k, LIFT + 10, DONE - 10) };
    }
    return { ...sat, arms: rest, wink: within(k, 208, 213) ? 1 : undefined, blink: false };
  }
  if (k < SPRING - 6) return { ...where, arms: [free, carry] };
  if (k < SPRING) return { ...where, face: 2, arms: [free, carry] };
  if (k < BACK) return { ...where, face: 2, arms: [[-1, .22, .1, .34], [1, .28, .1, .1]] };
  const face: Face = k < BACK + 6 ? 2 : k < BACK + 10 ? 1 : 0;
  return { ...where, face, arms: [free, carry] };
}

// ---- The awning, over itself, and their shadow. ----

/** The stand's place: this many rows up from the building's foot, well behind them so that they are drawn over it. */
const BEHIND = 36;
const dot = (c: number, r: number, colour: string) => px(c, r - BEHIND, colour);

/** door-awning.png's columns, -9 to 9 from the seat: rows 17 to 12 cloth (13 and 12 darker at the two ends), row 11 hem. */
const white = (c: number) => c >= -3 && c <= 2;
/** How far down column c is pushed: most under them, nothing at the awning's ends. */
const sag = (c: number, at: number, d: number) => Math.round(d * Math.max(0, 1 - ((c - at) / 9) ** 2) * Math.min(1, (10 - Math.abs(c)) / 4));

function cloth(_s: Solids, k: number): Dot[] {
  const [at, row] = place(k), d = dip(k), dots: Dot[] = [];
  if (d) for (let c = -9; c <= 9; c++) {
    const down = sag(c, at, d), end = Math.abs(c) === 9;
    if (!down) continue;
    for (let r = 17; r >= 11 - down; r--)
      dots.push(dot(c, r, r === 11 - down ? (white(c) ? "#8b7cac" : "#8b5846") : end && r < 14 - down ? "#8b5846" : white(c) ? CREAM : "#f9cc69"));
    if (down > 2) dots.push(dot(c, 13 - down, white(c) ? "#c8c1c8" : "#e3b347"));
  }
  // Their shadow: on the platform's boards, or on the awning, smaller the higher they are.
  const onPlatform = k < OFF || k >= BACK;
  if (onPlatform) for (let c = -1; c <= 6; c++) dots.push(dot(c, 21, "#724f40"));
  else if (!within(k, SAT - 4, UP) && !within(k, SPRING + 9, BACK)) {
    const half = row > 23 ? 2 : row > 17 ? 3 : 4;
    for (let c = Math.round(at) - half; c < Math.round(at) + half; c++)
      for (const r of [15, 14]) dots.push(dot(c, r - sag(c, at, d), white(c) ? "#c8c1c8" : "#e3b347"));
  }
  return dots;
}

/** Little strokes to each side where they strike the cloth, and as the case strikes their head. */
function boing(_s: Solids, k: number): Dot[] {
  return [[LAND, 12, 12], [AGAIN - 1, 12, 9]].flatMap(([born, c, r]) => {
    const t = k - born;
    if (t < 0 || t >= 9) return [];
    const far = Math.floor(t / 3);
    return [-1, 1].flatMap((q) => [-1, 0, 1].flatMap((j) => [far, far + 1].map((i) => dot(q * (c + i), r + j * (3 + i), "#ffffff"))));
  });
}

export default {
  loop: LOOP,
  when: [],
  seats: [{ x: 0, y: 0, face: 0 as Face }],
  least: 1,
  pose,
  stand: [{ x: 0, y: BEHIND * ROW - SEAT, needs: "door-awning", draw: cloth }, { x: 0, y: BEHIND * ROW - SEAT - .01, draw: boing }],
} satisfies Act;
