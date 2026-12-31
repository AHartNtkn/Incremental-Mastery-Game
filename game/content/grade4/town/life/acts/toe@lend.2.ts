/** A small moment at the cocoa mug, at the top of the ladder: out goes one long leg, down to the cocoa; a toe in; YOW, a
 *  puff of steam; hopping on the other foot, hugging the scalded one and blowing on it. Then, as if that would help, a
 *  great breath, cheeks like two plums, and they blow on the whole mug. A ripple runs over the cocoa. Toe in again,
 *  a think, a nod: just right. And back to where they stood at the top of the ladder. */
import type { Dot, Solids, V3 } from "../../../../../src/life/draw";
import type { Act, Arm, Hold, Pose } from "../../../../../src/life/figure";
import { mod, span, swing } from "../../../../../src/life/motion";

const LOOP = 228;
const ease = (k: number, a: number, b: number) => swing(span(k, a, b));
const mix = (a: number, b: number, t: number) => a + (b - a) * t;

/** When things happen. */
const STEP_IN = 8, REACH = 20, IN = 48, YELP = 58, HUG = 90, DOWN = 126, BREATH = 134, BLOW = 152, CALM = 176, AGAIN = 180, THINK = 192, NOD = 202, BACK = 214;

// From the seat (building.json: x -3.4, y -1.6, z 2.4), taken from ladder-mug.py and mugs.py: the ladder's top board runs
// back to y +.63; the cocoa is a round of radius 1.12 about (-.47, 1.35) at z -.67.
// They step to the board's left end (x -3.7), so that the leg goes down to the right, into the mug's open side, clear of the
// marshmallows.
const IN_X = -.45, IN_Y = .5, TOE: V3 = [.56, .9, -.66];
const IN_TOE: V3 = [TOE[0] - IN_X, TOE[1] - IN_Y, TOE[2]];
const SEA = { x: -.47, y: 1.35, z: -.66, r: 1.08 };

// ---- The one leg that does it all: where its foot is, from where they stand. ----

/** How far the leg is out of its usual place: 0 standing on it, 1 the leg is drawn by us. */
const busy = (k: number) => (k >= REACH && k < DOWN) || (k >= AGAIN && k < BACK - 2);
const STAND: V3 = [.06, -.17, .08], OVER: V3 = [1.1, .3, .45], UP_HIGH: V3 = [.85, -.2, .9], HELD: V3 = [.72, -.22, .55];
const way: [number, V3][] = [
  [REACH, STAND], [REACH + 14, OVER], [IN - 4, [1.05, .3, .1]], [IN + 4, IN_TOE], [YELP, IN_TOE],
  [YELP + 3, UP_HIGH], [HUG, [.75, -.2, .55]], [HUG + 6, HELD], [DOWN - 8, HELD], [DOWN, STAND],
  [AGAIN, STAND], [AGAIN + 6, OVER], [AGAIN + 12, IN_TOE], [NOD + 4, IN_TOE], [NOD + 8, OVER], [BACK - 2, STAND],
];
function foot(k: number): V3 {
  let i = 0;
  while (i < way.length - 1 && way[i + 1][0] <= k) i++;
  const [a, from] = way[i], [b, to] = way[Math.min(i + 1, way.length - 1)], t = b > a ? ease(k, a, b) : 0;
  return [0, 1, 2].map((n) => mix(from[n], to[n], t)) as V3;
}

// ---- Where they stand, and how high they are off the board. ----

const away = (k: number) => ease(k, STEP_IN, REACH - 2) - ease(k, BACK, LOOP - 6);
const X = (k: number) => IN_X * away(k), Y = (k: number) => IN_Y * away(k);
function hop(k: number): number {
  if (k >= YELP && k < HUG) return (k < YELP + 8 ? .55 : .3) * Math.sin(Math.PI * (mod(k - YELP, 8) / 8));   // Ow ow ow ow.
  if (k >= HUG + 8 && k < DOWN - 8) return .03 * Math.max(0, Math.sin((k - HUG) / 3));
  if (k >= BREATH + 4 && k < BLOW) return .1 * ease(k, BREATH + 4, BLOW - 4);   // Swelling up on tiptoe.
  if (k >= NOD && k < NOD + 12) return [0, -.07, -.14, -.07, 0, 0][Math.floor((k - NOD) / 2) % 6];
  return 0;
}

const blowingFoot = (k: number) => k >= HUG + 8 && k < DOWN - 10 && mod(k - HUG - 8, 14) < 9;
const redness = (k: number) => k >= IN + 6 && k < DOWN - 6;

/** Their own leg taken away while ours is out, their shadow (which would hang in the air) too, and the cheeks. */
const hold = (k: number): Hold => (s, p) => {
  s.floor = [9, 9, 9, 9];
  if (busy(k)) s.list = s.list.filter((q) => !(q.kind !== "poly" && q.c[2] <= .25 && q.c[1] < -.05 && q.hi[2] < .9));
  const top = Math.max(...s.list.map((q) => q.hi[2])), eyes = p.eyeline ?? top - .45;
  const front = -Math.min(...s.list.filter((q) => q.hi[2] > eyes - .3 && q.lo[2] < eyes).map((q) => q.lo[p.face % 2 ? 0 : 1]), -.15);
  const side = p.face === 1 ? Math.max(...s.list.filter((q) => q.hi[2] > eyes - .3 && q.lo[2] < eyes).map((q) => q.hi[0])) : front;
  const big = k >= BREATH && k < CALM ? ease(k, BREATH, BLOW - 4) * (1 - .75 * ease(k, BLOW + 4, CALM)) : blowingFoot(k) ? .55 : 0;
  if (k >= YELP && k < YELP + 14) {
    const x = p.face === 1 ? side - .12 : 0, z = eyes - .3 + p.up;
    return [0, .1].flatMap((dx) => [0, .14].map((dz): Dot => [x + dx - .05, -front - .1, z + dz, "#7c2938"]));
  }
  if (!big) return;
  const r = .1 + .19 * big, z = eyes - .27 + p.up;
  const mouth: Dot[] = [];
  if (p.face === 0) {
    for (const q of [-1, 1]) { s.ball("pink", q * (.14 + .2 * big), -front - .02, z, r, .9); mouth.push([q * (.14 + .2 * big) - .05, -front - .4, z + .06, "#faf3e0"]); }
    mouth.push([-.05, -front - .4, z, "#7c2938"], [.05, -front - .4, z, "#7c2938"]);
  } else {
    s.ball("pink", side - .06, -front * .6 - .12, z, r, .9);
    mouth.push([side + .1, -front * .6 - .3, z - .03, "#7c2938"], [side + .1, -front * .6 - .3, z + .11, "#7c2938"]);
  }
  return mouth;
};

const both = (out: number, up: number, forward = 0): Arm[] => [[-1, out, forward, up], [1, out, forward, up]];

function pose(_i: number, k: number): Pose {
  const p: Pose = { dx: X(k), dy: Y(k), hop: hop(k), hold: hold(k), blink: [4, 5, 130, 131, 222, 223].includes(k) };
  if (k < STEP_IN) return p;
    p.face = k < REACH || k >= LOOP - 6 ? 3 : 1;   // Leftward to the spot, turned about for the dip, rightward back.
  if (k < REACH) return { ...p, step: Math.floor((k - STEP_IN) / 3) % 4 };
  if (k < YELP) {
    // Arms out for balance, wobbling a little, leaning away from the leg.
    const t = ease(k, REACH, REACH + 12), w = .06 * Math.sin((k - REACH) / 3) * t;
    return { ...p, arms: [[-1, .2 * t, -.1, -.3 + .34 * t + w], [1, .2 * t, -.1, -.3 + .34 * t - w]] };
  }
  if (k < HUG) return { ...p, blink: k < YELP + 14, lean: .08 * Math.sin((k - YELP) / 2.6), arms: k < YELP + 10 ? both(.2, .45) : both(.05, -.2, .35) };
  if (k < DOWN - 6) return { ...p, arms: both(-.05, -.22, .4), blink: blowingFoot(k) };
  if (k < BREATH) return p;
  if (k < BLOW) return { ...p, face: 0, arms: both(.2 + .2 * ease(k, BREATH, BLOW - 4), -.1) };
  if (k < CALM) return { ...p, blink: k < CALM - 8, arms: both(.15, -.2, -.25) };
  if (k < THINK) return { ...p, arms: k >= AGAIN ? both(.2, .02, -.1) : [] };
  // Hmm... (a hand to the chin) ...mm-hm.
  if (k < NOD) return { ...p, arms: [[-1, -.25, .25, .12]], blink: k >= THINK + 4 };
  if (k < NOD + 12) return { ...p, blink: true, arms: [] };
  if (k < BACK) return p;
  if (k < LOOP - 6) return { ...p, step: Math.floor((k - BACK) / 3) % 4 };
  return p;
}

// ---- The leg, the steam and the breath. ----

const FOAM = "#faf3e0", PALE = "#b0d3db", SHINE = "#d7ae76";

/** The long leg: from the hip, a knee that bows up, to the foot. Toe in, only the top of the foot shows. */
function leg(s: Solids, k: number) {
  s.floor = [9, 9, 9, 9];
  if (!busy(k)) return;
  const h = hop(k), f = foot(k), end: V3 = [f[0], f[1], f[2] + h], hip: V3 = [.05, -.17, .56 + h];
  const under = Math.abs(f[2] - TOE[2]) < .06, held = k >= YELP + 3 && k < DOWN - 6;
  const knee: V3 = [mix(hip[0], end[0], .5) + (held ? .12 : 0), mix(hip[1], end[1], .5) - (held ? .05 : 0), Math.max(hip[2], end[2]) * .5 + (hip[2] + end[2]) * .25 + (held ? -.4 : .12)];
  for (let i = 0; i <= 18; i++) {
    const t = i / 18, v = [0, 1, 2].map((n) => mix(mix(hip[n], knee[n], t), mix(knee[n], end[n], t), t));
    s.ball("black", v[0], v[1], v[2], .1);
  }
  const hot = redness(k);
  if (!under) s.ball(hot ? "#e16052" : "black", end[0] + .06, end[1], end[2], hot ? .2 : .15, .8);
  const dots: Dot[] = [];
  // The cocoa parting round the toe.
  if (under) for (let i = 0; i < 16; i++) {
    const a = i / 16 * 2 * Math.PI, r = .27 + .05 * Math.floor(mod(k, 12) / 6);
    if (Math.sin(a) < .5) dots.push([end[0] + r * Math.cos(a), end[1], end[2] - .04 + .55 * r * Math.sin(a), i % 2 ? FOAM : SHINE]);
  }
  return dots;
}

/** Steam: curly wisps, each with a little round head, rising and thinning away. */
function steam(x: number, y: number, z: number, t: number, wisps: number): Dot[] {
  if (t <= 0 || t >= 1) return [];
  const m: Dot[] = [];
  for (let j = 0; j < wisps; j++) {
    const X = x + (j - (wisps - 1) / 2) * .34, Z = z + .8 * t + (j % 2) * .15;
    for (let i = 0; i < 6; i++) if (t < .65 || (i + j) % 2) m.push([X + .1 * Math.sin(i * 1.3 + t * 9 + j * 2), y, Z + i * .14 * Math.min(1, t * 3), i < 2 ? PALE : FOAM]);
    const top = Z + .84 * Math.min(1, t * 3);
    if (t < .7) m.push([X - .1, y, top, FOAM], [X, y, top + .1, FOAM], [X + .1, y, top, FOAM], [X, y, top, "#ffffff"]);
  }
  return m;
}

function air(s: Solids, k: number): Dot[] {
  s.floor = [9, 9, 9, 9];
  const m: Dot[] = [];
  // The yelp: steam off the cocoa and off the toe, and three strokes of YOW over their head.
  m.push(...steam(IN_TOE[0], IN_TOE[1], IN_TOE[2], span(k, YELP, YELP + 24), 3));
  if (k >= YELP + 8 && k < HUG + 8) { const f = foot(k); m.push(...steam(f[0] + .1, f[1], f[2] + hop(k) + .1, mod(k - YELP - 8, 16) / 16, 1)); }
  if (k >= YELP && k < YELP + 14) {
    const up = .04 * Math.min(6, k - YELP);
    for (const [dx, dz] of [[-.5, -.2], [0, 0], [.5, -.2]]) for (let i = 0; i < 4; i++) m.push([dx * (1 + i * .12), -.2, 2.8 + dz + up + i * .13, i > 1 ? "#f9cc69" : "#e3b347"]);
  }
  // Breath on the toe.
  if (blowingFoot(k)) {
    const t = mod(k - HUG - 8, 14) / 9;
    for (let i = 0; i < 3; i++) { const u = mod(t + i / 3, 1); m.push([.42 + .28 * u, -.3, 1.02 - .2 * u + (i - 1) * .12 * u, i % 2 ? FOAM : PALE]); }
  }
  // The great blow: long streaks of wind, down and away over the cocoa.
  if (k >= BLOW && k < CALM - 6) {
    const reach = ease(k, BLOW, BLOW + 8);
    for (let j = 0; j < 3; j++) for (let i = 0; i < 4; i++) {
      const u = mod(i / 4 + (k - BLOW) / 14 + j * .13, 1) * reach;
      for (let d = 0; d < 5; d++) {
        const v = Math.max(0, u - d * .03);
        m.push([mix(.55, 1.15 + j * .15, v), mix(-.1, .1 + j * .4, v), mix(1, -.4, v) + .12 * Math.sin(v * 7 + j), d > 2 ? PALE : FOAM]);
      }
    }
  }
  return m;
}

/** Whether a point of the cocoa is in sight: not behind the ladder's top (ladder-mug.py) or the marshmallows (mugs.py). */
function open(x: number, y: number): boolean {
  if (Math.hypot(x - SEA.x, y - SEA.y) > SEA.r) return false;
  const up = y + SEA.z;
  if (x > -.45 && x < .45 && up < .65) return false;
  return !([[-1.05, 1.13], [-.8, .43]] as const).some(([mx, my]) => Math.hypot(x - mx, (up - my) / 1.5) < .38);
}
const onSea = (x: number, y: number, c: string): Dot[] => (open(x, y) ? [[x, y, SEA.z, c]] : []);

function cocoa(_s: Solids, k: number): Dot[] {
  const m: Dot[] = [];
  // Rings where the toe goes in.
  for (const at of [IN + 2, IN + 8, AGAIN + 11, AGAIN + 19]) {
    const t = span(k, at, at + 18);
    if (t <= 0 || t >= 1) continue;
    const r = .15 + .45 * t;
    for (let i = 0; i < 28; i++) if (t < .6 || i % 2) m.push(...onSea(TOE[0] + r * Math.cos(i / 28 * 2 * Math.PI), TOE[1] + .75 * r * Math.sin(i / 28 * 2 * Math.PI), t < .5 ? FOAM : SHINE));
  }
  // The ripple the blowing raises: arcs running from the near side of the mug to the far.
  for (const at of [BLOW + 2, BLOW + 10, BLOW + 18]) {
    const t = span(k, at, at + 20);
    if (t <= 0 || t >= 1) continue;
    const R = .7 + 1.2 * t;
    for (let i = 0; i <= 40; i++) for (const r of [R, R - .09, R - .18]) {
      const a = mix(-.1, 1.75, i / 40);   // about a point under their mouth
      // A pale crest with its shadow behind it.
      if (t < .7 || i % 3) m.push(...onSea(-.35 + r * Math.cos(a), .45 + r * Math.sin(a), r === R ? (t < .6 ? FOAM : SHINE) : r > R - .1 ? SHINE : "#5e3b32"));
    }
  }
  return m;
}

export default {
  loop: LOOP,
  when: [],
  seats: [{ x: 0, y: 0, face: 3 }],
  least: 1,
  pose,
  flat: [cocoa],
  stand: [
    { x: X, y: (k: number) => Y(k) - .02, draw: leg },
    { x: X, y: (k: number) => Y(k) - .04, draw: air },
  ],
} satisfies Act;
