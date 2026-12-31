/** Strawberries on the snail's roof lawn: one each in turn from a blue bowl, and the last one cut down the middle so it
 *  is fair: a half each, touched like cups. Then one goes to the bed to fill the bowl again while the other shakes the crumbs off the cloth. */
import type { Dot, Solids, V3 } from "../../../../../src/life/draw";
import type { Act, Arm, Body, Face, Pose } from "../../../../../src/life/figure";
import { mod, span, swing } from "../../../../../src/life/motion";

const LOOP = 384;
/** Both sit behind the cloth facing us, seat 0 at the building's `at`; the food is all in front of them. */
const SEATS: { x: number; y: number; face: Face }[] = [{ x: -.95, y: 0, face: 0 }, { x: .95, y: 0, face: 0 }];
/** The cloth's middle, nearer us than the seats, and the bowl on it. */
const CLOTH = -1.2, BOWL = { x: 0, y: -1.3 };
/** How high the big last berry sits in the bowl. */
const TOP = .75;

const ease = (k: number, a: number, b: number) => swing(span(k, a, b));
/** 0, eased up from a to b, held, and back down from c to d. */
const bump = (k: number, a: number, b: number, c: number, d: number) => ease(k, a, b) - ease(k, c, d);
const mix = (a: number, b: number, t: number) => a + (b - a) * t;

/** The turns: when each begins, and whose it is. */
const TURNS: [number, 0 | 1][] = [[16, 0], [56, 1], [96, 0], [136, 1]];
const GRAB = 11;   // frames into a turn that the berry leaves the bowl
/** The last one: the knife comes, chops, the halves are taken up, touched together and eaten. */
const LAST = 176, CHOP = 214, TAKE = 230, GONE = 264;
/** When the bowl is picked up, when each new berry lands in it, and when it is set down full. */
const LIFT = 282, PICKS = [302, 311, 320, 329, 338], SET = 362;
/** The cloth is taken up by its end, and lies flat again. */
const SHAKE = 294, FLAT = 340;

function inBowl(k: number) {
  if (k >= PICKS[0]) return PICKS.filter((t) => k >= t).length;
  if (k >= CHOP) return 0;
  return 5 - TURNS.filter(([t]) => k >= t + GRAB).length;
}

/** Strawberries, pixel by pixel so that they stay crisp: green leaves, a dark side away from the sun, pale seeds. The
 *  halves show their pale cut face. */
const INKS: Record<string, string> = { g: "#54924f", G: "#98ca6c", r: "#e16052", d: "#9e3443", h: "#eeada4", y: "#ffeea2", p: "#eeada4", w: "#faf3e0" };
const SMALL = [".gGg.",
               "rgggd",
               "rhryd",
               "dryrd",
               ".drd.",
               "..d.."];
const BIG = ["..gGg..",
             ".ggggg.",
             "rrgrgrd",
             "rhrrryd",
             "rhryrrd",
             "drrrryd",
             ".drrrd.",
             "..ddd.."];
const HALF = [".gGg.",
              "rgggr",
              "rpppr",
              "rpwpr",
              "rpwpr",
              ".rpr.",
              "..r.."];
/** A sprite with its middle at (x, y, z), a dark edge round it so that a heap of them stays so many berries. */
function sprite(art: string[], x: number, y: number, z: number): Dot[] {
  const w = art[0].length, h = art.length;
  const at = (i: number, j: number) => art[j]?.[i] ?? ".", dots: Dot[] = [];
  for (let j = -1; j <= h; j++) for (let i = -1; i <= w; i++) {
    const c = at(i, j), edge = c === "." && [at(i - 1, j), at(i + 1, j), at(i, j - 1), at(i, j + 1)].some((n) => n !== ".");
    if (c !== "." || edge) dots.push([x + (i - (w - 1) / 2) / 10, y, z + ((h - 1) / 2 - j) * Math.SQRT2 / 10, edge ? "#4e0632" : INKS[c]]);
  }
  return dots;
}

/** The blue bowl with n berries in it, its foot at (x, y, z). The big one in the middle goes in first and out last. */
function bowl(s: Solids, x: number, y: number, z: number, n: number): Dot[] {
  s.cone("#3d6db5", x, y, z, .3, .52, .3);
  s.cyl("#b0d3db", x, y, z + .26, .58, .06);
  s.cyl("#2f4f98", x, y, z + .26, .48, .08);
  // Across and up, in pixels: the big one, two behind, two in front.
  const at: [number, number, string[]][] = [[0, 3, BIG], [-4, 5, SMALL], [4, 5, SMALL], [-4, 0, SMALL], [4, 0, SMALL]];
  const rim = z + .32;
  return [1, 2, 3, 4, 0].filter((i) => i < n).flatMap((i) => sprite(at[i][2], x + at[i][0] / 10, y, rim + at[i][1] * Math.SQRT2 / 10));
}

/** How high the end of the cloth is held, and how far it has been drawn in. */
const raised = (k: number) => bump(k, SHAKE, SHAKE + 10, FLAT - 12, FLAT);
/** A butter-yellow cloth with cream stripes and an orange hem; taken up by its left end it ripples and settles. */
function cloth(s: Solids, k: number): Dot[] {
  const up = raised(k), n = 24, x0 = mix(-1, -.6, up), x1 = 1, w = (x1 - x0) / n, dots: Dot[] = [];
  const flap = bump(k, SHAKE + 6, SHAKE + 12, FLAT - 16, FLAT - 8);
  const height = (u: number) => up * .5 * (1 - u) ** 1.6 + flap * .2 * Math.sin(Math.PI * u) * Math.max(0, Math.sin((k - SHAKE) / 18 * 2 * Math.PI - u * 4));
  for (let i = 0; i < n; i++) {
    const x = x0 + w * (i + .5), z = height((i + .5) / n), c = Math.floor(i / 3) % 2 ? "#faf3e0" : "#f9cc69";
    s.box(c, x, CLOTH - .8, z, w + .005, 1.6, .05);
    for (const y of [-.8, .68]) s.box("#f4964c", x, CLOTH + y, z + .005, w + .005, .12, .05);
  }
  // Crumbs hop off it at each flap.
  for (const t of [SHAKE + 14, SHAKE + 32]) {
    const a = (k - t) / 10;
    if (a > 0 && a < 1) for (const [x, y, v] of [[.1, -.5, .6], [.45, -.2, .9], [.75, -.6, .5]]) dots.push([x + a * .25, CLOTH + y, .1 + v * 4 * a * (1 - a), "#c39d63"]);
  }
  return dots;
}

/** How far the knife has come from its holder's side to the berry, and how high its edge is. */
const knifeAt = (k: number): [number, number] => {
  const x = mix(.75, .08, ease(k, LAST + 4, LAST + 18));
  // Over it, a touch to measure, up again, and down through.
  const z = TOP + .5 - .2 * bump(k, LAST + 20, LAST + 24, LAST + 26, LAST + 30) - .72 * ease(k, CHOP - 4, CHOP + 1) + .72 * ease(k, CHOP + 6, CHOP + 14);
  return [x, z];
};
/** A little knife, its blade toward the berry and its handle to the right. */
function knife(s: Solids, k: number) {
  if (k < LAST + 4 || k >= CHOP + 16) return;
  const [x, z] = knifeAt(k);
  s.box("#e6e3e3", x, -.05, z, .56, .08, .16);
  s.box("#7c4d2e", x + .42, -.06, z + .02, .3, .1, .13);
}
/** The last one once it is cut: two halves that rock apart in the bowl. */
function halves(_s: Solids, k: number) {
  if (k < CHOP || k >= TAKE) return;
  const a = ease(k, CHOP, CHOP + 7);
  return [-1, 1].flatMap((q) => sprite(HALF, q * (.15 + .3 * a), 0, TOP));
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

type Hand = [number, number, number];
/** In the lap, down into the bowl, up beside the face, to the mouth, and held out to the other. */
const LAP: Hand = [.1, .15, -.3], REACH: Hand = [.3, .45, -.24], DIP: Hand = [-.1, .48, -.22], BESIDE: Hand = [.42, .1, .32], LIPS: Hand = [.02, .3, .14], OUT: Hand = [.36, .22, .26];

/** A berry in the first hand. */
const holding = (art: string[]) => (_s: Solids, _p: Body, hands: V3[]) => sprite(art, hands[0][0], hands[0][1] - .14, hands[0][2] + .2);
/** What is left of one with a bite in it. */
const BITTEN = ["rhrrd",
                "drrrd",
                ".ddd."];

/** The two who eat: by turns, then the last one between them. */
function eating(i: 0 | 1, k: number): Pose {
  /** Toward the other, along x; the arm on that side. */
  const way = i === 0 ? 1 : -1;
  const p: Pose = { sit: true, blink: mod(k - [5, 41][i], 67) < 2 };
  for (const [t, who] of TURNS) {
    const u = k - t;
    if (u < 0 || u >= 40) continue;
    if (who === i) {
      // Scoots in for one, holds it up beside its face to admire, pops it in, and sways with eyes shut.
      p.arms = [near(way === 1 ? -1 : 1, path([[0, ...LAP], [GRAB, ...DIP], [18, ...BESIDE], [27, ...BESIDE], [31, ...LIPS], [33, ...LIPS], [40, ...LAP]], u))];
      if (u >= GRAB && u < 33) p.hold = holding(u < 31 ? SMALL : BITTEN);
      const lean = bump(u, 2, GRAB, GRAB + 1, 19);
      p.dx = way * .25 * lean; p.dy = -.3 * lean;
      if (u >= 31) { p.blink = u < 39; p.lean = .08 * Math.sin((u - 31) / 9 * 2 * Math.PI); }
    } else if (u >= 6 && u < 36) p.face = i === 0 ? 1 : 3;   // turns to watch the other enjoy it
  }
  if (k >= LAST && k < GONE + 14) {
    const lean = bump(k, LAST, LAST + 14, TAKE + 2, TAKE + 12);
    p.dx = way * .2 * lean; p.dy = -.3 * lean;
    if (i === 1 && k < CHOP + 16) {
      // Cuts it, very carefully.
      const [, z] = knifeAt(k);
      p.arms = [near(way, [.3, .42, mix(-.3, -.22 + (z - TOP) * .5, bump(k, LAST, LAST + 8, CHOP + 10, CHOP + 16))])];
    } else if (i === 0 && k < TAKE - 14) {
      p.blink = k >= CHOP - 6 && k < CHOP + 2 ? true : p.blink;   // can hardly look
      p.lean = .07 * bump(k, LAST + 8, LAST + 20, CHOP, CHOP + 8);
    }
    if (k >= TAKE - 12) {
      // A half each: taken up, held out and touched like cups, and eaten at the same moment.
      p.arms = [near(way, path([[TAKE - 12, ...LAP], [TAKE, ...REACH], [TAKE + 8, ...OUT], [TAKE + 20, ...OUT], [TAKE + 28, ...LIPS], [GONE, ...LIPS], [GONE + 10, ...LAP]], k))];
      const clink = bump(k, TAKE + 8, TAKE + 14, TAKE + 18, TAKE + 26);
      p.dx += way * .14 * clink;
      // The halves meet at the same spot whoever holds them: from the hand out to the middle, a spark, and back.
      const dx = p.dx!, dy = p.dy!;
      if (k >= TAKE && k < GONE) p.hold = (_s, _b, [h]) => {
        const x = mix(h[0] + way * .06, -way * .33 - SEATS[i].x - dx, clink), z = mix(h[2] + .22, 1.3, clink);
        const dots = sprite(k < TAKE + 28 ? HALF : BITTEN, x, h[1] - .14, z);
        if (i === 0 && k >= TAKE + 13 && k < TAKE + 21) for (const [a, c] of [[0, .45], [0, .6], [-.2, .35], [.2, .35]]) dots.push([-SEATS[0].x - dx + a, dy, z + c, "#ffeea2"]);
        return dots;
      };
      if (k >= TAKE + 28 && k < GONE + 12) { p.blink = true; p.lean = .1 * Math.sin((k - TAKE - 28) / 18 * Math.PI); }
    }
  }
  return p;
}

const stride = (k: number) => Math.floor(k / 3) % 4;
const walking = (k: number, a: number, b: number) => k >= a && k < b;

/** One shakes the cloth: gets up, goes to its end, two big flaps, lays it down and sits again. */
function shaker(k: number): Pose {
  const out = bump(k, SHAKE - 16, SHAKE, FLAT, FLAT + 16);
  const moving = walking(k, SHAKE - 16, SHAKE - 2) || walking(k, FLAT + 2, FLAT + 16);
  const p: Pose = { dx: -.4 * out, dy: CLOTH * out, blink: mod(k, 67) < 2, sit: k < SHAKE - 16 || k >= FLAT + 16 };
  p.face = k >= SHAKE - 4 && k < FLAT + 2 ? 1 : 0;
  if (moving) p.step = stride(k);
  const up = raised(k), flap = bump(k, SHAKE + 6, SHAKE + 12, FLAT - 16, FLAT - 8) * Math.sin((k - SHAKE) / 18 * 2 * Math.PI);
  if (up > 0) {
    const arm: Hand = [.04, .34, mix(-.4, -.02, up) + .18 * flap];
    p.arms = [near(-1, arm), near(1, arm)];
    // The end of the cloth, from however high its hands are down to where the rest of it begins. Pixel by pixel, so
    // that its holder's own shadow doesn't turn it grey.
    const edge = -1 + .4 * up - (SEATS[0].x + p.dx!), low = up * .5 + .05;
    p.hold = (_s, _b, hands) => {
      const [l, r] = hands[0][1] < hands[1][1] ? hands : [hands[1], hands[0]], dots: Dot[] = [];
      for (let i = 0; i <= 24; i++) for (let j = 0; j <= 32; j++) {
        const t = i / 24, v = j / 32, x = mix(mix(l[0], r[0], v) + .06, edge, t), y = mix(mix(l[1], r[1], v), mix(-.8, .8, v), t);
        const colour = j < 2 || j > 30 ? "#f4964c" : Math.floor(t * 4 + 1) % 2 ? "#faf3e0" : "#f9cc69";
        dots.push([x, y, mix(mix(l[2], r[2], v), low, t), colour]);
      }
      return dots;
    };
  }
  return p;
}

/** The other takes the bowl to the strawberry bed and fills it, one stoop a berry. */
function picker(k: number): Pose {
  const go = bump(k, LIFT, LIFT + 16, SET - 18, SET - 2);
  const there = k >= LIFT && k < SET - 18;
  const p: Pose = { dx: .4 * go, dy: -1.45 * go, face: there ? 1 : k >= SET - 18 && k < SET - 2 ? 3 : 0, blink: mod(k - 30, 71) < 2, sit: k < LIFT - 2 || k >= SET + 4 };
  if (walking(k, LIFT, LIFT + 16) || walking(k, SET - 18, SET - 2)) p.step = stride(k);
  if (k < LIFT - 8 || k >= SET + 8) return p;
  if (k < LIFT || k >= SET) {   // reaching to take it up, or to set it down
    p.arms = [near(-1, REACH)];
    return p;
  }
  const n = inBowl(k), next = PICKS.find((t) => t > k), face = p.face!;
  // The far hand carries the bowl low in front; ours goes to the bed and back.
  const carry: Hand = [-.14, .4, -.2];
  let pluck: Hand = [.06, .3, -.12], full = false;
  if (next !== undefined && next - k <= 9) {
    const u = 9 - (next - k);
    pluck = path([[0, .06, .3, -.02], [4, .02, .55, -.24], [6, .02, .55, -.2], [9, .06, .34, .02]], u);
    full = u >= 5;
    p.dx! += .1 * bump(u, 0, 4, 5, 9);
  }
  p.arms = [near(ours(face), pluck), near(ours(face) === 1 ? -1 : 1, carry)];
  p.hold = (s, b, [mine, other]) => face === 0 ? bowl(s, 0, -.8, .2, n) : [
    ...bowl(s, other[0] + b.fx * .2, other[1] - .2, other[2] - .2, n),
    ...(full ? sprite(SMALL, mine[0] + b.fx * .08, mine[1] - .2, mine[2]) : []),
  ];
  return p;
}

function pose(i: number, k: number): Pose {
  k = mod(k, LOOP);
  if (i === 0 && k >= SHAKE - 18 && k < FLAT + 18) return shaker(k);
  if (i === 1 && k >= LIFT - 8 && k < SET + 8) return picker(k);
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
    { x: BOWL.x, y: BOWL.y - .02, draw: (s, k) => halves(s, mod(k, LOOP)) },
    { x: BOWL.x, y: BOWL.y - .04, draw: (s, k) => knife(s, mod(k, LOOP)) },
  ],
} satisfies Act;
