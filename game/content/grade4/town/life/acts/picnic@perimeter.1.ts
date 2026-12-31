/** Strawberries on the snail's roof lawn: one each in turn from a blue bowl, and the last one cut down the middle so it
 *  is fair. Then one goes to the bed to fill the bowl again while the other shakes the crumbs off the cloth. */
import type { Dot, Solids, V3 } from "../../../../../src/life/draw";
import type { Act, Arm, Body, Face, Pose } from "../../../../../src/life/figure";
import { mod, span, swing } from "../../../../../src/life/motion";

const LOOP = 384;
/** Seat 0 is the building's `at`; the cloth lies between the two, about x = MID. The third keeps count from behind. */
const SEATS: { x: number; y: number; face: Face }[] = [{ x: -.6, y: 0, face: 1 }, { x: 1.1, y: 0, face: 3 }, { x: .25, y: 1.35, face: 0 }];
const MID = .25, BOWL = { x: MID, y: -.68 };
/** The last one is cut on top of the empty bowl, where both can see. */
const TOP = .5;

const ease = (k: number, a: number, b: number) => swing(span(k, a, b));
/** 0, eased up from a to b, held, and back down from c to d. */
const bump = (k: number, a: number, b: number, c: number, d: number) => ease(k, a, b) - ease(k, c, d);
const mix = (a: number, b: number, t: number) => a + (b - a) * t;

/** The turns: when each begins, and whose it is. */
const TURNS: [number, 0 | 1][] = [[16, 0], [56, 1], [96, 0], [136, 1]];
const GRAB = 11;   // frames into a turn that the berry leaves the bowl
/** The last one: lifted out, set down, the knife's chop, the halves taken up, and eaten. */
const LAST = 176, DOWN = 196, CHOP = 220, TAKE = 232, GONE = 262;
/** When the bowl is picked up, when each new berry lands in it, and when it is set down full. */
const LIFT = 278, PICKS = [300, 309, 318, 327, 336], SET = 362;
/** The cloth is taken up by its end, and lies flat again. */
const SHAKE = 290, FLAT = 340;

function inBowl(k: number) {
  if (k >= PICKS[0]) return PICKS.filter((t) => k >= t).length;
  if (k >= LAST + GRAB) return 0;
  return 5 - TURNS.filter(([t]) => k >= t + GRAB).length;
}

/** A strawberry, point down, its middle at (x, y, z): red, a green cap and two seeds. */
function berry(s: Solids, x: number, y: number, z: number, r = .17): Dot[] {
  s.cone("#d9483f", x, y, z - r, r * .3, r, r);
  s.ball("#d9483f", x, y, z, r, .8);
  s.ball("#5a9c48", x, y, z + r * .8, r * .65, .45);
  s.ball("#7dbb55", x + r * .15, y, z + r * 1.1, r * .25);
  return [[x - r * .35, y - r, z + .02, "#ffeea2"], [x + r * .3, y - r, z - r * .45, "#ffeea2"]];
}
/** Half of one, its pale cut face to us. */
function half(s: Solids, x: number, y: number, z: number, way: number): Dot[] {
  s.cone("#d9483f", x, y, z - .17, .05, .17, .17);
  s.ball("#d9483f", x, y, z, .17, .8);
  s.ball("#eeada4", x + way * .02, y - .13, z - .02, .1, 1.1);
  s.ball("#faf3e0", x + way * .02, y - .19, z - .02, .05, 1.2);
  s.ball("#5a9c48", x, y, z + .14, .11, .45);
  return [];
}

/** The blue bowl with n berries heaped in it, its foot at (x, y, z). */
function bowl(s: Solids, x: number, y: number, z: number, n: number): Dot[] {
  s.cone("#3d6db5", x, y, z, .24, .4, .26);
  s.cyl("#b0d3db", x, y, z + .22, .43, .06);
  s.cyl("#1e3986", x, y, z + .22, .34, .08);
  const at: V3[] = [[-.19, -.08, .4], [.19, -.08, .4], [0, .16, .42], [0, -.17, .39], [0, 0, .58]];
  for (const [a, b, c] of at.slice(0, n)) {
    s.ball("#d9483f", x + a, y + b, z + c, .15);
    s.ball("#5a9c48", x + a, y + b, z + c + .13, .07, .6);
  }
  return [];
}

/** How high the end of the cloth is held, and how far it has been drawn in. */
const raised = (k: number) => bump(k, SHAKE, SHAKE + 10, FLAT - 12, FLAT);
/** A butter-yellow cloth with cream stripes and an orange hem; taken up by its left end it ripples and settles. */
function cloth(s: Solids, k: number): Dot[] {
  const up = raised(k), n = 24, x0 = mix(MID - 1, MID - .57, up), x1 = MID + 1, w = (x1 - x0) / n, dots: Dot[] = [];
  const flap = bump(k, SHAKE + 6, SHAKE + 12, FLAT - 16, FLAT - 8);
  const height = (u: number) => up * .5 * (1 - u) ** 1.6 + flap * .2 * Math.sin(Math.PI * u) * Math.max(0, Math.sin((k - SHAKE) / 18 * 2 * Math.PI - u * 4));
  for (let i = 0; i < n; i++) {
    const x = x0 + w * (i + .5), z = height((i + .5) / n), c = Math.floor(i / 3) % 2 ? "#faf3e0" : "#f9cc69";
    s.box(c, x, -.8, z, w + .005, 1.6, .05);
    for (const y of [-.8, .68]) s.box("#f4964c", x, y, z + .005, w + .005, .12, .05);
  }
  // Crumbs hop off it at each flap.
  for (const t of [SHAKE + 14, SHAKE + 32]) {
    const a = (k - t) / 10;
    if (a > 0 && a < 1) for (const [x, y, v] of [[.3, -.5, .6], [.65, -.2, .9], [.95, -.6, .5]]) dots.push([x + a * .25, y, .1 + v * 4 * a * (1 - a), "#c39d63"]);
  }
  return dots;
}

/** The last one on the cloth: whole, then in two halves that rock apart. */
function last(s: Solids, k: number): Dot[] | void {
  if (k >= DOWN && k < CHOP) return berry(s, 0, 0, TOP, .22);
  if (k >= CHOP && k < TAKE) {
    const a = ease(k, CHOP, CHOP + 6);
    return [-1, 1].flatMap((q) => half(s, q * (.08 + .17 * a), 0, TOP - .04, -q));
  }
}

/** Who carries the bowl has it in their hands, so it isn't on the cloth. */
const resting = (k: number) => k < LIFT || k >= SET;

/** A hand on its way, eased between [frame, out, forward, up]. */
type Key = [number, number, number, number];
function path(keys: Key[], k: number): [number, number, number] {
  let i = 0;
  while (i < keys.length - 2 && k >= keys[i + 1][0]) i++;
  const a = keys[i], b = keys[i + 1], t = ease(k, a[0], b[0]);
  return [mix(a[1], b[1], t), mix(a[2], b[2], t), mix(a[3], b[3], t)];
}
const near = (side: -1 | 1, [out, forward, up]: [number, number, number]): Arm => [side, out, forward, up];
/** Which arm is on our side for one who faces right or left. */
const ours = (face: Face): -1 | 1 => (face === 3 ? 1 : -1);

const LAP: [number, number, number] = [.08, .2, -.28], REACH: [number, number, number] = [.2, .48, -.16], LIPS: [number, number, number] = [.06, .26, .16], SHOW: [number, number, number] = [.08, .42, .14];

/** A berry in the first hand, a little ahead of it. */
const holding = (r: number) => (s: Solids, p: Body, hands: V3[]) => berry(s, hands[0][0] + p.fx * .12, hands[0][1] - .14, hands[0][2] + .04, r);

/** The two who eat: by turns, then the last one between them. */
function eating(i: 0 | 1, k: number): Pose {
  const face = SEATS[i].face, side = ours(face), way = face === 1 ? 1 : -1;
  const p: Pose = { sit: true, blink: mod(k - [5, 41][i], 67) < 2 };
  for (const [t, who] of TURNS) {
    const u = k - t;
    if (u < 0 || u >= 40) continue;
    if (who === i) {
      // In for one, a look at it, into the mouth, and a long happy sway with eyes shut.
      p.arms = [near(side, path([[0, ...LAP], [GRAB, ...REACH], [19, ...SHOW], [23, ...SHOW], [28, ...LIPS], [33, ...LIPS], [40, ...LAP]], u))];
      if (u >= GRAB && u < 30) p.hold = holding(u < 28 ? .15 : .11);
      p.dx = way * .12 * bump(u, 3, GRAB, GRAB + 2, 18);
      if (u >= 28 && u < 39) { p.blink = true; p.lean = .08 * Math.sin((u - 28) / 11 * 2 * Math.PI); }
    } else {
      // The other leans back on their hands and waits, very patiently.
      p.lean = -way * .09 * bump(u, 4, 14, 28, 38);
    }
  }
  if (k >= LAST && k < GONE + 16) {
    const lean = bump(k, DOWN - 6, DOWN + 6, CHOP + 6, TAKE);
    if (i === 0) {
      // Lifts out the last one, holds it up for both to see, and sets it down between them.
      if (k < DOWN) {
        p.arms = [near(side, path([[LAST, ...LAP], [LAST + GRAB, ...REACH], [LAST + 16, .08, .44, .22], [DOWN - 6, .08, .44, .22], [DOWN, .2, .48, -.02]], k))];
        if (k >= LAST + GRAB) p.hold = holding(.19);
      } else if (k < CHOP + 8) p.arms = [near(side, path([[DOWN, .2, .48, -.02], [DOWN + 8, ...LAP], [CHOP + 8, ...LAP]], k))];
    } else if (k >= DOWN && k < CHOP + 10) {
      // Measures with a little knife: once over, a squint, and down.
      p.arms = [near(side, path([[DOWN, ...LAP], [DOWN + 8, .2, .46, .22], [DOWN + 14, .2, .46, .06], [DOWN + 18, .2, .46, .22], [CHOP - 2, .2, .46, .24], [CHOP + 1, .2, .48, -.08], [CHOP + 5, .2, .48, -.08], [CHOP + 10, ...LAP]], k))];
      if (k >= DOWN + 3) p.hold = (s, b, [h]) => {
        const x = h[0] + b.fx * .1, y = h[1] - .12, z = h[2];
        s.box("#7c4d2e", x, y, z - .02, .18, .08, .12);
        s.box("#e6e3e3", x + b.fx * .27, y, z - .04, .38, .06, .12);
      };
      if (k >= DOWN + 14 && k < CHOP - 2) p.blink = true;
    }
    p.dx = way * .16 * lean;
    if (k >= TAKE - 4) {
      // A half each: up together, touched like cups, and eaten at the same moment.
      p.arms = [near(side, path([[TAKE - 4, ...LAP], [TAKE + 2, ...REACH], [TAKE + 10, .02, .5, .2], [TAKE + 16, .02, .5, .2], [TAKE + 24, ...LIPS], [GONE, ...LIPS], [GONE + 12, ...LAP]], k))];
      if (k >= TAKE && k < GONE) p.hold = (s, b, [h]) => half(s, h[0] + b.fx * .12, h[1] - .14, h[2] + .04, b.fx);
      p.dx = way * .1 * bump(k, TAKE + 4, TAKE + 10, TAKE + 16, TAKE + 24);
      if (k >= TAKE + 24) { p.blink = k < GONE + 12; p.lean = .1 * Math.sin(Math.max(0, k - TAKE - 24) / 20 * Math.PI) * (k < GONE + 14 ? 1 : 0); }
    }
  }
  return p;
}

const stride = (k: number) => Math.floor(k / 3) % 4;
const walking = (k: number, a: number, b: number) => k >= a && k < b;

/** One shakes the cloth: gets up, steps back with its end, two big flaps, lays it down and sits again. */
function shaker(k: number): Pose {
  const out = bump(k, SHAKE - 12, SHAKE, FLAT, FLAT + 14);
  const p: Pose = { dx: -.45 * out, blink: mod(k, 67) < 2, sit: k < SHAKE - 12 || k >= FLAT + 14 };
  if (walking(k, SHAKE - 12, SHAKE - 2) || walking(k, FLAT + 2, FLAT + 14)) p.step = stride(k);
  const up = raised(k), flap = bump(k, SHAKE + 6, SHAKE + 12, FLAT - 16, FLAT - 8) * Math.sin((k - SHAKE) / 18 * 2 * Math.PI);
  if (up > 0) {
    const arm: [number, number, number] = [.04, .34, mix(-.4, -.02, up) + .18 * flap];
    p.arms = [near(-1, arm), near(1, arm)];
    // The end of the cloth, from however high its hands are down to where the rest of it begins.
    const edge = MID - 1 + .43 * up - (SEATS[0].x + p.dx!), low = up * .5;
    // Pixel by pixel, so that its own holder's shadow doesn't turn it grey.
    p.hold = (_s, _b, hands) => {
      const [l, r] = hands[0][1] < hands[1][1] ? hands : [hands[1], hands[0]], dots: Dot[] = [];
      for (let i = 0; i <= 24; i++) for (let j = 0; j <= 32; j++) {
        const t = i / 24, v = j / 32, x = mix(mix(l[0], r[0], v) + .06, edge, t), y = mix(mix(l[1], r[1], v), mix(-.8, .8, v), t);
        const colour = j < 2 || j > 30 ? "#f4964c" : Math.floor(t * 4 + 1) % 2 ? "#faf3e0" : "#f9cc69";
        dots.push([x, y, mix(mix(l[2], r[2], v), low + .05, t), colour]);
      }
      return dots;
    };
  }
  return p;
}

/** The other takes the bowl to the strawberry bed and fills it, one stoop a berry. */
function picker(k: number): Pose {
  const go = bump(k, LIFT + 2, LIFT + 14, SET - 16, SET - 4);
  const there = k >= LIFT && k < SET - 16;
  const p: Pose = { dx: .35 * go, dy: -.6 * go, face: there ? 1 : 3, blink: mod(k - 30, 71) < 2, sit: k < LIFT - 2 || k >= SET + 4 };
  if (walking(k, LIFT + 2, LIFT + 14) || walking(k, SET - 16, SET - 4)) p.step = stride(k);
  if (k < LIFT - 8 || k >= SET + 8) return p;
  if (k < LIFT || k >= SET) {   // reaching to take it up, or to set it down
    const a: [number, number, number] = [.02, .46, -.3];
    p.arms = [near(1, a)];
    return p;
  }
  const n = inBowl(k), next = PICKS.find((t) => t > k);
  // The far hand carries the bowl low in front; ours goes to the bed and back.
  const carry: [number, number, number] = [-.14, .4, -.2];
  let pluck: [number, number, number] = [.06, .3, -.12], full = false;
  if (next !== undefined && next - k <= 9) {
    const u = 9 - (next - k);
    pluck = path([[0, .06, .3, -.02], [4, .02, .55, -.24], [6, .02, .55, -.2], [9, .06, .34, .02]], u);
    full = u >= 5;
    p.lean = 0; p.dx = (p.dx ?? 0) + .1 * bump(u, 0, 4, 5, 9);
  }
  p.arms = [near(ours(p.face!), pluck), near(ours(p.face!) === 1 ? -1 : 1, carry)];
  p.hold = (s, b, [mine, other]) => [
    ...bowl(s, other[0] + b.fx * .16, other[1] - .2, other[2] - .14, n),
    ...(full ? berry(s, mine[0] + b.fx * .08, mine[1] - .2, mine[2], .13) : []),
  ];
  return p;
}

/** Company behind keeps the turns fair: points to whose it is, claps for the cut, and hums while the bowl fills. */
function umpire(k: number): Pose {
  const p: Pose = { sit: true, blink: mod(k - 20, 59) < 2 };
  for (const [t, who] of TURNS) {
    const a = bump(k, t - 4, t + 4, t + 14, t + 22);
    if (a > 0) { p.arms = [[who ? 1 : -1, .1 + .35 * a, .1, -.3 + .35 * a]]; p.lean = (who ? .06 : -.06) * a; }
  }
  const clap = bump(k, CHOP + 2, CHOP + 8, TAKE + 22, TAKE + 30);
  if (clap > 0) {
    const open = .5 - .5 * Math.cos((k - CHOP) / 8 * 2 * Math.PI);
    p.arms = [-1, 1].map((q): Arm => [q as -1 | 1, mix(.05, -.22 + .2 * open, clap), .2, mix(-.3, -.04, clap)]);
  }
  if (k >= LIFT + 10 && k < SET) { p.lean = .09 * Math.sin((k - LIFT - 10) / 24 * Math.PI) * bump(k, LIFT + 10, LIFT + 22, SET - 14, SET); p.blink = mod(k, 48) < 22; }
  return p;
}

function pose(i: number, k: number): Pose {
  k = mod(k, LOOP);
  if (i === 2) return umpire(k);
  if (i === 0 && k >= SHAKE - 14 && k < FLAT + 18) return shaker(k);
  if (i === 1 && k >= LIFT - 10 && k < SET + 10) return picker(k);
  return eating(i as 0 | 1, k);
}

export default {
  loop: LOOP,
  when: ["recess", "lunch"],
  seats: SEATS,
  least: 2,
  pose,
  flat: [cloth],
  stand: [
    { ...BOWL, draw: (s, k) => (resting(mod(k, LOOP)) ? bowl(s, 0, 0, .05, inBowl(mod(k, LOOP))) : undefined) },
    { x: BOWL.x, y: BOWL.y - .02, draw: (s, k) => last(s, mod(k, LOOP)) },
  ],
} satisfies Act;
