/** A small moment on the packing house's golden slide (buildings/bring.2): a run up it the wrong way, hopping the balls, to
 *  just short of the landing, where the feet go like mad and get nowhere. A moment to think about it, and then all the way
 *  down again on their tummy, boing, boing over the balls, and very pleased about it. */
import type { Dot, Solids } from "../../../../../src/life/draw";
import type { Act, Arm, Pose } from "../../../../../src/life/figure";
import { span, swing } from "../../../../../src/life/motion";

const LOOP = 180;
const PIXEL = .1414;
const mix = (a: number, b: number, t: number) => a + (b - a) * t;

/** Heights up the picture (y and z of the building's units, added, as the camera adds them). From middle-slide.py and
 *  building.py: the golden strip runs from 1.24 up under the landing at about 4.35, and its balls, .36 round, lie about
 *  1.8 and 2.9. Seat 0 (building.json) is at 1.0. */
const SEAT = 1.0;
const BOTTOM = 1.35, GAP = 2.3, OVER = 3.42, HIGH = 3.75;

// The frames at which things happen.
const WIND = 14, HOP1 = 28, LAND1 = 40, HOP2 = 46, LAND2 = 58, PEDAL = 68, THINK = 98, SLIDE = 112, BOING1 = 118, DOWN1 = 130, BOING2 = 132, DOWN2 = 144, TURN = 150;

/** Where on the slide their feet are, or would be but for a hop, and how high over it they are. */
function where(k: number): [at: number, over: number] {
  /** A hop from one bare patch of the slide to the next, clear over the ball between. */
  const hop = (a: number, b: number, from: number, to: number): [number, number] => {
    const t = span(k, a, b);
    return [mix(from, to, t), .85 * Math.sin(Math.PI * t)];
  };
  if (k < HOP1) return [BOTTOM, 0];
  if (k < LAND1) return hop(HOP1, LAND1, BOTTOM, GAP);
  if (k < HOP2) return [GAP, 0];
  if (k < LAND2) return hop(HOP2, LAND2, GAP, OVER);
  if (k < PEDAL) return [mix(OVER, HIGH, swing(span(k, LAND2, PEDAL))), 0];
  // Feet going: up a little, back a little, up again, and each time not quite so far.
  if (k < THINK) return [HIGH - .2 * (.5 - .5 * Math.cos((k - PEDAL) * 2 * Math.PI / 12)) - .12 * span(k, PEDAL, THINK), 0];
  const top = HIGH - .12;
  if (k < SLIDE) return [top, 0];
  if (k < BOING1) { const t = span(k, SLIDE, BOING1); return [mix(top, OVER, t * t), 0]; }
  if (k < DOWN1) return hop(BOING1, DOWN1, OVER, GAP);
  if (k < BOING2) return [GAP, 0];
  if (k < DOWN2) return hop(BOING2, DOWN2, GAP, BOTTOM);
  return [BOTTOM, 0];
}

const HANG: Arm[] = [[-1, .05, 0, -.32], [1, .05, 0, -.32]];
const up = (out = .2, high = .46): Arm[] => [[-1, out, .04, high], [1, out, .04, high]];
/** One hand over the other, reaching for the landing. */
const paw = (first: boolean): Arm[] => [[-1, .2, .08, first ? .48 : .2], [1, .2, .08, first ? .2 : .48]];

function doing(k: number): Pose {
  const blink = [6, 7, 171, 172].includes(k);
  // A look up the slide.
  if (k < WIND) return { face: 2, arms: HANG, blink };
  // Winding up: running on the spot, arms pumping.
  if (k < HOP1) return { face: 2, step: Math.floor((k - WIND) / 3) % 4, arms: paw(k % 8 < 4).map(([s, o, f, u]): Arm => [s, o, f, u - .36]) };
  if (k < LAND1 || (k >= HOP2 && k < LAND2)) return { face: 2, step: 1, arms: up() };
  if (k < PEDAL) return { face: 2, step: Math.floor(k / 3) % 4, arms: paw(k % 8 < 4) };
  if (k < THINK) return { face: 2, step: k % 4 < 2 ? 1 : 3, lean: .07 * Math.sin((k - PEDAL) * Math.PI / 6), arms: paw(k % 8 < 4) };
  // The feet stop. A look round at us: oh well.
  if (k < SLIDE) return k < THINK + 3 || k >= SLIDE - 3 ? { face: 2, arms: up(.24, .4) } : { face: 0, blink: k >= THINK + 7 && k < THINK + 10, arms: [[-1, .3, 0, .2], [1, .3, 0, .2]] };
  // On their tummy, arms stretched out above, swaying.
  if (k < DOWN2) return { face: 2, lean: .06 * Math.sin((k - SLIDE) * .4), arms: up() };
  if (k < TURN) return { face: 2, arms: up(.3, .25) };
  // Very pleased: turns to us, a happy wiggle from side to side, eyes shut with joy for part of it.
  if (k < 170) {
    const wiggle = Math.sin((k - TURN) * Math.PI / 5);
    return { face: 0, blink: k >= TURN + 10 && k < TURN + 16, lean: .11 * wiggle, arms: [[-1, .3, .05, .14 + .1 * wiggle], [1, .3, .05, .14 - .1 * wiggle]] };
  }
  return { face: k < 175 ? 0 : 2, arms: HANG, blink };
}

/** Off the ground their shadow would hang in the air: they are held a little up, and cut off a pixel below. */
const LIFT = .6;

function pose(_seat: number, k: number): Pose {
  const p = doing(k), [at, over] = where(k);
  // Pleased: two little bounces.
  const joy = k >= TURN && k < TURN + 20 ? .16 * Math.abs(Math.sin((k - TURN) * Math.PI / 10)) : 0;
  return { ...p, dy: at - SEAT - LIFT + PIXEL, hop: LIFT + over + joy, sunk: PIXEL };
}

const WHITE = "#faf3e0", PALE = "#b0d3db";
function marks(_s: Solids, k: number): Dot[] {
  const m: Dot[] = [], [at] = where(k);
  // A dot so many pixels right of and above the frame-k feet (without the hop).
  const dot = (i: number, h: number, c: string) => m.push([i * .1 + .001, 0, at - SEAT + h * PIXEL, c]);
  // Feet going like mad: little puffs thrown down and out from under them.
  if (k >= PEDAL + 1 && k < THINK) {
    const t = ((k - PEDAL) % 6) / 6;
    for (const q of [-1, 1]) {
      const i = Math.round(q * (4 + 4 * t)), h = Math.round(1 - 4 * t);
      dot(i, h, WHITE); dot(i + q, h, WHITE); if (t < .5) { dot(i, h + 1, WHITE); dot(i + q, h - 1, PALE); }
    }
  }
  // Sliding: two soft streaks left behind, above.
  if (k >= BOING1 && k < DOWN2) for (const q of [-1, 1]) for (let h = 2; h < 9; h++) {
    if (where(Math.max(SLIDE, k - 8))[0] > at + h * PIXEL) dot(q * 7, h, h < 5 ? WHITE : PALE);
  }
  // The bottom: a puff to each side.
  const t = span(k, DOWN2, DOWN2 + 8);
  if (t > 0 && t < 1) for (const q of [-1, 1]) {
    const i = Math.round(q * (5 + 3 * swing(t)));
    dot(i, 0, WHITE); dot(i + q, 1 + Math.round(2 * t), PALE); if (t < .6) { dot(i + q, 0, WHITE); dot(i, 1, WHITE); }
  }
  return m;
}

export default {
  loop: LOOP,
  when: [],
  seats: [{ x: 0, y: 0, face: 2 }],
  least: 1,
  pose,
  stand: [{ x: 0, y: (k: number) => where(k)[0] - SEAT - .05, draw: marks }],
} satisfies Act;
