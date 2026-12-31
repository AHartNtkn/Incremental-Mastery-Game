/** Picnic: lunch on a gingham blanket. They take slow bites in turn and now and then lean over to chat. */
import type { Solids } from "../../../../../src/life/draw";
import type { Act, Arm, Face, Hold, Pose, Thing } from "../../../../../src/life/figure";
import { mod, swing } from "../../../../../src/life/motion";

const LOOP = 96;
const SEATS: { x: number; y: number; face: Face }[] = [{ x: -2.15, y: -.45, face: 1 }, { x: 2.15, y: -.45, face: 3 }, { x: -1.05, y: 1.25, face: 0 }, { x: 1.05, y: 1.25, face: 0 }];
const CREAM = "#f6f0dc", LIGHT = "#9fc0e4", BLUE = "#4a7fc4";

function blanket(s: Solids) {
  const nx = 7, ny = 5, a = .76, b = .76, x0 = -nx * a / 2, y0 = -ny * b / 2;
  for (let i = 0; i < nx; i++) {
    for (let j = 0; j < ny; j++) {   // gingham: cream, light where one stripe runs, blue where two cross
      s.box([CREAM, LIGHT, BLUE][Number(i % 2 === 0) + Number(j % 2 === 0)], x0 + a * (i + .5), y0 + b * j, 0, a, b, .05);
    }
  }
  for (let j = 0; j < 12; j++) {   // a short fringe at both ends
    for (const q of [-1, 1]) s.box(CREAM, q * (nx * a / 2 + .09), y0 + .1 + j * .31, 0, .18, .12, .05);
  }
}

/** A half sandwich standing on its long side: crust, pale crumb, and a stripe of filling. */
function wedge(s: Solids, x: number, y: number, z: number, w: number, h: number, d: number) {
  s.gable("#d8934a", x, y, z, w, d, h);
  s.gable("#fff0c0", x, y - .03, z + .02, w * .82, .04, h * .82);
  s.box("#4aa35c", x, y - .06, z + h * .14, w * .66, .04, .11);
  s.box("#d9483f", x, y - .07, z + h * .14 + .11, w * .54, .04, .1);
}

/** A plate with two halves. */
function lunch(s: Solids, _k: number, thing?: Thing) {
  if (thing) return;
  s.cyl("#f6f3ea", 0, 0, .06, .66, .07);
  wedge(s, -.32, .08, .13, .72, .7, .24); wedge(s, .34, -.24, .13, .72, .7, .24);
}
/** A yellow lunchbox, shut, with its handle up; or, in the middle of it all, an upgrade's own thing. */
function tin(s: Solids, k: number, thing?: Thing) {
  if (thing) return thing(s, 0, 0, 0, k);
  s.box("#f2bd3a", 0, 0, .08, .95, .55, .46);
  s.box("#ea8a3c", 0, -.02, .54, .99, .59, .14);
  s.box("#f6f3ea", 0, -.05, .4, .2, .05, .22);
  for (const q of [-1, 1]) s.box("#38343f", q * .22, .24, .68, .09, .09, .22);
  s.box("#38343f", 0, .24, .86, .53, .09, .09);
}
function apple(s: Solids, _k: number, thing?: Thing) {
  if (thing) return;
  s.ball("apple", 0, 0, .4, .34, .95);
  s.cyl("darkwood", 0, 0, .66, .06, .24);
  s.ball("#7dbb55", .17, -.02, .86, .13, .55);
}

/** 0, up to 1, held, back to 0; wraps round the loop. */
function swell(k: number, start: number, rise: number, stay: number, fall: number) {
  const t = mod(k - start, LOOP);
  if (t < rise) return swing(t / rise);
  if (t < rise + stay) return 1;
  return swing(1 - (t - rise - stay) / fall);
}

const sandwich: Hold = (s, p, hands) => { const [x, y, z] = hands[0]; wedge(s, x + p.fx * .16, y - .2, z - .08, .56, .46, .14); };
/** A slice of apple: a half moon of pale flesh in its red skin. */
const slice: Hold = (s, p, hands) => {
  const [hx, y, hz] = hands[0], x = hx + p.fx * .1, z = hz + (p.fx ? .08 : 0);
  for (let i = 0; i < 7; i++) {
    const a = Math.PI * (1 + i / 6);
    s.ball("#d63c3c", x + .23 * Math.cos(a), y - .16, z + .08 + .23 * Math.sin(a), .09);
  }
  for (const [i, n] of [[0, 5], [1, 3], [.5, 4]]) {
    for (let j = 0; j < n; j++) s.ball("#fbeeb8", x + (j - (n - 1) / 2) * .09, y - .22, z + .08 - i * .08, .08);
  }
};

/** By seat: which arm (the near one in a side view), what it holds, when it bites, when it chats and which way it leans. */
const WHO: [-1 | 1, Hold, number, number, number][] = [[-1, sandwich, 0, 58, 1], [1, slice, 26, 84, -1], [-1, slice, 50, 8, 1], [1, sandwich, 72, 34, -1]];
function pose(i: number, k: number): Pose {
  const [side, food, bite, talk, way] = WHO[i];
  const u = swell(k, bite, 16, 12, 16), c = swell(k, talk, 10, 12, 12), since = mod(k - bite, LOOP);
  const nib = .035 * Math.max(0, Math.sin(Math.PI * (k - bite - 16) / 4)) * (16 <= since && since < 28 ? 1 : 0);
  const face = SEATS[i].face, profile = face === 1 || face === 3;
  const arm: Arm = profile ? [side, .1, .34 - .1 * u, -.06 + .4 * u - nib]   // in profile it can come higher without hiding the eyes
    : [side, .16 - .32 * u, .24 - .04 * u, -.14 + .28 * u - nib];
  const q: Pose = { sit: true, arms: [arm], hold: food, lean: .12 * way * c, blink: mod(k - [11, 37, 63, 89][i], LOOP) < 2 };
  if (profile) q.dx = (face === 1 ? .14 : -.14) * c;
  return q;
}

export default {
  loop: LOOP,
  when: ["lunch"],
  seats: SEATS,
  least: 2,
  pose,
  flat: [blanket],
  stand: [{ x: -.45, y: -.95, draw: lunch }, { x: .05, y: .1, draw: tin }, { x: .55, y: -1.4, draw: apple }],
} satisfies Act;
