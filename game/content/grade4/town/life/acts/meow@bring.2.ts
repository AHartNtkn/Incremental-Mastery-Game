/** A small moment at the packing house bring.2: someone up on the roof meows politely at the shelf cat, who turns up its
 *  nose. They take a breath and meow much louder: nothing at all. They give up... and the cat turns round, breathes in and
 *  MEOWS, so enormously that they are blown over backwards, feet up. It goes back to washing its paw; they pick themselves
 *  up and tiptoe back to where they were. */
import type { Dot, Solids, V3 } from "../../../../../src/life/draw";
import type { Act, Arm, Hold, Pose } from "../../../../../src/life/figure";
import { mod, span, swing } from "../../../../../src/life/motion";
import { line, px, spot, stamp, type Spot } from "../../../../../src/life/pixels";
import { cat, type CatPose } from "./shelf-cat@bring.2";

const LOOP = 384;
/** The frames at which things happen. */
const MEW = 52, HUFF = 76, LOUD = 154, BOOM = 264, FLAT = BOOM + 8, SIT = 318, UP = 338;

const ease = (k: number, a: number, b: number) => swing(span(k, a, b));
/** Up between a and b, held, and down again between c and d. */
const bump = (k: number, a: number, b: number, c: number, d: number) => ease(k, a, b) - ease(k, c, d);
const within = (k: number, a: number, b: number) => k >= a && k < b;

// Where the cat is (building.json), from the seat: its `at` is [.72, 1.25, 6] and ours [2.3, .5, 3.6].
const CAT = { x: -1.58, y: 3.15 };

function catPose(k: number): CatPose {
  // Nose in the air and away, until it has had enough.
  const airs = bump(k, HUFF, HUFF + 14, 220, 238);
  const stare = bump(k, 220, 238, 290, 300);
  const boom = bump(k, BOOM - 2, BOOM + 2, BOOM + 20, BOOM + 26);
  const wash = bump(k, 302, 314, 348, 360), licks = wash > .99 ? .5 - .5 * Math.cos(2 * Math.PI * (k - 314) / 12) : 0;
  const flick = (at: number) => bump(k, at, at + 2, at + 3, at + 7);
  const calm = 1 - Math.max(bump(k, HUFF - 8, HUFF, 214, 232), bump(k, 232, 244, 300, 312), wash);
  return {
    tail: Math.sin(2 * Math.PI * k / 96) * calm,
    turn: -.8 * airs + .42 * stare,
    nod: .85 * airs - .55 * stare * (1 - boom) - .2 * licks * wash,
    twitch: [flick(MEW + 8) + flick(LOUD + 30), flick(MEW + 11)],
    ears: .5 * boom,
    breath: bump(k, 246, 260, BOOM - 2, BOOM),
    mouth: boom,
    lick: wash * (1 - .22 * licks),
    shut: airs > .5 || wash > .6 || within(k, 30, 33) || within(k, 370, 373) ? true : undefined,
  };
}

const CREAM = "#faf3e0", INK = "#461c7a";
/** A stroke of sound: cream, with ink under it so that it reads on the roof and on the rack. */
const stroke = (a: Spot, b: Spot, thick = false): Dot[] => {
  const at = line(a, b);
  return [...at.map(([c, r]) => px(c + 1, r - 1, INK, -3)), ...at.map(([c, r]) => px(c, r, CREAM, -3.1)),
    ...(thick ? at.map(([c, r]) => px(c + 1, r, CREAM, -3.1)) : [])];
};
/** Strokes standing out from (c, r) toward these angles (degrees), from `near` to `far` pixels away. */
const rays = (c: number, r: number, angles: number[], near: number, far: number, thick = false): Dot[] =>
  angles.flatMap((a) => {
    const at = (d: number): Spot => [Math.round(c + d * Math.cos(a * Math.PI / 180)), Math.round(r + d * Math.sin(a * Math.PI / 180))];
    return stroke(at(near), at(far), thick);
  });

/** The cat's enormous meow: rings of it rolling out from its mouth and down toward them, each wider than the last. */
function roar(k: number): Dot[] {
  return [0, 5, 10].flatMap((late) => {
    const t = (k - BOOM - late) / 12;
    if (t < 0 || t >= 1) return [];
    const R = 6 + 16 * t, half = 36 + 8 * t;
    // From the cat's mouth, which is this far from the seat on screen.
    const at = (a: number): Spot => [Math.round(-13 + R * Math.cos(a * Math.PI / 180)), Math.round(25 + R * Math.sin(a * Math.PI / 180))];
    const way = -34, n = 6;
    return Array.from({ length: n }, (_, i) => stroke(at(way - half + 2 * half * i / n), at(way - half + 2 * half * (i + 1) / n), t < .6)).flat();
  });
}

/** Turns all of them a quarter over, head to the right, as if they lay on their back; returns how long and wide they are. */
function tip(s: Solids) {
  const tall = Math.max(...s.list.map((q) => q.hi[2])), half = Math.max(...s.list.map((q) => q.hi[0]));
  const move = -tall / 2;
  const turn = ([x, y, z]: V3): V3 => [z + move, y, half - x];
  s.list = s.list.map((q) => {
    const a = turn(q.lo), b = turn(q.hi);
    const lo = a.map((v, i) => Math.min(v, b[i])) as V3, hi = a.map((v, i) => Math.max(v, b[i])) as V3;
    if (q.kind === "poly") return { ...q, lo, hi, planes: q.planes.map(([[x, y, z], d]): [V3, number] => [[z, y, -x], d + z * move - x * half]) };
    if (q.kind === "ball") { const r = q.r * (1 + q.tall) / 2; return { ...q, r, tall: 1, c: turn(q.c), lo, hi }; }
    if (q.axis === 2) return { ...q, axis: 0 as const, c: turn(q.c), lo, hi };
    if (q.axis === 0) return { ...q, axis: 2 as const, c: turn([q.c[0] + q.length, q.c[1], q.c[2]]), r0: q.r1, r1: q.r0, lo, hi };
    return { ...q, c: turn(q.c), lo, hi };
  });
  return { move, half };
}

const OFF = 100;
const worn = (k: number): Hold => (s, p) => {
  const dots: Dot[] = [];
  const body = s.list.filter((q) => q.colour !== "#000000");
  const top = Math.max(...s.list.map((q) => q.hi[2])), eyes = p.eyeline ?? top * .7;
  if (within(k, BOOM + 4, SIT)) {
    // How far out their front is at their eyes, before they go over.
    const front = Math.min(0, ...body.filter((q) => q.lo[2] <= eyes && q.hi[2] >= eyes && q.lo[0] <= 0 && q.hi[0] >= 0).map((q) => q.lo[1]));
    const { move, half } = tip(s);
    // Their own dots (eyes and such) would stay behind standing: they are lifted out of the picture, and the solids put back.
    const hop = p.pose.hop ?? 0;
    s.lift(-OFF);
    p.pose.hop = hop + OFF;
    // Dizzy eyes, drawn where the eyes have gone.
    for (const q of [-1, 1]) {
      const [c, r] = spot([eyes + move, front - .02, half - q * .3]);
      dots.push(...stamp(["k.k", ".k.", "k.k"], { k: "#2b2140" }, c - 1, r + 1, -4));
    }
    // Little stars going round their head.
    if (k >= FLAT + 8) for (let i = 0; i < 2; i++) {
      const a = 2 * Math.PI * ((k - FLAT) / 24 + i / 2);
      const [c, r] = spot([eyes + move + .15 + .6 * Math.cos(a), front, 2 * half + .45 + .22 * Math.sin(a)]);
      dots.push(...stamp([".w.", "wyw", ".w."], { w: CREAM, y: "#f9cc69" }, c - 1, r + 1, -5), ...stamp(["..k..", ".k.k.", "k...k", ".k.k.", "..k.."], { k: INK }, c - 2, r + 2, -4.9));
    }
    return dots.map(([x, y, z, c]): Dot => [x, y, z - OFF, c]);
  }
  const small = within(k, MEW, MEW + 8) || within(k, MEW + 12, MEW + 20), loud = within(k, LOUD, LOUD + 12) || within(k, LOUD + 16, LOUD + 30);
  if (small || loud) {
    const face = Math.min(...body.filter((q) => q.lo[2] <= eyes && q.hi[2] >= eyes).map((q) => q.lo[0]));
    const [c, r] = spot([face, -.45, eyes - .12]);
    // Their mouth, open.
    dots.push(px(c + 1, r - 2, "#4e0632", -3), px(c + 2, r - 2, "#4e0632", -3));
    if (loud) dots.push(px(c + 1, r - 3, "#4e0632", -3), px(c + 2, r - 3, "#4e0632", -3));
    const grown = k % 8 < 4 ? 0 : 1;
    dots.push(...(loud ? rays(c - 1, r, [100, 140, 180, 220], 4 + grown, 9 + grown, true) : rays(c - 1, r, [135, 175], 3 + grown, 5 + grown)));
  }
  return dots;
};

/** Paws, one a little higher than the other. */
const PAWS = (up: number): Arm[] => [[-1, -.04, .3, .02 + up], [1, -.04, .3, .02 + up]];

function pose(k: number): Pose {
  const p: Pose = { blink: within(k, 20, 23) || within(k, 120, 123) || within(k, 128, 131) || within(k, 200, 203) || within(k, 362, 365) };
  // A step toward the cat, to be heard.
  p.dx = -.25 * ease(k, 34, 46);
  if (within(k, 34, 46)) p.step = Math.floor(k / 3) % 4;
  // The polite one: paws tucked, a little rise on their toes.
  if (within(k, MEW - 6, HUFF + 8)) p.arms = PAWS(.04 * bump(k, MEW - 6, MEW, MEW + 20, MEW + 28));
  p.hop = .1 * bump(k, MEW - 4, MEW, MEW + 4, MEW + 8) + .08 * bump(k, MEW + 8, MEW + 12, MEW + 16, MEW + 20);
  // Turns to us: well!
  if (within(k, 100, 132)) { p.face = 0; if (k >= 108 && k < 126) p.arms = [[-1, .34, .05, -.05], [1, .34, .05, -.05]]; }
  // A big breath, leaning back, and the loud one.
  if (within(k, 138, LOUD)) { p.dx = -.25 + .15 * ease(k, 138, 150); p.arms = [[-1, .3, -.1, -.12], [1, .3, -.1, -.12]]; p.hop = .14 * ease(k, 140, LOUD - 2); }
  if (within(k, LOUD, LOUD + 34)) {
    p.dx = -.1 - .3 * bump(k, LOUD, LOUD + 3, LOUD + 28, LOUD + 34);
    p.arms = [[-1, .18, .3, .24], [1, .18, .3, .24]];
    p.hop = .25 * bump(k, LOUD, LOUD + 3, LOUD + 10, LOUD + 14) + .25 * bump(k, LOUD + 16, LOUD + 19, LOUD + 26, LOUD + 30);
  } else if (k >= LOUD + 34) p.dx = -.1;
  // Waits, and waits; gives up.
  if (within(k, LOUD + 34, 204)) p.arms = PAWS(0);
  if (within(k, 204, 236)) { p.face = 0; if (k >= 212) p.arms = [[-1, .3, 0, -.18], [1, .3, 0, -.18]]; }
  // Oh! It's looking.
  if (within(k, 236, BOOM)) { p.arms = PAWS(.1 * ease(k, 240, 250)); p.hop = .15 * bump(k, 236, 240, 242, 246); }
  if (within(k, BOOM, BOOM + 4)) {
    // Off their feet.
    p.dx = -.1 + .5 * span(k, BOOM, BOOM + 4);
    p.hop = .25 + .15 * (k - BOOM);
    p.arms = [[-1, .4, 0, .3], [1, .4, 0, .3]];
    p.blink = true;
  } else if (within(k, BOOM + 4, SIT)) {
    // Flat on their back, feet toward the cat, with a bounce and a skid.
    const fly = span(k, BOOM + 4, FLAT);
    p.face = 0;
    p.dx = .6 + .65 * ease(k, BOOM + 3, FLAT + 7);
    p.hop = k < FLAT ? .7 * (1 - fly * fly) : .2 * Math.sin(Math.PI * Math.min(1, span(k, FLAT, FLAT + 6)));
    p.step = within(k, FLAT + 10, FLAT + 34) ? (Math.floor(k / 4) % 2 ? 1 : 3) : undefined;
    p.arms = [[-1, .3, .1, .25], [1, .3, .1, .25]];
  } else if (within(k, SIT, UP)) {
    // Sits up and shakes their head.
    p.sit = true;
    p.dx = 1.1 + (within(k, SIT + 4, SIT + 16) ? (Math.floor(k / 3) % 2 ? .1 : -.1) : 0);
    p.blink = k < SIT + 16;
  } else if (k >= UP) {
    // Tiptoes back, without a sound, one eye on the shelf.
    p.dx = 1.1 * (1 - ease(k, UP + 6, 374));
    if (within(k, UP + 6, 374)) {
      p.step = Math.floor(k / 5) % 4;
      p.arms = PAWS(0);
      p.hop = .1;
    }
  }
  p.hold = worn(k);
  return p;
}

export default {
  loop: LOOP,
  when: [],
  instead: "shelf-cat@bring.2",
  seats: [{ x: 0, y: 0, face: 3 }],
  least: 1,
  pose: (_, k) => pose(mod(k, LOOP)),
  stand: [
    { x: CAT.x, y: CAT.y, draw: (s, k) => cat(s, catPose(mod(k, LOOP))) },
    // The sound of it, in front of everyone.
    { x: 0, y: -.01, draw: (_, k) => roar(mod(k, LOOP)) },
  ],
} satisfies Act;
