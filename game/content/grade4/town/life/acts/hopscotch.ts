/** Hopscotch: one hops down a chalk court and back, arms out; company watches and cheers at the far end. */
import type { Dot, Solids } from "../../../../../src/life/draw";
import { THING, type Act, type Arm, type Face, type Pose } from "../../../../../src/life/figure";
import { span, swing } from "../../../../../src/life/motion";
import { C45 } from "../../../../../src/life/pixels";

// Chalk: three clean colours, deep enough to read on cream and on tan.
const ROSE = "#d34a72", BLUE = "#2f78c4", GREEN = "#2f8f5b";
/** Drawn pixel by pixel, so that the lines stay one clean pixel of chalk: 8 across to a square, 6 deep. */
function court(_s: Solids): Dot[] {
  const px = new Map<string, [number, number, string]>(), mid = 64;   // the screen row of the court's middle line, y=-.5
  const put = (c: number, r: number, colour: string) => px.set(`${c},${r}`, [c, r, colour]);
  ([[false, BLUE], [false, BLUE], [true, ROSE], [false, BLUE], [true, ROSE], [false, GREEN]] as const).forEach(([two, colour], i) => {
    const l = -24 + 8 * i;
    for (const [top, bot] of two ? [[-6, 0], [0, 6]] : [[-3, 3]]) {
      for (let c = l; c <= l + 8; c++) { put(c, top, colour); put(c, bot, colour); }
      for (let r = top; r <= bot; r++) { put(l, r, colour); put(l + 8, r, colour); }
    }
  });
  return [...px.values()].map(([c, r, colour]): Dot => [(c + .5) / 10, (THING.foot - (mid + r) - .5) / (10 * C45), 0, colour]);
}

const XS = [-2.85, ...Array.from({ length: 6 }, (_, i) => -2 + i * .8)];
const H = 7, TURN = 6;   // frames to a hop, frames to turn round

function hopper(k: number): Pose {
  const half = 6 * H + TURN, back = k >= half, n = k - (back ? half : 0), xs = back ? [...XS].reverse() : XS;
  let face: Face = back ? 3 : 1, air = 0, up = 0, dip = 0, x: number;
  if (n < 6 * H) {
    const i = Math.floor(n / H), t = n % H;
    x = xs[i];
    if (t >= 3) {   // in the air, frames 3..6
      const u = (t - 2) / 5;
      air = Math.sin(Math.PI * u); x += (xs[i + 1] - xs[i]) * swing(u); up = .42 * air;
    } else dip = i || back || t === 2 ? [-.14, -.06, -.14][t] : 0;
  } else {        // landed at the end: settle, look round at us, turn
    const t = n - 6 * H;
    x = xs[xs.length - 1]; dip = t === 0 ? -.14 : 0;
    if (t >= 2) face = t < 5 ? 0 : back ? 1 : 3;
  }
  const lift = .12 * air + (dip ? dip * .6 : 0);
  let arms: Arm[];
  if (face === 0) arms = [[-1, .42, 0, .08], [1, .42, 0, .08]];
  else {   // one hand ahead on the far side and one trailing on the near side, both low so neither crosses the face
    const far = face === 1 ? 1 : -1;
    arms = [[far, .1, .42, -.32 + lift], [far === 1 ? -1 : 1, .1, -.45, -.08 + lift]];
  }
  return { dx: x - XS[0], face, hop: air ? up : dip, arms, blink: [44, 45, 92, 93].includes(k) };
}

function pose(i: number, k: number): Pose {
  if (i === 0) return hopper(k);
  const s = Math.sin(2 * Math.PI * k / 48 + (i - 1) * 1.9);
  let c = 0, hop = 0;
  if (i === 1) {   // hands up as the hopper gets to the far end
    c = swing(span(k, 38, 44)) * (1 - swing(span(k, 54, 62)));
    if (44 <= k && k < 52) hop = .14 * Math.sin(Math.PI * (k - 43) / 9);
  }
  const arms = ([-1, 1] as const).map((q): Arm => [q, .14 + .06 * c, .06, -.32 + .84 * c]);
  return { lean: .06 * s, arms, hop, blink: (i === 1 ? [17, 18, 70, 71] : [31, 32, 83, 84]).includes(k) };
}

export default {
  loop: 96,
  when: ["recess"],
  seats: [{ x: -2.85, y: -.5, face: 1 }, { x: 1.3, y: 2.15, face: 0 }, { x: -.9, y: 2.3, face: 0 }],
  least: 1,
  pose,
  flat: [court],
} satisfies Act;
