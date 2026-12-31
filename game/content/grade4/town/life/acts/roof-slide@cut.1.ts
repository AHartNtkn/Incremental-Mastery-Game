/** A very serious test of which stripe of the ribbon shop's roof is faster: timed with a stopwatch, the dark one sitting
 *  neatly, the light one on the belly (exactly the same), and then the seam between them, spinning. A big tick. */
import type { Arm, Act, Hold, Pose } from "../../../../../src/life/figure";
import type { Dot } from "../../../../../src/life/draw";
import { span, swing } from "../../../../../src/life/motion";

const LOOP = 480;
const ease = (k: number, a: number, b: number) => swing(span(k, a, b));
const mix = (a: number, b: number, t: number) => a + (b - a) * t;

// The roof (stripy-roof.py), in the building's units. A height "v" is y + z, as the camera adds them: the gutter ledge is
// at 6.05 and the ridge at 9.6. The stripes left of the great scissors are dark, then light.
const AT = { x: -3, v: .6 + 6.9 };
const DARK = -3.39, SEAM = -2.825, LIGHT = -2.26;
const TOP = 8.9, GUTTER = 6.7;   // where one sits, at the top and with the feet against the gutter
const PIXEL = .1414, HOP = 1;

/** Someone at x, v on the roof. Lifted clear of the line `sunk` cuts at, which takes away the shadow meant for the ground. */
const put = (x: number, v: number, pose: Pose): Pose => ({ ...pose, dx: x - AT.x, dy: v - AT.v - HOP + PIXEL, hop: HOP, sunk: PIXEL });

const LAP: Arm[] = [[-1, .04, .16, -.24], [1, .04, .16, -.24]];
const BRACE: Arm[] = [[-1, .3, .05, -.12], [1, .3, .05, -.12]];
const AHEAD: Arm[] = [[-1, .3, .36, -.3], [1, .3, .36, -.3]];
const WATCH: Arm[] = [[-1, .04, .16, -.24], [1, .28, .2, .08]];
/** Feet kicked up behind, as of one lying on their front. */
const KICKED: [number, number, number][] = [[.5, -.2, 1.25], [.5, -.2, 1.25]];

/** The stopwatch in the right hand, a little below the eyes; `click` presses its button. */
const watch = (click: boolean): Hold => (s, p, hands) => {
  const [x, y, z] = hands[hands.length - 1], up = p.eyeline === undefined ? z + .08 : Math.min(z + .2, p.eyeline - .3);
  s.disc("brass", x, y - .14, up, .3, .1);
  s.disc("white", x, y - .17, up, .21, .04);
  s.box("brass", x, y - .14, up + .27, .14, .1, click ? .06 : .16);
  return [[x, y - .18, up, "#2b2140"], [x, y - .18, up + .14, "#2b2140"], [x + .1, y - .18, up, "#2b2140"]];
};
const thumb: Hold = (s, _p, hands) => {
  const [x, y, z] = hands[hands.length - 1];
  s.ball("cream", x, y - .05, z, .17);
  for (const up of [.16, .28, .4, .5]) s.ball("cream", x, y - .05, z + up, .09);
};
const chalk = (mat: string): Hold => (s, _p, hands) => {
  const [x, y, z] = hands[hands.length - 1];
  s.box(mat, x, y - .12, z - .12, .14, .12, .26);
};

/** Down from the top: gathering speed, then the feet brake against the gutter. */
const down = (k: number, a: number, b: number) => { const t = span(k, a, b); return t < .75 ? t * t / .75 : 1 - (1 - t) ** 2 * 4; };

/** Up on all fours, from one stripe's foot to another's top. */
function climb(k: number, a: number, b: number, from: number, to: number): Pose {
  const t = ease(k, a, b), s = Math.floor((k - a) / 6) % 2;
  return put(mix(from, to, t), mix(GUTTER, TOP, t), {
    face: 2, sit: true, lean: s ? .08 : -.08,
    arms: [[-1, .22, .34, s ? .02 : -.3], [1, .22, .34, s ? -.3 : .02]],
    legs: [[.14, -.38, s ? -.06 : .14], [.14, -.38, s ? .14 : -.06]],
  });
}

const looking = (x: number, k: number, a: number, face: 0 | 2 = 0): Pose =>
  put(x, GUTTER, { face, sit: true, arms: WATCH, hold: watch(k < a + 4), look: [1, -1], lean: k > a + 12 ? .05 : 0, blink: k >= a + 15 && k < a + 18 });

function pose(_seat: number, k: number): Pose {
  const blink = [6, 7, 70, 71, 140, 141, 252, 253, 366, 367, 477, 478].includes(k);
  // On the ridge, stopwatch ready. Click.
  if (k < 30) return put(DARK, TOP, { sit: true, blink, arms: WATCH, hold: watch(k >= 22 && k < 27), look: k < 22 ? [1, -1] : [0, -1] });
  // The dark stripe, sitting very neatly.
  if (k < 56) return put(DARK, mix(TOP, GUTTER, down(k, 30, 56)), { sit: true, arms: LAP });
  if (k < 62) return put(DARK, GUTTER, { sit: true, arms: LAP, lean: k < 59 ? .07 : -.04, blink: true });
  if (k < 90) return looking(DARK, k, 62);
  // Chalks a mark beside them.
  if (k < 112) {
    const x = mix(DARK, DARK + .3, ease(k, 88, 94));
    const up = k >= 94 && k < 106 ? (k < 100 ? .02 : -.24) : -.1;
    return put(x, GUTTER, { sit: true, arms: [[-1, .34, .1, up], [1, .04, .16, -.24]], hold: chalkLeft, look: [-1, -1] });
  }
  if (k < 150) return climb(k, 112, 150, DARK + .3, LIGHT);
  // The light stripe: flat on the front, arms out ahead.
  if (k < 172) return put(LIGHT, TOP, k < 156 ? { sit: true, arms: LAP, blink } : { sit: true, legs: KICKED, arms: k < 164 ? WATCH : AHEAD, hold: k < 164 ? watch(k >= 159) : undefined });
  if (k < 198) return put(LIGHT, mix(TOP, GUTTER, down(k, 172, 198)), { sit: true, legs: KICKED, arms: AHEAD });
  if (k < 204) return put(LIGHT, GUTTER, { sit: true, legs: KICKED, arms: AHEAD, blink: true, lean: k < 201 ? .07 : -.04 });
  if (k < 232) return looking(LIGHT, k, 204);
  if (k < 254) {
    const x = mix(LIGHT, LIGHT - .35, ease(k, 230, 236));
    const up = k >= 236 && k < 248 ? (k < 242 ? .02 : -.24) : -.1;
    return put(x, GUTTER, { sit: true, arms: [[-1, .04, .16, -.24], [1, .34, .1, up]], hold: chalk("red"), look: [1, -1], blink });
  }
  // The same! Scratches their head.
  if (k < 292) {
    const r = k >= 262 && k < 286 ? (Math.floor(k / 3) % 2 ? .06 : -.04) : 0;
    return put(LIGHT - .35, GUTTER, { sit: true, arms: [[-1, .14 + r, 0, .48], [1, .04, .16, -.24]], lean: .1 * (ease(k, 256, 262) - ease(k, 286, 292)), look: [1, 1], blink: k >= 276 && k < 279 });
  }
  if (k < 326) return climb(k, 292, 326, LIGHT - .35, SEAM);
  if (k < 344) return put(SEAM, TOP, { sit: true, blink: k >= 328 && k < 330, arms: WATCH, hold: watch(k >= 336 && k < 341), look: [1, -1] });
  // Down the seam, half on each, slowly round and round: a turn and a half.
  if (k < 394) {
    const turn = Math.floor(ease(k, 344, 394) * 6 + .5);
    return put(SEAM, mix(TOP, GUTTER, ease(k, 344, 394)), { face: (turn % 4) as 0 | 1 | 2 | 3, sit: true, arms: BRACE });
  }
  // Arrived backwards. Sits a moment, and looks at the watch that way.
  if (k < 404) return put(SEAM, GUTTER, { face: 2, sit: true, arms: LAP, lean: k < 397 ? .07 : 0 });
  if (k < 416) return put(SEAM, GUTTER, { face: 1, sit: true, arms: WATCH, hold: watch(k < 408) });
  if (k < 432) return put(SEAM, GUTTER, { sit: true, arms: [[1, .04, .16, -.24], [-1, .42, .1, .3]], hold: thumb, wink: k >= 421 && k < 427 ? 1 : undefined });
  // Shuffles over, chalks a big tick beside them, and admires it.
  if (k < 446) {
    const t = ease(k, 430, 436);
    return put(mix(SEAM, LIGHT + .3, t), GUTTER, { sit: true, arms: [[-1, .4, .1, k < 436 ? -.1 : k < 440 ? -.22 : mix(-.22, .34, span(k, 440, 446))], [1, .04, .16, -.24]], hold: chalkLeft, look: [-1, 0] });
  }
  if (k < 458) return put(LIGHT + .3, GUTTER, { sit: true, arms: LAP, look: [-1, 1], blink: k >= 452 && k < 455 });
  if (k < 476) return climb(k, 458, 476, LIGHT + .3, DARK);
  return put(DARK, TOP, { sit: true, blink, arms: WATCH, hold: watch(false), look: [1, -1] });
}
const chalkLeft: Hold = (s, p, hands) => chalk("white")(s, p, [hands[0]]);

/** Chalk on the roof: a stroke from one point to another, in pixels, as far along as `t`, with a shade under it so that it
 *  reads on either blue. */
function stroke(x0: number, v0: number, x1: number, v1: number, t: number, colour: string): Dot[] {
  const n = Math.round(Math.hypot(x1 - x0, (v1 - v0) * .707) * 10), under: Dot[] = [], over: Dot[] = [];
  for (let i = 0; i <= n * Math.min(1, t) && t > 0; i++) {
    const x = x0 - AT.x + (x1 - x0) * i / n, v = v0 - AT.v + (v1 - v0) * i / n;
    for (const dx of [0, .1]) {
      under.push([x + dx, v - PIXEL, 0, "#233461"]);
      over.push([x + dx, v, 0, colour]);
    }
  }
  return [...under, ...over];
}

function marks(k: number): Dot[] {
  // One stroke for each timing, just alike, and then the tick.
  const one = (x: number, a: number) => stroke(x, 6.45, x, 7.3, span(k, a, a + 10), "#ffeea2");
  const dots = [
    ...one(DARK - .4, 94), ...one(LIGHT + .2, 236),
    ...stroke(SEAM - .75, 8.15, SEAM - .35, 7.45, span(k, 436, 440), "#faf3e0"),
    ...stroke(SEAM - .35, 7.45, SEAM + .35, 9.05, span(k, 440, 446), "#faf3e0"),
  ];
  // They wear away, a little at a time, before it all begins again.
  const gone = span(k, 462, 478);
  return dots.filter((_, i) => ((i * 7) % 11) / 11 >= gone);
}

export default {
  loop: LOOP,
  when: [],
  seats: [{ x: 0, y: 0, face: 0 }],
  least: 1,
  pose,
  flat: [(_s, k) => marks(k)],
} satisfies Act;
