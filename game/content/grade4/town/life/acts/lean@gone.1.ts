/** A small moment at the Imaginary Snug (buildings/gone.1, chalk-room.py). Somebody strolls round to its far corner and
 *  leans an elbow on the drawn wall, very cool, in dark glasses, whistling. The wall is only a line: the elbow goes through, and so does
 *  everything else, softly, into the room. They sit there amazed. Then, with great care, they open the door that isn't
 *  there, step high over its sill, shut it behind them, pick their glasses out of the grass, and stroll back, as cool as ever.
 *
 *  Inside, they are behind the chalk: chalk-room.png's lines are drawn again in front of them, pixel for pixel. */
import type { Dot, Solids } from "../../../../../src/life/draw";
import type { Act, Arm, Body, Pose } from "../../../../../src/life/figure";
import { span, swing } from "../../../../../src/life/motion";
import { px, stamp } from "../../../../../src/life/pixels";

/** The frames at which things happen. */
const GO = 8, THERE = 30, LEAN = 40, OOPS = 92, FALL = 98, LAND = 112, UP = 156, KNOB = 168, OPEN = 176, STEP = 186, OUT = 204, SHUT = 212, CLICK = 222, PICK = 230, BACK = 244, HOME = 266;
const LOOP = 274;
/** The dark glasses: out of a pocket and on, off into the grass as they go, picked up again, and put away at home. */
const SHADES = 34, FLUNG = FALL + 2, FOUND = PICK + 7, WORN = PICK + 10, AWAY = HOME + 4;

/** building.json's `at`. All places below are in the building's own units: x from its middle, y from its front. */
const AT = [4.1, -.5] as const;
/** Where they lean from, where they land, and where they stand once they are out. */
const LEANING = 5.6, INSIDE = 4.05, OUTSIDE = 5.55;
const NEAR = -.35, BEHIND = .55;
/** The middle of the drawn corner post, where the elbow rests. */
const POST = 4.68;

const ease = (k: number, a: number, b: number) => swing(span(k, a, b));
const mix = (a: number, b: number, t: number) => a + (b - a) * t;

function X(k: number) {
  if (k < FALL) return mix(AT[0], LEANING, ease(k, GO, THERE));
  if (k < STEP) return mix(LEANING, INSIDE, ease(k, FALL, LAND - 2)) + .2 * ease(k, UP, KNOB);
  if (k < BACK) return mix(INSIDE + .2, OUTSIDE, ease(k, STEP, OUT));
  return mix(OUTSIDE, AT[0], ease(k, BACK, HOME));
}
function Y(k: number) {
  if (k < FALL) return mix(AT[1], NEAR, ease(k, GO, THERE));
  // Through the chalk: behind it from the moment they are past the post, and in front again at the top of the big step.
  if (k < FALL + 5) return NEAR;
  if (k < STEP + 9) return BEHIND;
  return mix(NEAR, AT[1], ease(k, BACK, HOME));
}

const walk = (k: number) => Math.floor(k / 3) % 4;

/** The elbow on the post, the forearm bent up so that the hand is behind the head. `gone` 0 to 1: it slips through. */
const elbow = (gone: number) => (s: Solids, p: Body, hands: [number, number, number][]) => {
  const [x0, y0, z0] = hands[0], ex = Math.min(x0 - .12, POST - X(LEAN)) - .25 * gone, ez = z0 + .02 - .3 * gone;
  const limb = (a: number[], b: number[]) => { for (let i = 0; i <= 8; i++) s.ball("black", mix(a[0], b[0], i / 8), mix(a[1], b[1], i / 8), mix(a[2], b[2], i / 8), .08); };
  // The forearm is brought nearer us, and lowered by as much, so that it shows before the body and lands where it did.
  const near = -.45, down = y0 - near;
  limb([x0, y0, z0], [ex, y0 - .12, ez]);
  limb([ex, near, ez + down], [ex + .3 - .2 * gone, near, ez + down + .5]);
};
/** The dark glasses on the face, `slip` pixels down the nose. */
const shades = (p: Body, slip = 0): Dot[] => {
  const eye = (p.eyeline ?? 1.3) + .142 - slip * .142, [x] = p.at(eye), y = -.62;
  const rows = p.face % 2 ? ["####", "##.."] : ["######", "##.###"];
  const from = p.face === 0 ? -.3 : p.face === 1 ? 0 : -.3;
  return rows.flatMap((row, j) => [...(p.face === 3 && j ? "..##" : row)].flatMap((q, i): Dot[] =>
    q === "#" ? [[x + from + i * .1 + .001, y, eye - j * .142 - y - .3, j === 0 && i === 1 ? "#faf3e0" : "#0d021e"]] : []));
};
type Held = NonNullable<Pose["hold"]>;
const both = (a: Held, b: Held): Held => (s, p, hands) => [...(a(s, p, hands) ?? []), ...(b(s, p, hands) ?? [])];

/** Sitting amazed, their eyes where no bar of the drawn window crosses them, and their mouth open. */
const amazed = (gape: boolean) => (_: Solids, p: Body) => {
  const eye = p.eyeline ?? 1.3;
  // Back here, the lower pane shows eyes from .45 to .75 high, the upper one from 1.2 to 1.5.
  const want = eye < .45 ? .5 : eye > .75 && eye < 1 ? .7 : eye >= 1 && eye < 1.2 ? 1.25 : eye;
  p.pose.hop = (p.pose.hop ?? 0) + want - eye;
  if (!gape) return [];
  const z = eye - .36, y = -.55;
  return [-.05, .05].flatMap((x): Dot[] => [[x, y, z - y - .35, "#2b2140"], [x, y, z - y - .493, "#2b2140"]]);
};

function pose(_: number, k: number): Pose {
  const p: Pose = { dx: X(k) - AT[0], dy: Y(k) - AT[1] };
  if (k < GO) return { ...p, blink: k === 5 };
  if (k < THERE) return { ...p, face: 1, step: walk(k) };
  if (k < OOPS) {
    // Very cool: tipped on to the elbow, the other hand on the hip, eyes shut, whistling. One look to see who is admiring.
    const t = ease(k, THERE + 2, LEAN), looks = k >= 68 && k < 80;
    if (k < THERE + 2) return { ...p, face: 0 };
    return { ...p, face: 0, lean: -.2 * t, blink: !looks && k >= LEAN, arms: [[-1, 0, 0, 0], [1, .24 * t, .04, -.22 * t]], hold: t > .4 ? both(elbow(0), (_, b) => (k >= SHADES ? shades(b) : [])) : undefined };
  }
  if (k < FALL) {
    // The wall gives. Eyes open; the free arm grabs at nothing.
    const t = ease(k, OOPS, FALL);
    return { ...p, face: 0, lean: -.2 - .08 * t, arms: [[-1, 0, 0, 0], [1, .34, 0, .3 * t]], hold: k < FLUNG ? both(elbow(t), (_, b) => shades(b, 1)) : elbow(t) };
  }
  if (k < LAND) {
    const t = span(k, FALL, LAND), bounce = .34 * Math.sin(Math.PI * t);
    return { ...p, face: 0, sit: t > .3, lean: -.24 * (1 - swing(t)), hop: bounce, arms: [[-1, .36, 0, .34], [1, .36, 0, .34]] };
  }
  if (k < UP) {
    // Sat in a room that isn't there. A bump, both hands up; then a look one way, the other, and at us.
    const bump = .12 * Math.sin(Math.PI * Math.min(1, span(k, LAND, LAND + 6))), down = ease(k, LAND + 14, LAND + 22);
    const face = k >= 134 && k < 141 ? 3 : k >= 141 && k < 148 ? 1 : 0;
    return { ...p, face, sit: true, hop: bump, blink: k === 128 || k === 129 || k === 131 || k === 132 || k === 152,
      arms: face ? [[-1, .06, .28, -.2], [1, .06, .28, -.2]] : [[-1, mix(.34, .2, down), .05, mix(.36, -.25, down)], [1, mix(.34, .2, down), .05, mix(.36, -.25, down)]],
      hold: face ? undefined : amazed(k < 134 || k >= 148) };
  }
  if (k < KNOB) return { ...p, face: k < UP + 4 ? 0 : 1, hop: .06 * Math.sin(Math.PI * span(k, UP, UP + 8)), step: k >= UP + 4 ? walk(k) : undefined };
  if (k < OPEN) {
    // Take hold of the handle, and turn it.
    const t = ease(k, KNOB, KNOB + 4), turn = k >= KNOB + 4 ? Math.sin((k - KNOB - 4) / 8 * Math.PI * 2) : 0;
    return { ...p, face: 1, arms: [[-1, .04, .42 * t, -.1 + .08 * turn], [1, .04, .05, -.28]] };
  }
  if (k < STEP) {
    // Swing the door wide.
    const t = ease(k, OPEN, STEP);
    return { ...p, face: 1, lean: -.08 * Math.sin(Math.PI * t), arms: [[-1, .04 + .42 * t, .42 - .3 * t, -.1 + .08 * t], [1, .04, .05, -.28]] };
  }
  if (k < OUT) {
    // One great careful step over the sill, arms out for balance.
    const t = span(k, STEP, OUT), up = Math.sin(Math.PI * t);
    return { ...p, face: 1, step: t < .5 ? 1 : 3, hop: .5 * up, arms: [[-1, .3 + .1 * up, .1, .05 + .2 * up], [1, .3, .15, .1 * up]] };
  }
  if (k < CLICK + 4) {
    // Turn round, push it to, and hear it click.
    if (k < SHUT) return { ...p, face: k < OUT + 3 ? 1 : 3, arms: [[-1, .44, .12, 0]] };
    const t = ease(k, SHUT, CLICK);
    return { ...p, face: 3, lean: -.1 * t, blink: k >= CLICK && k < CLICK + 3, arms: [[-1, .04, .05, -.28], [1, .44 * (1 - t), .12 + .34 * t, -.04]] };
  }
  const worn: Held | undefined = k >= WORN && k < AWAY ? (_, b) => shades(b) : undefined;
  if (k < PICK) return { ...p, face: 3, blink: k === PICK - 2 };
  if (k < BACK) {
    // There they are. Down, up, and on they go.
    const stoop = ease(k, PICK, PICK + 5) - ease(k, FOUND, WORN), put = k >= FOUND && k < WORN + 2;
    return { ...p, face: 0, hop: -.2 * stoop, arms: put ? [[-1, -.05, .25, .15], [1, -.05, .25, .15]] : [[-1, .1, .2 * stoop, -.35 * stoop], [1, .1, .2 * stoop, -.35 * stoop]], hold: worn };
  }
  if (k < HOME) return { ...p, face: 3, step: walk(k), hold: worn };
  return { ...p, face: k < AWAY ? 0 : undefined, blink: k === LOOP - 3, hold: worn };
}

/** chalk-room.png, its pixels from column 171 and row 86: the roof's line, the corner post, the window and the sill. */
const ROOM = [
  ".ABCC.............", ".AADDCCCC.........", "EADFFFDFFCCCC.....", "EDDDDDFFFFFFFCCCC.", "ECBBBDDDDDFFFFFFFC", ".....BBBBDDDDDFFFC",
  ".........BDDDDDDDB", "...CCCCCCFFFFDDDB.", "...BBBBBBDBBBBDDB.", "...B.....B....BDB.", "...B.....B....BDB.", "...B.....B....BDB.",
  "...BCCCCCDCCCCDDB.", "...BCCCCCDCCCCDDB.", "...B.....B....BDB.", "...B.....B....BDB.", "...B.....B....BDB.", "...B.....B....BDB.",
  "...BBBBBBDBBBBDDB.", "...BDDDDDDDDDDDDB.", ".DFFFFFFFFFFFFFDD.", ".FFFFFFFFFFFFFFDD.", ".DDDDDDDDDDDDDDDD.",
];
const CHALK = { A: "#c8c1c8", B: "#745f99", C: "#8b7cac", D: "#e6e3e3", E: "#7bb4e0", F: "#faf3e0" };

// Two pictures, each standing where rows and columns of the building's canvas can be counted from it: the lines, just
// in front of the drawn wall, and what flies about, in front of everybody.
const LINES = { x: 0, y: -1 / 7.07 - AT[1] }, AIR = { x: 0, y: -7 / 7.07 - AT[1] };
/** Column c right of the building's middle and row r up from its foot, in the picture of the lines. Its column 0 is the
 *  building's 41, as AT is, and the drawing's left column is the building's 31 (171 of 280), its top row 21 (86). */
const lines = (): Dot[] => stamp(ROOM, CHALK, 31 - 41, 21 + 1);
const air = (c: number, r: number, colour: string) => px(c - 41, r + 7, colour);

const NOTE = ["..##", "..#.", "..#.", "###.", "##.."];
const WHITE = "#faf3e0", SOFT = "#c8c1c8", GOLD = "#ffeea2", DARK = "#3a2532";

function flying(_: Solids, k: number): Dot[] {
  const dots: Dot[] = [];
  // Two whistled notes, drifting up.
  for (const born of [42, 56, 70, 82]) {
    const age = k - born;
    if (age < 0 || age >= 22 || k >= OOPS) continue;
    const c = 64 + Math.round(age / 5 + Math.sin(age / 4)), r = 14 + Math.round(age * .6);
    NOTE.forEach((row, j) => [...row].forEach((q, i) => {
      if (q === "#") dots.push(air(c + i, r - j, age < 16 ? WHITE : SOFT), air(c + i + 1, r - j - 1, DARK));
    }));
  }
  // Off fly the glasses, over and over, to lie in the grass until they are wanted.
  if (k >= FLUNG && k < FOUND) {
    const t = span(k, FLUNG, LAND + 6), flat = t >= 1, turn = flat ? 0 : Math.floor((k - FLUNG) / 3) % 2;
    const c = Math.round(mix(52, 57, Math.min(1, t))), r = Math.round(flat ? -3 : mix(11, -3, t) + 14 * Math.sin(Math.PI * t));
    (turn ? ["##.", "###", ".##"] : ["######", "##..##"]).forEach((row, j) => [...row].forEach((q, i) => {
      if (q === "#") dots.push(air(c + i, r - j, "#0d021e"));
    }));
    if (flat || !turn) dots.push(air(c + 1, r, WHITE));
  }
  // A great big ! over the snug.
  if (k >= LAND && k < LAND + 22) {
    const up = k < LAND + 3 ? k - LAND - 2 : 0;
    for (let i = -1; i <= 2; i++) for (let j = -1; j <= 10; j++) {
      const inside = i >= 0 && i <= 1 && (j >= 3 && j <= 9 || j >= 0 && j <= 1);
      const near = [[1, 0], [-1, 0], [0, 1], [0, -1]].some(([a, b]) => i + a >= 0 && i + a <= 1 && (j + b >= 3 && j + b <= 9 || j + b >= 0 && j + b <= 1));
      if (inside || near) dots.push(air(40 + i, 22 + j + up, inside ? GOLD : DARK));
    }
  }
  // A soft puff of chalk dust where they land, out to both sides.
  const t = span(k, LAND - 2, LAND + 14);
  if (t >= 0 && t < 1) for (const q of [-1, 1]) {
    const c = 40 + q * Math.round(8 + 7 * swing(t)), r = Math.round(3 * t);
    dots.push(air(c, r, WHITE), air(c + q * 2, r + 2 + Math.round(3 * t), SOFT));
    if (t < .65) dots.push(air(c + q, r, WHITE), air(c, r + 1, WHITE), air(c + q, r + 1, SOFT), air(c - q * 2, r + 5 + Math.round(4 * t), WHITE));
  }
  // Click: the door is shut.
  const age = k - CLICK;
  if (age >= 0 && age < 9) {
    const far = age < 3 ? 1 : 2;
    for (const [a, b] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) for (let i = 1; i <= far; i++) dots.push(air(49 + a * i, 9 + b * i, WHITE));
    dots.push(air(49, 9, GOLD));
  }
  return dots;
}

export default {
  loop: LOOP,
  when: [],
  seats: [{ x: 0, y: 0, face: 2 }],
  least: 1,
  pose,
  stand: [{ ...LINES, draw: lines }, { ...AIR, draw: flying }],
} satisfies Act;
