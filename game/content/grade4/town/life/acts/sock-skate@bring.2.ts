/** A small moment on the packing house's warm planks (buildings/bring.2, plank-deck): in bright green and blue striped socks, a look down
 *  at them, a walk to one end of the deck, a long low speed-skater's run with one sock stretched out behind, one spin,
 *  and then the deck runs out. They teeter on its very end, a sock kicked out to balance, over, back, further over...
 *  and are saved, and throw both arms up as if they had meant it. */
import { MATERIALS, type Dot, type Solids, type V3 } from "../../../../../src/life/draw";
import type { Act, Arm, Body, Face, Pose } from "../../../../../src/life/figure";
import { mod, span, swing } from "../../../../../src/life/motion";

/** The frames at which things happen. */
const OFF = 16, END = 58, CROUCH = 66, GO = 78, RISE = 134, SPIN = 138, SPUN = 162, EDGE = 180, WOBBLE = 182, SAFE = 228, PROUD = 254, LOOP = 320;
/** From the seat: the deck's left end where the run starts, where it rises to spin, and where it stops, half over the
 *  right end (plank-deck.py lays the boards from x -5.65 to 5.55, and the seat is at -2.2). */
const START = -2.9, UP = 3.2, STOP = 7.62;
/** The line skated: in front of the tubs and the saucer, on the boards, which reach y -2 (the seat is at -1.6). */
const LANE = -.3;

const ease = (k: number, a: number, b: number) => swing(span(k, a, b));
/** Even, but for its two ends. */
const even = (t: number) => { const u = Math.min(1, Math.max(0, t)), e = .15; return u < e ? u * u / (2 * e * (1 - e)) : u > 1 - e ? 1 - (1 - u) ** 2 / (2 * e * (1 - e)) : (u - e / 2) / (1 - e); };
function X(k: number) {
  if (k < OFF) return 0;
  if (k < GO) return START * even(span(k, OFF, END));
  // The run: slow to start, faster and faster, and then easing all the way to the end.
  if (k < RISE) { const t = span(k, GO, RISE); return START + (UP - START) * (t * t * (1.6 - .6 * t)); }
  if (k < EDGE) { const t = span(k, RISE, EDGE); return UP + (STOP - UP) * (1 - (1 - t) ** 1.7); }
  if (k < PROUD) return STOP;
  return STOP * (1 - even(span(k, PROUD, LOOP - 6)));
}
const Y = (k: number) => LANE * (ease(k, OFF, OFF + 10) - ease(k, LOOP - 18, LOOP - 6));

/** How far over the end they are leaning, -1 (safe side) to 1 (nearly gone). */
function tip(k: number) {
  const keys: [number, number][] = [[WOBBLE, 0], [188, .75], [196, -.45], [208, 1], [214, 1], [222, -.3], [SAFE, 0]];
  for (let i = 1; i < keys.length; i++) if (k >= keys[i - 1][0] && k < keys[i][0]) return keys[i - 1][1] + (keys[i][1] - keys[i - 1][1]) * ease(k, keys[i - 1][0], keys[i][0]);
  return 0;
}

const SOCK = ["#a5da74", "#3d6db5"], TOE = "#e16052";
type Point = [number, number, number];
/** A leg in a striped sock, from the hip to the heel, its turquoise toe `toe` further on. */
function sock(s: Solids, hip: Point, heel: Point, toe: Point, r = .12) {
  const n = 12, long = Math.hypot(heel[0] - hip[0], heel[1] - hip[1], heel[2] - hip[2]);
  for (let i = 0; i <= n; i++) {
    const t = i / n;
    s.ball(SOCK[Math.floor((1 - t) * long / .2) % 2], hip[0] + (heel[0] - hip[0]) * t, hip[1] + (heel[1] - hip[1]) * t, hip[2] + (heel[2] - hip[2]) * t, r);
  }
  s.ball(TOE, heel[0] + toe[0], heel[1] + toe[1], heel[2] + toe[2], .13, .75);
}

/** Puts the socks on: whatever this kind stands on is taken away and drawn again, striped. `push` (0 to 1): crouched, so
 *  far stretched behind. `kick` (0 to 1): the leg on the left flung out to the side. */
function socks(s: Solids, p: Body, push?: number, kick = 0) {
  const legs: { x: number; y: number; z: number; h: number }[] = [];
  s.list = s.list.filter((q) => {
    if (q.colour !== MATERIALS.black) return true;
    if (q.kind === "cone" && q.axis === 2 && q.c[2] < .3) { legs.push({ x: q.c[0], y: q.c[1], z: q.c[2], h: q.length }); return false; }
    // The feet, and the legs of one sitting.
    return !(q.kind === "ball" && q.r > .08 && q.c[2] < .3);
  });
  const fx = p.fx, fy = p.fy;
  if (push !== undefined) {
    // One knee bent under, one sock trailing a long way behind.
    sock(s, [0, -.1, .42], [fx * .28, -.1 + fy * .28, .1], [fx * .1, fy * .1, 0], .13);
    const back = .75 + .4 * push;
    sock(s, [-fx * .2, -.2 - fy * .2, .42], [-fx * back, -.2 - fy * back, .1 + .22 * push], [-fx * .08, -.08, 0], .13);
    return;
  }
  if (!legs.length) {
    // Kinds with no legs of the usual sort: stripe whatever small round things they stand on, and give them toes.
    for (const q of s.list) if (q.kind === "ball" && q.r <= .22 && q.r > .08 && q.c[2] < .5) {
      // Little paws under a round belly (the hamster's) are put out in front of it, to be seen.
      if (q.colour === MATERIALS.pink && q.r < .13) { for (const at of [q.c, q.lo, q.hi]) at[1] -= .34; q.colour = SOCK[q.c[0] < 0 ? 0 : 1]; }
      else q.colour = SOCK[Math.floor(q.c[2] / .15) % 2];
    }
    return;
  }
  for (const l of legs) {
    const hip: Point = [l.x, l.y, l.z + l.h], left = l.x < -.05;
    if (left && kick > 0) sock(s, [l.x, l.y - .15, l.z + l.h], [l.x - .3 - .6 * kick, l.y - .2, .1 + .8 * kick], [-.08, 0, 0], .11);
    else {
      // A little apart and in front, so that both show.
      const x = l.x * 1.2;
      sock(s, [x, l.y - .12, hip[2]], [x, l.y - .12, l.z + .03], [fx * .12, fy * .12, 0]);
    }
  }
}

/** Arms out to the sides, `up` from the shoulders, one raised and the other lowered by `skew`. */
const wings = (up: number, skew = 0, out = .44): Arm[] => [[-1, out, 0, up - skew], [1, out, 0, up + skew]];

function pose(_seat: number, k: number): Pose {
  let push: number | undefined, kick = 0;
  const p: Pose = { dx: X(k), dy: Y(k), face: 1 };
  p.hold = (s, body) => socks(s, body, push, kick);
  if (k < OFF) {
    // Look at these socks!
    return { ...p, face: 0, blink: k >= 6, hop: .1 * Math.sin(Math.PI * span(k, 7, 14)) * (k > 7 ? 1 : 0), arms: k >= 7 ? wings(.1, 0, .3) : [] };
  }
  if (k < END) return { ...p, face: 3, step: Math.floor((k - OFF) / 3) % 4 };
  if (k < CROUCH) return { ...p, face: k < END + 3 ? 0 : 1, blink: k === END + 5 };
  if (k < RISE) {
    // Down low, a rock back to wind up, then long strokes: the sock behind stretches and comes in.
    push = k < GO ? .5 * ease(k, CROUCH, GO - 3) : .5 - .5 * Math.cos((k - GO) * Math.PI / 9 + Math.PI / 2) ;
    const a = k < GO ? 0 : Math.sin((k - GO) * Math.PI / 18);
    return { ...p, sit: true, arms: [[-1, .06, -.3 * a, -.05], [1, .1, .42 * a - .1, .05 - .1 * Math.abs(a)]] };
  }
  if (k < SPIN) return { ...p, arms: wings(.05, 0, .3) };
  if (k < SPUN) {
    // Once round, arms drawn in as it goes.
    const face = ([1, 0, 3, 2, 1] as Face[])[Math.min(4, Math.floor((k - SPIN + 3) / 6))];
    const in_ = Math.sin(Math.PI * span(k, SPIN, SPUN));
    return { ...p, face, hop: .1 * in_, arms: face % 2 ? [[-1, .05, .3, .05], [1, .1, -.4, .15]] : wings(.2, 0, .46 - .18 * in_) };
  }
  if (k < EDGE) {
    // Gliding, pleased, eyes shut... and then not: that is the end of the deck.
    if (k < 171) return { ...p, blink: k > SPUN + 2, arms: [[-1, .04, .3, -.1], [1, .08, -.45, .12]] };
    const a = (k - 171) * .9;
    return { ...p, arms: [[-1, .1, .3 * Math.cos(a), .1 + .28 * Math.sin(a)], [1, .2, -.3 * Math.cos(a), .15 - .28 * Math.sin(a)]] };
  }
  if (k < SAFE) {
    const t = tip(k), a = (k - WOBBLE) * .8, flail = Math.abs(t);
    kick = Math.max(0, t);
    return { ...p, face: 0, lean: .24 * t, hop: k < WOBBLE + 4 ? .07 : 0, blink: k >= 208 && k < 215, arms: wings(.24, .12 * flail * Math.sin(a), .4) };
  }
  if (k < PROUD) {
    // Saved! And both arms go up, as if it had all been meant.
    const up = ease(k, SAFE + 3, SAFE + 9) - ease(k, PROUD - 6, PROUD);
    return { ...p, face: 0, hop: .14 * Math.sin(Math.PI * span(k, SAFE + 5, SAFE + 13)) * (k > SAFE + 5 && k < SAFE + 13 ? 1 : 0), blink: up > .9 && k > SAFE + 14, arms: up > .05 ? wings(.4 * up, 0, .44 - .06 * up) : [] };
  }
  if (k < LOOP - 6) return { ...p, face: 3, step: Math.floor((k - PROUD) / 3) % 4 };
  return { ...p, face: 0 };
}

const WHITE = "#faf3e0", PALE = "#b0d3db";
function marks(_s: Solids, k: number): Dot[] {
  const m: Dot[] = [], line = (from: V3, n: number, dx: number, c: string) => { for (let i = 0; i < n; i++) m.push([from[0] + i * dx, from[1], from[2], c]); };
  // Streaks behind, while the run is fast.
  if (k >= GO + 20 && k < RISE) for (const [x, z, n] of [[-1.5, .75, 6], [-1.7, .5, 8], [-1.6, 0, 5]]) line([x - mod(k, 4) * .08, 0, z], n, -.1, x === -1.7 ? WHITE : PALE);
  // Little arcs round the spin.
  if (k >= SPIN + 2 && k < SPUN - 2) for (let i = 0; i < 6; i++) {
    const a = (k - SPIN) * .55 + i * .16;
    for (const q of [0, Math.PI]) m.push([.75 * Math.cos(a + q), 0, .75 + .35 * Math.sin(a + q), i > 2 ? WHITE : PALE]);
  }
  // Over the edge: two quick strokes of alarm beside the head.
  if ((k >= 184 && k < 192) || (k >= 204 && k < 217)) for (const q of [-1, 1]) for (let i = 0; i < 3; i++) m.push([q * (.75 + .1 * i), 0, 2 + .14 * i, WHITE]);
  // A twinkle for the finish.
  const t = k - (SAFE + 12);
  if (t >= 0 && t < 14) { const x = .8, z = 2.1, far = t > 3 && t < 10 ? 2 : 1; m.push([x, 0, z, WHITE]); for (let i = 1; i <= far; i++) m.push([x - i * .1, 0, z, WHITE], [x + i * .1, 0, z, WHITE], [x, 0, z + i * .142, WHITE], [x, 0, z - i * .142, WHITE]); }
  return m;
}

export default {
  loop: LOOP,
  when: [],
  seats: [{ x: 0, y: 0, face: 1 }],
  least: 1,
  pose,
  stand: [{ x: X, y: (k: number) => Y(k) + .02, draw: marks }],
} satisfies Act;
