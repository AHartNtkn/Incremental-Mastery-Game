/** A small moment at the castle moat: someone tiptoes along the stone edge, wobbles, windmills, hangs there for one long
 *  moment and plops in; comes up wearing a lettuce leaf, finds it rather nice, floats on their back spouting like a
 *  fountain, then climbs out, shakes dry (off flies the leaf) and strolls back to where they began. */
import type { Dot, Solids } from "../../../../../src/life/draw";
import type { Act, Arm, Face, Hold, Pose } from "../../../../../src/life/figure";
import { mod, span, swing } from "../../../../../src/life/motion";

const LOOP = 276;
const ease = (k: number, a: number, b: number) => swing(span(k, a, b));
const mix = (a: number, b: number, t: number) => a + (b - a) * t;
/** A path through [frame, value] points, easing from each to the next. */
const path = (k: number, points: [number, number][]) => {
  let v = points[0][1];
  for (let i = 1; i < points.length; i++) if (k > points[i - 1][0]) v = mix(points[i - 1][1], points[i][1], ease(k, points[i - 1][0], points[i][0]));
  return v;
};

/** The frames at which things happen. */
const TIP = 98, PLOP = 112, UP = 132, FLOAT = 164, TURN = 208, CLIMB = 222, OUT = 236, FLICK = 244, BACK = 256;

// Where they are, from the seat: the stone edge is y 0, the water y .15 to 1.1 and x -4.3 to .46.
const X = (k: number) => path(k, [[8, 0], [52, -1.6], [96, -1.6], [PLOP, -1.75], [FLOAT, -1.75], [TURN, -2.7], [CLIMB, -2.1], [BACK, -2.1], [LOOP - 6, 0]]);
const Y = (k: number) => path(k, [[TIP, 0], [PLOP, .55], [CLIMB, .55], [OUT, .05], [BACK, .05], [LOOP - 6, 0]]);
/** How far into the moat: 0 out of it, 1 floating as they are then, and 2 right under. */
const wet = (k: number) => path(k, [[TIP + 6, 0], [PLOP + 4, 2], [UP - 8, 2], [UP + 6, 1], [CLIMB, 1], [OUT, 0]]);
/** How high their eyes are over the water on screen, while in it. */
const gap = (k: number) => path(k, [[FLOAT - 4, .42], [FLOAT + 8, .24], [TURN - 4, .24], [TURN + 8, .42]]) + .04 * Math.sin((k - UP) / 4);
const floating = (k: number) => k >= FLOAT && k < TURN;
const spouting = (k: number) => k >= FLOAT + 14 && k < TURN - 8;

// ---- What they wear and show while in the water, placed by the body as it was drawn, so that it fits every kind. ----

/** A lettuce leaf for a hat: a crinkled brim drooping on both sides of a paler middle. */
function leaf(s: Solids, x: number, y: number, z: number) {
  s.ball("lettuce", x, y, z, .27, .55);
  for (const [dx, dz, r] of [[-.29, -.08, .17], [.3, -.11, .16], [-.14, .07, .15], [.16, .06, .14]]) s.ball(dx < 0 ? "lightleaf" : "lettuce", x + dx, y - .04, z + dz, r, .6);
  s.ball("#a5da74", x + .02, y - .2, z + .06, .11, .6);
}

const inMoat = (k: number): Hold => (s, p) => {
  const top = Math.max(...s.list.map((q) => q.hi[2])), front = -Math.min(...s.list.map((q) => q.lo[1])), half = Math.max(...s.list.map((q) => q.hi[0]));
  const eyes = p.eyeline ?? top - .5, w = wet(k);
  const deep = w <= 1 ? w * Math.max(0, eyes - front - gap(k)) : mix(Math.max(0, eyes - front - gap(k)), top + .5, w - 1);
  const dots: Dot[] = [];
  /** A height over the water as it is seen, at depth y, in the body's own measure. */
  const over = (y: number, h: number) => deep + h - y;
  if (k >= UP - 8 && k < FLICK) {
    const [x] = p.at(top);
    leaf(s, x, 0, Math.max(top + .02, eyes + .36) + p.up);
  }
  if (k >= UP && k < CLIMB - 4) {
    const y = -half * .5;
    if (floating(k)) {
      // On their back: toes up, well out in front, and one lazy arm sculling by their side.
      const t = ease(k, FLOAT, FLOAT + 12) - ease(k, TURN - 10, TURN);
      for (const [n, dx] of [[0, -.5], [1, -.85]]) {
        const fx = -half + dx * t, h = .2 + .08 * Math.sin((k - FLOAT) / 5 + n * 2.5);
        if (t > .3) { s.ball("black", fx, -.1, over(-.1, h), .13, 1.25); s.ball("black", fx + .08, -.1, over(-.1, h - .15), .08); }
      }
      const a = (k - FLOAT) / 6, hx = .25 + .3 * Math.cos(a), hy = -front - .05;
      for (let i = 0; i <= 5; i++) s.ball("black", mix(.05, hx, i / 5), hy, over(hy, mix(.14, .04 + .07 * Math.max(0, Math.sin(a)), i / 5)), .075);
    } else {
      // Arms out on the water, patting it in turn.
      const out = ease(k, UP, UP + 10);
      for (const q of [-1, 1]) {
        const a = (k - UP) / 5 + (q > 0 ? 2.4 : 0), side = p.face % 2 === 1;
        if (side && q > 0) continue;
        const x0 = side ? .1 : q * (half - .04), y0 = side ? -front - .05 : y;
        const x1 = x0 + (side ? p.fx * .5 : q * .42) * out, h1 = .06 + .12 * Math.max(0, Math.sin(a));
        for (let i = 0; i <= 5; i++) s.ball("black", mix(x0, x1, i / 5), y0, over(y0, mix(.1, h1, i / 5)), .08);
      }
    }
  }
  if (spouting(k)) {
    // Up from the mouth in an arc toward their toes, the drops running along it.
    const grow = ease(k, FLOAT + 14, FLOAT + 22) * (1 - ease(k, TURN - 16, TURN - 8));
    const mx = p.fx * (half * .6), my = -front - .05, mz = eyes - .2;
    for (let i = 0; i < 9; i++) {
      const u = mod(i / 9 + k / 18, 1) * Math.max(.15, grow), x = mx - 1.15 * u, z = mz + 3.6 * u * (1 - u) * grow + (.1 + deep - my - mz) * u * u;
      const c = i % 3 ? "#7bb4e0" : "#faf3e0";
      dots.push([x, my, z, c], [x + .1, my, z, i % 3 ? "#b0d3db" : c]);
      if (i % 3 === 0) dots.push([x, my, z + .14, "#b0d3db"]);
    }
  }
  // Lowered into the water, all of it: the line cuts off what is under.
  if (deep > .15) p.pose.hop = (p.pose.hop ?? 0) - (deep - .15);
  p.pose.sunk = deep > .15 ? .15 : 0;
  return dots;
};

const arms = (out: number, up: number, forward = 0): Arm[] => [[-1, out, forward, up], [1, out, forward, up]];

function pose(_i: number, k: number): Pose {
  const p: Pose = { dx: X(k), dy: Y(k), hold: inMoat(k), blink: [30, 31, 260, 261].includes(k) };
  // The line is made while the body is drawn (inMoat), but asked for before: so it is said here too.
  if (wet(k) > 0) p.sunk = .15;
  const onStone = .08 * (ease(k, 4, 10) - ease(k, LOOP - 8, LOOP - 2));
  if (k < 8) return p;
  if (k < 60) {
    // Tiptoe, sideways, one careful step at a time, with a stop on one foot half way.
    const stop = k >= 28 && k < 38, beat = Math.floor((k - 8) / 5) % 2;
    const sway = .05 * Math.sin((k - 8) / 4);
    return { ...p, face: k < 11 ? 3 : 0, lean: sway, step: stop ? 1 : beat && k < 52 ? (Math.floor(k / 10) % 2 ? 3 : 1) : undefined, hop: onStone + (beat && !stop && k < 52 ? .1 : 0), arms: arms(.44, .06 - sway * 2 * (stop ? 3 : 1)).map((a): Arm => [a[0], a[1], a[2], .08 + a[0] * sway * 2.5]) };
  }
  if (k < 78) {
    // Uh-oh: rocking further each time.
    const lean = .15 * Math.sin((k - 60) / 2.9) * ease(k, 58, 74);
    return { ...p, face: 0, hop: onStone, lean, arms: [[-1, .42, 0, .08 - lean * 2.4], [1, .42, 0, .08 + lean * 2.4]] };
  }
  if (k < TIP) {
    // Windmill!
    const a = (k - 78) / 1.6;
    return { ...p, face: 0, hop: onStone, lean: .09 * Math.sin((k - 78) / 3.5) + .05 * ease(k, 88, TIP), step: Math.floor(k / 4) % 2 ? 1 : undefined, arms: [[-1, .12 + .3 * Math.cos(a), 0, .46 * Math.sin(a)], [1, .12 + .3 * Math.cos(a + 2.5), 0, .46 * Math.sin(a + 2.5)]] };
  }
  if (k < TIP + 8) return { ...p, face: 0, hop: onStone, lean: .15, step: 1, arms: arms(.22, .45) };   // ...and there they hang.
  if (k < UP - 8) {
    const fall = span(k, TIP + 8, PLOP + 2);
    return { ...p, face: 0, lean: .15, hop: onStone * (1 - ease(k, TIP + 8, PLOP)) + (fall < 1 ? .35 * Math.sin(Math.PI * fall) : 0), arms: arms(.3, .42) };
  }
  if (k < FLOAT) {
    // Up again. A blink, a look one way and the other, and then: oh, this is nice.
    const face: Face = k >= 142 && k < 148 ? 3 : k >= 148 && k < 154 ? 1 : 0;
    return { ...p, face, blink: [138, 139, 141].includes(k) || k >= 156, lean: k >= 156 ? .07 * Math.sin((k - 156) / 2.6) : 0 };
  }
  if (floating(k)) return { ...p, face: 3, lean: .04 * Math.sin((k - FLOAT) / 7), blink: !(k >= 188 && k < 193) };
  if (k < CLIMB) return { ...p, face: 0 };
  if (k < FLICK - 6) {
    // Hands to the edge and up.
    const t = span(k, CLIMB, OUT);
    return { ...p, face: 0, hop: onStone + (t < 1 ? .2 * Math.sin(Math.PI * t) : 0), arms: t < 1 ? arms(.2, -.3, .25) : [] };
  }
  if (k < BACK) {
    // Shake it all off.
    const on = k < BACK - 3, lean = on ? .12 * (Math.floor((k - FLICK + 6) / 3) % 2 ? 1 : -1) : 0;
    return { ...p, face: 0, hop: onStone, lean, blink: on, arms: on ? arms(.3, -.22) : [] };
  }
  // Back the way they came, with a little spring in it.
  if (k < LOOP - 8) return { ...p, face: 1, step: Math.floor((k - BACK) / 3) % 4, hop: onStone };
  return { ...p, face: 3, hop: onStone };
}

// ---- The water around them. ----

const Z = .1, FOAM = "#faf3e0", PALE = "#b0d3db", BLUE = "#7bb4e0";
/** A dot on the water, only where there is water. */
const wetDot = (x: number, y: number, c: string): Dot[] => (x > -4.3 && x < .46 && y > .1 && y < 1.08 ? [[x, y - Z, Z, c]] : []);
/** A ring spreading from (x, y): how far through its life t is, 0 to 1. */
function ring(x: number, y: number, r: number, t: number): Dot[] {
  if (t <= 0 || t >= 1) return [];
  const n = Math.round(r * 40), c = t < .45 ? FOAM : PALE;
  return Array.from({ length: n }, (_, i) => i).filter((i) => t < .65 || i % 3).flatMap((i) => wetDot(x + r * Math.cos((i / n) * 2 * Math.PI), y + r * .42 * Math.sin((i / n) * 2 * Math.PI), c));
}
function ripples(_s: Solids, k: number): Dot[] {
  const x = X(k), y = Y(k), m: Dot[] = [];
  // The plop: three rings, one after another.
  for (const [at, big] of [[PLOP - 2, 1.7], [PLOP + 7, 1.4], [PLOP + 16, 1.1]]) { const t = span(k, at, at + 24); m.push(...ring(-1.75, .55, .3 + big * t, t)); }
  // Small ones about them as long as they are in.
  if (k >= UP && k < CLIMB) for (const from of [0, 12]) { const t = mod(k - UP + from, 24) / 24; m.push(...ring(x, y, .6 + .45 * t, t)); }
  if (floating(k)) for (let i = 1; i < 5; i++) if ((i + Math.floor(k / 4)) % 3) m.push(...wetDot(x + .5 + i * .22, y + (i % 2 ? .18 : -.12), PALE));
  // Bubbles where they went down.
  if (k >= PLOP + 6 && k < UP - 4) for (let i = 0; i < 4; i++) if ((k + i * 3) % 9 < 5) m.push(...wetDot(-1.95 + i * .15, .5 + (i % 2) * .15, FOAM), ...wetDot(-1.95 + i * .15, .6 + (i % 2) * .15, PALE));
  return m;
}

/** Drops thrown out from (x, z), each [sideways, up]; t is 0 to 1 over their flight. */
const thrown = (x: number, z: number, t: number, drops: [number, number][]): Dot[] => (t <= 0 || t >= 1 ? [] : drops.flatMap(([dx, up], i): Dot[] => {
  const a = x + dx * t, b = z + 4 * up * t * (1 - t), c = i % 3 === 0 ? FOAM : i % 3 === 1 ? BLUE : PALE;
  return [[a, 0, b, c], ...(t < .7 ? [[a, 0, b + .14, i % 2 ? FOAM : PALE] as Dot] : [])];
}));

function spray(s: Solids, k: number): Dot[] {
  const m: Dot[] = [];
  // The great splash.
  m.push(...thrown(0, .2, span(k, PLOP - 3, PLOP + 11), [[-1.3, .8], [-.95, 1.35], [-.6, .95], [-.3, 1.7], [0, 1.2], [.3, 1.8], [.65, 1], [.95, 1.4], [1.3, .75], [-.75, .4], [.8, .45]]));
  if (k >= PLOP - 3 && k < PLOP + 6) for (let i = -7; i <= 7; i++) m.push([i * .1, 0, .1 + .1 * ((i * i) % 3), i % 2 ? PALE : FOAM]);
  // A little one as they climb out.
  m.push(...thrown(0, .15, span(k, CLIMB + 2, CLIMB + 12), [[-.7, .4], [-.3, .55], [.4, .5], [.75, .35]]));
  // Shaken off, to both sides, twice; then one last drip.
  for (const at of [FLICK - 5, FLICK + 3]) m.push(...thrown(0, .9, span(k, at, at + 9), [[-1.25, .3], [-1, .6], [-.8, -.05], [.8, -.05], [1, .65], [1.25, .25]]));
  return m;
}

/** The leaf, flung off by the shake, sails back into the moat, floats a moment and goes under. */
function flung(s: Solids, k: number) {
  if (k < FLICK || k >= LOOP - 16) return;
  const t = span(k, FLICK, FLICK + 12);
  if (t < 1) leaf(s, 0, 0, mix(1.7, .15, t * t) + 1.4 * t * (1 - t));
  else if (k < LOOP - 24 || k % 4 < 2) { s.ball("lettuce", 0, 0, .1, .24, .35); s.ball("lightleaf", -.18, -.03, .1, .15, .35); }
}

export default {
  loop: LOOP,
  when: [],
  seats: [{ x: 0, y: 0, face: 3 }],
  least: 1,
  pose,
  flat: [ripples, (_s: Solids, k: number) => { const t = span(k, FLICK + 11, FLICK + 27); return ring(-3.1, .6, .3 + .5 * t, t); }],
  stand: [
    { x: X, y: (k: number) => Y(k) - .1, draw: spray },
    { x: (k: number) => mix(-2.1, -3.1, span(k, FLICK, FLICK + 12)), y: (k: number) => mix(0, .6, ease(k, FLICK, FLICK + 12)), draw: flung },
  ],
} satisfies Act;
