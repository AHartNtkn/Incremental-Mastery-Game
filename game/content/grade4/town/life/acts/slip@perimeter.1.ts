/** A small moment on the roof of the snail's castle (buildings/perimeter.1): a step onto the silver trail, a whoa, and
 *  then away they glide on one foot, arms out like wings, turning slowly all the way round, to stop just short of the
 *  corner, take a very proud bow, and land on their seat with a bump. They stroll back on the grass, not on the silver. */
import type { Dot, Solids } from "../../../../../src/life/draw";
import type { Act, Arm, Face, Pose } from "../../../../../src/life/figure";
import { span, swing } from "../../../../../src/life/motion";

/** The frames at which things happen. */
const STEP = 8, WHOA = 18, GLIDE = 32, STOP = 108, BOW = 116, PROUD = 140, FEET = 148, BUMP = 154, RISE = 176, WALK = 182, HOME = 212;
const LOOP = 216;
/** From the seat, along the trail: where the slip is, and where they come to rest, short of its corner at -6.06. */
const SLIP = -.35, END = -5.55;

const ease = (k: number, a: number, b: number) => swing(span(k, a, b));
/** The stroll back: even, but for its two ends. */
const stroll = (t: number) => { const u = Math.min(1, Math.max(0, t)), e = .15; return u < e ? u * u / (2 * e * (1 - e)) : u > 1 - e ? 1 - (1 - u) ** 2 / (2 * e * (1 - e)) : (u - e / 2) / (1 - e); };
/** Sideways: the step, one long slide, and the way home. */
function X(k: number) {
  if (k < GLIDE) return SLIP * ease(k, STEP, WHOA + 4);
  if (k < WALK) return SLIP + (END - SLIP) * ease(k, GLIDE, STOP);
  return END * (1 - stroll(span(k, WALK, HOME)));
}
/** Home is beside the trail, on the grass. */
const Y = (k: number) => .36 * (ease(k, WALK, WALK + 8) - ease(k, HOME - 8, HOME));

/** Both arms out to the sides, `up` from the shoulders; `tip` raises one and lowers the other. */
const wings = (up: number, tip = 0, out = .46): Arm[] => [[-1, out, 0, up - tip], [1, out, 0, up + tip]];
/** The same from the side: one reaching ahead and one trailing behind (the far one is kept low). */
const soar = (tip: number): Arm[] => [[-1, .04, .4, .02 + tip], [1, .08, -.48, .16 - tip]];

function pose(_seat: number, k: number): Pose {
  const p: Pose = { dx: X(k), dy: Y(k), face: 3 };
  if (k < STEP) return { ...p, blink: k === 3 || k === 4 };
  if (k < WHOA) return { ...p, step: k < STEP + 5 ? 1 : 2 };
  if (k < GLIDE) {
    // Whoa! Both arms round and round, less and less, until the feet have it.
    const a = (k - WHOA) * .7, much = 1 - ease(k, GLIDE - 7, GLIDE);
    return { ...p, step: Math.floor((k - WHOA) / 3) % 2 ? 1 : 2, hop: .08 * much * Math.abs(Math.sin(a)), arms: [[-1, .1, .28 + .14 * Math.cos(a + 2), .05 + .25 * much * Math.sin(a + 2)], [1, .25, .3 * Math.cos(a) * much - .2, .15 + .3 * much * Math.sin(a)]] };
  }
  if (k < STOP) {
    // The glide: still as a statue but for the wings, and once slowly all the way round.
    const face: Face = k < 58 ? 3 : k < 67 ? 0 : k < 76 ? 1 : k < 85 ? 2 : 3;
    const tip = .07 * Math.sin((k - GLIDE) / 7);
    if (face % 2) return { ...p, face, step: face === 3 ? 1 : 3, arms: soar(tip) };
    return { ...p, face, lean: tip, arms: wings(.14, tip * 1.6), blink: face === 0 };
  }
  if (k < BOW) {
    const t = span(k, STOP, BOW);
    return { ...p, face: 0, lean: .09 * Math.sin(t * Math.PI * 2) * (1 - t), arms: wings(.1 * (1 - t), 0, .46 - .14 * t) };
  }
  if (k < PROUD) {
    // Ta-da! Both arms high; then down they dip, arms swept wide and back, eyes closed: thank you, thank you.
    const up = ease(k, BOW, BOW + 5), down = ease(k, BOW + 9, BOW + 15) - ease(k, PROUD - 5, PROUD);
    const arms: Arm[] = ([-1, 1] as const).map((q): Arm => [q, .32 + .14 * down, -.12 * down, .4 * up * (1 - down) - .1 * down]);
    return { ...p, face: 0, hop: -.24 * down, blink: down > .4, arms };
  }
  if (k < FEET) return { ...p, face: 0, blink: k === 144 };
  if (k < BUMP) {
    // There go the feet.
    const t = span(k, FEET, BUMP);
    return { ...p, hop: .34 * Math.sin(Math.PI * t), face: t > .5 ? 3 : 0, sit: t > .5, lean: .1 * (1 - t), arms: t > .5 ? soar(.2) : wings(.36, .06, .38) };
  }
  if (k < RISE) {
    // Bump: legs straight out. A blink or two, then a look round to see who saw.
    const face: Face = k >= 165 && k < 171 ? 1 : k >= 171 && k < RISE ? 0 : 3;
    const bounce = .14 * Math.sin(Math.PI * Math.min(1, span(k, BUMP, BUMP + 5)));
    const down = k >= BUMP + 7, arms: Arm[] = face % 2 ? soar(down ? -.2 : .2) : wings(down ? -.22 : -.05, 0, down ? .25 : .42);
    return { ...p, face, sit: true, hop: bounce, blink: k === 160 || k === 161 || k === 173, arms };
  }
  if (k < WALK) return { ...p, face: k < WALK - 3 ? 0 : 1, hop: .06 * Math.sin(Math.PI * span(k, RISE, WALK)) };
  if (k < HOME) return { ...p, face: 1, step: Math.floor((k - WALK) / 3) % 4, hop: .08 * Math.min(1, (p.dy ?? 0) / .2) };
  return p;
}

const WHITE = "#faf3e0", PALE = "#b0d3db", SILVER = "#e6e3e3";
/** A glint born at frame `born`: a point, a little star, a point, and gone. At (x, z) from where the picture is. */
function glint(k: number, born: number, x: number, z: number): Dot[] {
  const age = k - born;
  if (age < 0 || age >= 22) return [];
  const big = age >= 3 && age < 17, far = age >= 6 && age < 13;
  const dot = (i: number, j: number, c: string): Dot => [x + i * .1, 0, z + j * .142, c];
  return [dot(0, 0, WHITE), ...(big ? [dot(-1, 0, SILVER), dot(1, 0, SILVER), dot(0, -1, SILVER), dot(0, 1, SILVER)] : []), ...(far ? [dot(-2, 0, PALE), dot(2, 0, PALE), dot(0, -2, PALE), dot(0, 2, PALE)] : [])];
}

function sparkle(_s: Solids, k: number): Dot[] {
  const m: Dot[] = [], here = X(k);
  // Left behind along the way, each where their heels were, up where the lawn shows them.
  [42, 52, 62, 72, 82, 92].forEach((born, i) => m.push(...glint(k, born, X(born - 5) - here + .5, i % 2 ? .95 : .5)));
  // Silver streaks behind them while they are going fast.
  if (k >= GLIDE + 12 && k < STOP - 18) for (const [z, from, long] of [[.3, .7, 7], [.75, .9, 5]]) for (let i = 0; i < long; i++) m.push([from + i * .1, 0, z, i < 3 ? WHITE : PALE]);
  // One for the bow.
  m.push(...glint(k, BOW + 13, .8, 1.5));
  // The bump: a puff to each side.
  const t = span(k, BUMP, BUMP + 10);
  if (t >= 0 && t < 1) for (const q of [-1, 1]) {
    const x = q * (.55 + .4 * swing(t));
    m.push([x, 0, .08, WHITE], [x + q * .1, 0, .22 + .2 * t, SILVER], [x - q * .1, 0, .4 + .3 * t, WHITE]);
    if (t < .6) m.push([x + q * .1, 0, .08, WHITE], [x, 0, .22, WHITE]);
  }
  return m;
}

export default {
  loop: LOOP,
  when: [],
  seats: [{ x: 0, y: 0, face: 3 }],
  least: 1,
  pose,
  stand: [{ x: X, y: (k: number) => Y(k) + .05, draw: sparkle }],
} satisfies Act;
