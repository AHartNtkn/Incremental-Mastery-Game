/** A small moment at the castle's drawbridge: the moat crocodile glides up to the edge, someone glances about, reaches out
 *  and boops it on the nose. Cross-eyed for a beat, then whoosh, both stalks shoot under like a snail's. A long wait. One
 *  eye comes up; then the other; then the whole snout, which goes ah... ah... CHOO, all over whoever did it. They stand
 *  dripping, and then both of them laugh. */
import type { Dot } from "../../../../../src/life/draw";
import type { Act, Arm, Hold, Pose } from "../../../../../src/life/figure";
import { mod, span, swing } from "../../../../../src/life/motion";
import { crocodile, type Croc } from "./moat-crocodile@perimeter.1";

const LOOP = 384;
const mix = (a: number, b: number, t: number) => a + (b - a) * t;
/** A value that rests between moves: each [from, to, value] is eased to from the one before. */
const track = (k: number, start: number, moves: [from: number, to: number, value: number][]) => {
  let v = start;
  for (const [a, b, to] of moves) if (k > a) v = mix(v, to, swing(span(k, a, b)));
  return v;
};

/** The frames at which things happen. */
const TAP = 110, DIVE = 132, ONE = 204, TWO = 232, SNOUT = 256, CHOO = 320, LAUGH = 342;

// Where things are, from the seat (at [.45, -1.3, .2] of the building): the crocodile's place, and how far it comes.
const CROC = { x: 2.95, y: -.03, z: -.1 }, NEAR = -.65;
const shift = (k: number) => track(k, 0, [[10, 70, NEAR], [TAP, TAP + 3, NEAR + .1], [TAP + 5, TAP + 12, NEAR], [CHOO, CHOO + 3, NEAR - .1], [CHOO + 6, CHOO + 16, NEAR], [352, 382, 0]]);
/** Their step toward the water, and back where they came in. */
const X = (k: number) => track(k, 0, [[66, 82, .15], [150, 162, 0], [164, 178, .2], [188, 198, .05], [292, 312, -.05], [354, 372, 0]]);
const Y = -.05;   // a little in front of the crocodile, so that the hand is over its nose
/** The top of its nose, from the seat: how far right, and its height on screen (y + z). */
const nose = (k: number) => ({ x: CROC.x + shift(k) - 1.58, up: CROC.y + CROC.z + .78 });

function croc(k: number): Croc {
  const eye = (first: boolean) => track(k, .5, [[18, 42, 1], [DIVE + (first ? 0 : 2), DIVE + (first ? 5 : 7), 0],
    first ? [ONE, ONE + 16, .56] : [TWO, TWO + 14, .56], [SNOUT + 4, SNOUT + 24, 1], [356, 378, .5]]);
  const under = (up: number) => track(k, 0, [[up, up + 30, 1], [DIVE + 3, DIVE + 10, 0], [SNOUT, SNOUT + 26, 1], [358, 380, 0]]);
  // Where each eye looks: at them, at its own nose, about.
  const at = (first: boolean): [number, number] => {
    if (k >= TAP + 4 && k < DIVE + 8) return [first ? 1 : -1, -1];
    if (k >= ONE && k < TWO + 20) return [track(k, -.3, [[ONE + 16, ONE + 20, 1], [ONE + 30, ONE + 34, -1]]), k < ONE + 34 ? 0 : .5];
    if (k >= 18 && k < 360) return [-1, k < TAP - 20 || k >= LAUGH ? 0 : .6];
    return [-.3, 0];
  };
  const blink = [50, 51, ONE + 24, ONE + 25, ONE + 26, TWO + 18, TWO + 19].includes(k) ? 1 : 0;
  const shut = Math.max(blink, track(k, 0, [[TAP + 1, TAP + 3, .7], [TAP + 7, TAP + 9, 0], [296, 306, 1], [CHOO + 14, CHOO + 20, 0]]));
  return {
    eyes: [eye(true), eye(false)], lids: shut, look: [at(true), at(false)],
    lean: [track(k, 0, [[36, 50, -.4], [DIVE, DIVE + 4, 0], [LAUGH, LAUGH + 10, -.3], [356, 368, 0]]), track(k, 0, [[36, 50, -.4], [DIVE, DIVE + 4, 0], [LAUGH, LAUGH + 10, .3], [356, 368, 0]])],
    snout: under(36) * track(k, 1, [[CHOO, CHOO + 3, .85], [CHOO + 6, CHOO + 14, 1]]), back: under(44),
    // Ah... ah... (nearly)... AH... choo.
    mouth: track(k, 0, [[282, 292, .35], [296, 302, .15], [306, 318, .75], [CHOO, CHOO + 3, 0]]),
    grin: track(k, 0, [[LAUGH, LAUGH + 8, 1], [358, 364, 0]]),
    ring: k > DIVE + 6 && k < DIVE + 36 ? (k - DIVE - 6) / 30 : 0,
    dx: 0, t: k,
  };
}

/** The reaching arm: how far out it is, 0 to 1, and it dips for the tap. */
const reach = (k: number) => track(k, 0, [[78, 102, .82], [TAP - 2, TAP + 2, 1], [TAP + 4, TAP + 8, .82], [142, 160, 0]]);
const reaching = (k: number) => k > 78 && k < 160;

// ---- The sneeze and the drips, placed by the body as it was drawn, so that they fit every kind. ----

const PALE = "#b0d3db", BLUE = "#7bb4e0", SHINE = "#faf3e0";
const rand = (n: number) => mod(Math.sin(n * 91.7) * 4373.3, 1);

const worn = (k: number): Hold => (s, p, hands) => {
  const dots: Dot[] = [];
  // Their shadow stops at the water's edge: over the crocodile it would make a grey ghost of it.
  s.floor = [-3, .4 - X(k), -3, 3];
  if (reaching(k)) {
    // From the shoulder (where the first, empty arm ends) to the nose, wherever their shoulder is.
    const [x, y, z] = hands[0], n = nose(k), t = reach(k);
    const hx = mix(x + .08, n.x - X(k), t), hz = mix(z - .3, n.up - Y - y, t) + (k < TAP ? .05 * Math.sin(Math.PI * span(k, 80, TAP)) : 0);
    for (let i = 0; i < 9; i++) s.ball("black", mix(x, hx, i / 8), y, mix(z, hz, i / 8), .075);
    s.ball("black", hx, y, hz, .11);
    // Boop! Three little strokes about the tip of its nose.
    if (k >= TAP && k < TAP + 12) {
      const far = k < TAP + 4 ? 0 : .1;
      for (const [ax, az] of [[0, 1], [.75, .75], [-.75, .75]]) for (const r of [.28, .42]) dots.push([hx + ax * (r + far), y, hz + az * (r + far) * 1.41, SHINE]);
    }
  }
  if (k < CHOO || k >= 380) return dots;
  const top = Math.max(...s.list.map((q) => q.hi[2])), front = -Math.min(...s.list.map((q) => q.lo[1]));
  const half = Math.min(.55, Math.max(...s.list.map((q) => q.hi[0]))), eyes = p.eyeline ?? top - .6;
  const y = -front - .02, drop = (x: number, z: number, big: boolean, c = BLUE) => {
    dots.push([x, y, z, c], [x, y, z + .14, PALE]);
    if (big) dots.push([x - .1, y, z, PALE], [x + .1, y, z, c], [x, y, z - .14, c]);
  };
  // The spray: a soft cloud from its snout, opening out over them.
  const n = nose(k), from = [n.x - X(k), n.up - Y - y - .1];
  for (let i = 0; i < 34; i++) {
    const t = (k - CHOO - rand(i) * 8) / (9 + rand(i + 7) * 4);
    if (t < 0 || t > 1) continue;
    const tx = mix(-half - .45, half, rand(i + 1)), tz = mix(eyes - .5, top + .45, rand(i + 2));
    drop(mix(from[0], tx, t), mix(from[1], tz, t) + .55 * t * (1 - t), i % 4 === 0, i % 7 === 0 ? SHINE : i % 2 ? BLUE : PALE);
  }
  // Drops that stay on them, sliding down, and others that fall from their head and sides to a puddle.
  const wet = k < 366 ? 1 : 1 - span(k, 366, 380);
  if (k >= CHOO + 9) {
    for (let i = 0; i < 9; i++) {
      if (rand(i + 30) > wet) continue;
      const slide = mod((k - CHOO) / (30 + rand(i) * 20) + rand(i + 3), 1);
      const x = p.at(eyes)[0] + mix(-half * .8, half * .8, mod(i * .39, 1)), z = mix(eyes - .15, .5, mod(i * .23, 1)) - .25 * slide;
      dots.push([x, y, z, SHINE], [x, y, z - .14, BLUE]);
    }
    for (let i = 0; i < 7; i++) {
      if (rand(i + 50) > wet) continue;
      const t = mod((k - CHOO) / 14 + i * .37, 1), x = [-half - .1, half + .1, -half * .6, half * .5, .02, -half - .2, -.2][i];
      const z0 = i < 2 || i === 5 ? eyes - .2 : i < 4 || i === 6 ? top + .02 : eyes - .35;
      drop(x, mix(z0, .06, t * t), false, i % 2 ? PALE : BLUE);
      dots.push([x, y, mix(z0, .06, t * t) + .28, SHINE]);
    }
    const w = half * swing(span(k, CHOO + 10, 350)) * wet;
    for (let x = -w - .2; w > .1 && x <= w + .2; x += .1) dots.push([x, y, 0, Math.abs(x) < w * .5 ? PALE : BLUE]);
  }
  return dots;
};

function pose(_i: number, k: number): Pose {
  const x = X(k), low: Arm[] = [[-1, .12, 0, -.32], [1, .12, 0, -.32]];
  const p: Pose = { dx: x, dy: Y, hold: worn(k), arms: low, blink: [24, 25, 190, 191, 250, 251].includes(k) };
  if (k >= 50 && k < 64) p.face = k < 57 ? 3 : 0;   // is anyone looking?
  if (x !== 0 && ((k >= 66 && k < 82) || (k >= 164 && k < 178) || (k >= 356 && k < 372))) p.step = Math.floor(k / 4) % 4;
  if (reaching(k)) {
    // One arm out to the nose, the other stuck out behind for balance.
    const t = reach(k);
    p.arms = [[-1, 0, 0, 0], [1, .12 + .2 * t, -.3 * t, -.32 + .3 * t]];
    p.blink = k >= TAP && k < TAP + 3;
  } else if (k >= 184 && k < 214) {
    // Where did it go? A shrug, to us.
    const t = swing(span(k, 184, 192)) - swing(span(k, 206, 214));
    p.face = 0;
    p.arms = [[-1, .12 + .28 * t, 0, -.32 + .34 * t], [1, .12 + .28 * t, 0, -.32 + .34 * t]];
  } else if (k >= 284 && k < CHOO) {
    // Uh oh: hands come up as it draws its breath.
    const t = swing(span(k, 292, 312));
    p.arms = [[-1, .12, .25 * t, -.32 + .38 * t], [1, .12, .25 * t, -.32 + .38 * t]];
    p.lean = -.04 * t;
  } else if (k >= CHOO && k < LAUGH) {
    // Stock still, eyes shut, arms held away from their sides.
    const t = swing(span(k, CHOO, CHOO + 5));
    p.face = k < CHOO + 12 ? 1 : 0;
    p.arms = [[-1, mix(.12, .4, t), 0, -.2], [1, mix(.12, .4, t), 0, -.2]];
    p.blink = k < CHOO + 16 || k === 340;
    if (k < CHOO + 6) p.dx = x - .08 * Math.sin(Math.PI * span(k, CHOO, CHOO + 6));
  } else if (k >= LAUGH && k < 358) {
    // And then they can't help it.
    p.face = 0;
    p.blink = true;
    p.hop = .14 * Math.abs(Math.sin((k - LAUGH) * Math.PI / 8));
    p.lean = .05 * Math.sin((k - LAUGH) * Math.PI / 8);
    p.arms = [[-1, -.14, .2, -.18], [1, -.14, .2, -.18]];
  }
  return p;
}

export default {
  loop: LOOP, when: [], instead: "moat-crocodile@perimeter.1",
  seats: [{ x: 0, y: 0, face: 1 }], least: 1,
  pose,
  stand: [{
    x: (k) => CROC.x + shift(k), y: CROC.y,
    // It sits lower than they do: their ground is the drawbridge, its own the water.
    draw: (s, k) => crocodile(s, croc(k)).map(([x, y, z, c]): Dot => [x, y, z + CROC.z, c]),
  }],
} satisfies Act;
