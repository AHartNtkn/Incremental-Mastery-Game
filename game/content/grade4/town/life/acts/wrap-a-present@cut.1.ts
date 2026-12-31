// Two tie the green present by the ribbon shop's door. One lays a finger on the knot, the other hauls the ends out wide:
// the bow snaps tight with the finger in it. They swap places with great politeness, and it happens to the other one.
//
// (0, 0) is the middle of that present, (2.7, -1.7) in the building. The present is drawn over the building's own, its
// pixels copied exactly from presents.png (columns 159 to 174, rows 108 to 121), so that the bow can come undone and the
// whole thing can be lifted a pixel.
import type { Act, Arm, Face, Hold, Pose } from "../../../../../src/life/figure";
import type { Dot, V3 } from "../../../../../src/life/draw";

const LOOP = 480, UP = 10 * Math.SQRT1_2;
const INK: Record<string, string> = {
  p: "#1e3841", d: "#2d514a", i: "#437454", m: "#54924f", j: "#72a759", l: "#88ba5d", k: "#436156", n: "#568559",
  f: "#f9cc69", g: "#e3b347", b: "#c39d63", a: "#a57c5f", c: "#724f40", e: "#8b5846",
};
const FRONT = [..."1234"].map(() => "piiiiibbbbiiiiip").concat("cbbbbbbbbbbbbbbc", "cbbbbbbbbbbbbbbc", ..."123".split("").map(() => "iiiiiibbbbiiiiii"));
/** The bow tied, as the building has it. */
const TIED = ["..ceec..ceecc...", "ddfffggccffffgdd", "dmffffgbfffffgid", "djfffgbbffffgbid", "kllbbaffffbbanlk", ...FRONT];
/** Undone: the ribbon in a soft heap on the lid, its ends over the front. The heap hides where the loops stood. */
const LOOSE = ["..ggffggffggfg..", "ddjbbjffffjbbjdd", "dmmgmmfggfmmgmid", "djjfjjfffgjjfjid", "kllfllffffllflnk",
  "piifiibbbbiifiip", "piigiibbbbiigiip", "piiiiibbbbiiiiip", ...FRONT.slice(3)];
/** A finger is to go on this: the knot, waiting. */
const KNOT = LOOSE.map((row, i) => (i > 2 ? row : row.slice(0, 6) + ["cffc", "fggf", "bffb"][i] + row.slice(10)));

/** 0 to 1 between two frames, eased. */
const ease = (k: number, a: number, b: number) => { const t = Math.min(1, Math.max(0, (k - a) / (b - a))); return t * t * (3 - 2 * t); };
const mix = (a: number, b: number, t: number) => a + (b - a) * t;
const inside = (k: number, a: number, b: number) => k >= a && k < b;

// The story's moments. It is told twice, the second time with the two the other way about.
const UNDO = 34;
type Round = { finger: number; lay: number; take: number; pull: number; snap: number; tug: number; big: number; drop: number };
const ONE: Round = { finger: 0, lay: 44, take: 52, pull: 64, snap: 92, tug: 110, big: 130, drop: 180 };
const TWO: Round = { finger: 1, lay: 266, take: 268, pull: 278, snap: 300, tug: 313, big: 330, drop: 372 };
const SWAP = 192, BACK = 418, FREE = 402;

/** How far the present is moved, in pixels right and up: the bigger tug has it off the ground, toward whoever tugs. */
function moved(k: number): [number, number] {
  for (const r of [ONE, TWO]) if (inside(k, r.big + 7, r.big + 24)) return [1, 1];
  return [0, 0];
}
function look(k: number) {
  if (inside(k, UNDO, ONE.lay - 2) || inside(k, ONE.drop, TWO.lay - 2)) return LOOSE;
  if (inside(k, ONE.lay - 2, ONE.snap) || inside(k, TWO.lay - 2, TWO.snap)) return KNOT;
  return TIED;
}

function present(k: number): Dot[] {
  const [ox, oy] = moved(k), dots: Dot[] = [];
  const put = (c: number, row: number, colour: string) => dots.push([(c - 8 + .5) / 10, 0, (120 - row - .5) / UP, colour]);
  // What it has left behind is dark: under it, and at its side.
  if (ox || oy) { for (let c = 0; c < 16; c++) put(c, 121, "#1e3841"); for (let r = 111; r < 121; r++) put(0, r, "#1e3841"); }
  look(k).forEach((row, j) => [...row].forEach((c, i) => { if (c !== ".") put(i + ox, 108 + j - oy, INK[c]); }));
  // The snap: three little ticks fly off the bow.
  for (const r of [ONE, TWO]) if (inside(k, r.snap, r.snap + 7)) {
    const out = (k - r.snap) >> 1;
    for (const [c, row, dc, dr] of [[2, 105, -1, -1], [8, 104, 0, -1], [13, 105, 1, -1]]) for (const e of [0, 1]) put(c + dc * (out + e), row + dr * (out + e), "#faf3e0");
  }
  return dots;
}

/** A line of pixels from one point to another, two high: a ribbon, sagging by so much in the middle. */
function ribbon(a: V3, b: V3, sag: number): Dot[] {
  const n = Math.ceil(Math.max(Math.abs(b[0] - a[0]) * 10, Math.abs(b[1] + b[2] - a[1] - a[2]) * UP)) + 1;
  return Array.from({ length: n + 1 }, (_, i): Dot[] => {
    const t = i / n, x = mix(a[0], b[0], t), y = mix(a[1], b[1], t), z = mix(a[2], b[2], t) - sag * 4 * t * (1 - t);
    return [[x, y, z, "#f9cc69"], [x, y, z - 1 / UP, "#c39d63"]];
  }).flat();
}

const HOME = [1.6, -1.6];
/** Where each works: the finger's place at the present's right, the puller's at its left. */
const FINGER = 1.05, PULL = -1.5;
/** How far the puller's right hand is held out, toward the present. */
const PULL_OUT = .12;

/** One with a finger on the knot, standing at x. `wrapped` once the bow has it. */
const finger = (x: number, k: number, wrapped: boolean): Hold => (s, p, hands) => {
  const [ox, oy] = moved(k), from = hands[0], to: V3 = [.12 + ox / 10 - x, -.04, 1.38 + oy / UP];
  for (let i = 0; i <= 12; i++) s.ball("black", mix(from[0], to[0], i / 12), mix(from[1], to[1], i / 12), mix(from[2], to[2], i / 12), i < 10 ? .075 : .06);
  if (!wrapped) return;
  // The ribbon goes twice round, just clear of the bow, and a tail hangs from it.
  const at = (t: number, up: number, c: string): Dot => [mix(to[0], from[0], t), mix(to[1], from[1], t) - .08, mix(to[2], from[2], t) + up / UP, c];
  return [...[.42, .62].flatMap((t) => [-1, 0, 1].map((u) => at(t, u, u < 0 ? "#c39d63" : "#f9cc69"))), at(.52, 0, "#e3b347"), at(.52, -2, "#f9cc69"), at(.52, -3, "#f9cc69"), at(.52, -4, "#c39d63")];
};

/** One with the ribbon's ends, facing us at x: how tight it is (0 slack), how far out the left hand is held, and how
 *  many turns have caught round them. */
const ends = (x: number, k: number, tight: number, turns: number): Hold => (_s, p, hands) => {
  const [ox, oy] = moved(k), knot = (c: number, up: number): V3 => [c + ox / 10 - x, -.05, up + oy / UP], sag = .28 * (1 - tight);
  // Once the bow is there the ends come from its side, and leave it to be seen.
  const edge = look(k) === TIED ? -.55 : -.1;
  const [left, right] = hands;
  const half = right[0] - p.lean * right[2] - PULL_OUT + .02, front = right[1] - .05;
  // The far hand's end goes behind their back: nothing of it shows across them.
  const behind = ribbon(knot(edge, 1.34), left, sag).filter(([X, , Z]) => Math.abs(X - p.at(Z)[0]) > Math.max(half, .42));
  const dots = [...behind, ...ribbon(knot(edge, 1.06), right, sag * .6)];
  // A short tail beyond each fist.
  for (const [h, q] of [[left, -1], [right, 1]] as const) dots.push(...ribbon([h[0], h[1] - .02, h[2]], [h[0] + q * .06, h[1] - .02, h[2] - .22], 0));
  // Wound up: bands of it round their middle, all clear of the eyes.
  for (let t = 0; t < turns; t++) {
    const eye = p.eyeline ?? 1, z = t && eye < 1.1 ? eye + .3 : Math.max(.2, eye - .34 - .32 * t), [cx] = p.at(z), [a, b] = t % 2 ? [.08, -.05] : [-.05, .08];
    dots.push(...ribbon([cx - half - .08, front, z + a], [cx + half + .08, front, z + b], 0));
  }
  return dots;
};

/** A blink now and then, each in their own time. */
const blinks = (seat: number, k: number) => (k + seat * 29) % 67 < 3;

/** Walking from one side to the other after a great deal of "after you". `first` is who goes behind the present. */
function swap(seat: number, k: number, t0: number, from: number, first: number): Pose {
  const t = k - t0, rest = HOME[seat], side = Math.sign(from), x0 = from, x1 = -side * 1.6;
  const pose: Pose = { dx: x0 - rest, face: side > 0 ? 3 : 1 };
  // A bow each, in turn, then one together: a dip, a tip forward and a hand shown the way.
  const bows = seat === first ? [[2, 16], [30, 42]] : [[16, 30], [30, 42]];
  if (t < 42) {
    if (bows.some(([a, b]) => inside(t, a, b))) {
      const [a, b] = bows.find(([a, b]) => inside(t, a, b))!, d = Math.sin(Math.PI * (t - a) / (b - a));
      return { ...pose, face: 0, lean: -side * .15 * d, hop: -.07 * d, blink: d > .7, arms: [[side < 0 ? 1 : -1, .45 * d, .1, -.15 + .2 * d], [side < 0 ? -1 : 1, .05, .1, -.3]] };
    }
    return { ...pose, blink: blinks(seat, k) };
  }
  // Round they go, one behind the present and one before it.
  const u = ease(t, 42, 68), deep = seat === first ? .75 : -.6, v = Math.sin(Math.PI * u);
  if (u >= 1) return { dx: x1 - rest, face: side > 0 ? 1 : 3, blink: blinks(seat, k) };
  return { dx: mix(x0, x1, u) - rest, dy: deep * Math.min(1, v * 1.6), face: side > 0 ? 3 : 1, step: Math.floor(k / 3) % 4 };
}

function pose(seat: number, k: number): Pose {
  const home = HOME[seat];
  if (inside(k, SWAP, SWAP + 68)) return swap(seat, k, SWAP, seat === ONE.finger ? FINGER : PULL, 0);
  if (inside(k, BACK, BACK + 60)) {
    // Back again, a shade quicker: the one who goes behind goes first.
    const p = swap(seat, k, BACK - 14, seat === TWO.finger ? FINGER : PULL, 1);
    return p;
  }
  if (k >= BACK + 60) return { blink: blinks(seat, k) };
  const r = k < SWAP ? ONE : TWO, hasFinger = seat === r.finger, at = hasFinger ? FINGER : PULL, face: Face = k < (r === ONE ? 28 : SWAP + 78) ? (hasFinger ? 3 : 1) : 0;
  // Where this one stood when the round began, and where its work takes it.
  const start = r === ONE ? home : hasFinger ? 1.6 : -1.6;
  let x = mix(start, at, ease(k, r === ONE ? 14 : SWAP + 68, r === ONE ? 28 : SWAP + 78));
  const walking = r === ONE ? inside(k, 14, 28) : inside(k, SWAP + 68, SWAP + 78) && Math.abs(start - at) > .2;
  const out: Pose = { face, step: walking ? Math.floor(k / 3) % 4 : undefined, blink: blinks(seat, k) };

  if (hasFinger) {
    // The tugs: away from the present, the finger staying where it is.
    const small = Math.sin(Math.PI * ease(k, r.tug, r.tug + 14)), big = ease(k, r.big, r.big + 8) * (1 - ease(k, r.big + 22, r.big + 34));
    x += .16 * small + .34 * big;
    const on = inside(k, r.lay, r === ONE ? r.drop + 2 : FREE);
    if (on) {
      const caught = k >= r.snap;
      out.arms = [[-1, 0, 0, 0]];
      out.hold = finger(x, k, caught);
      if (inside(k, r.big + 4, r.big + 24)) out.lean = .07;
      // A look at the finger, then at each other.
      if (inside(k, r.snap + 6, r.tug)) out.look = [-1, -1];
      if (r === TWO && inside(k, r.drop + 6, FREE)) {
        // Admiring the bow with their head on one side, then remembering.
        out.lean = .1 * ease(k, r.drop + 6, r.drop + 12) * (1 - ease(k, FREE - 14, FREE - 10));
        out.look = k > FREE - 12 ? [-1, -1] : undefined;
        if (inside(k, r.drop + 14, r.drop + 26)) out.blink = true;
      }
    }
    // Stepping back to admire it, they find the hand stays behind. Then free, with a little start.
    if (r === TWO && k >= r.drop) {
      x += .45 * ease(k, r.drop, r.drop + 10) + .15 * ease(k, FREE, FREE + 4) - .6 * ease(k, FREE + 8, BACK);
      if (inside(k, FREE, FREE + 8)) { out.hop = .12 * Math.sin(Math.PI * (k - FREE) / 8); out.arms = [[-1, .3, .05, .3], [1, .3, .05, .3]]; }
    }
  } else {
    const hauled = ease(k, r.pull, r.snap), again = Math.sin(Math.PI * ease(k, r.tug + 4, r.tug + 16));
    // (The first time round, a step in again once they have let go.)
    x -= (.3 * hauled + .1 * again) * (r === ONE ? 1 - ease(k, r.drop, r.drop + 8) : 1);
    const holding = r === ONE ? inside(k, 26, UNDO + 6) || inside(k, r.take, r.drop) : inside(k, r.take, r.drop);
    if (r === ONE && inside(k, 26, UNDO + 6)) {
      // First the old bow is undone, with one neat pull.
      const t = ease(k, 28, UNDO + 4);
      x -= .2 * t;
      out.arms = [[-1, .3 * t, .05, .12], [1, PULL_OUT, .05, -.1]];
      out.lean = -.1 * t;
      out.hold = ends(x, k, t, 0);
    } else if (holding) {
      const wide = ease(k, r.take, r.snap), braced = k >= r.pull && k < r.drop - 8;
      out.arms = [[-1, .1 + .32 * wide, .05, .05 + .2 * wide], [1, PULL_OUT, .05, -.15]];
      // Right back on their heels.
      out.lean = -.15 * hauled * (1 - ease(k, r.drop - 8, r.drop));
      out.look = out.look ?? [1, 0];
      out.hold = ends(x, k, k < r.pull ? 0 : hauled * (k < r.drop - 8 ? 1 : 1 - ease(k, r.drop - 8, r.drop)),
        r === ONE || k < r.drop - 8 ? (k >= r.big + 6 ? Math.min(2, 1 + ((k - r.big - 6) >> 3)) : 0) : 0);
      if (braced) out.legs = [[.12 * hauled, .05, 0], [-.04 * hauled, .05, 0]];
      if (inside(k, r.pull + 8, r.snap)) out.blink = true;
    }
    if (r === ONE && inside(k, ONE.drop, SWAP)) out.arms = [[1, .2, .1, -.05]];
    if (r === TWO && inside(k, r.drop, BACK)) {
      // Hands together over such a bow, rocking with pride; then a look at the other one.
      x = mix(PULL - .3, PULL, ease(k, r.drop, r.drop + 8));
      const sway = Math.sin((k - r.drop) / 6);
      out.arms = [[-1, -.2, .25, -.05], [1, -.2, .25, -.05]];
      out.lean = .06 * sway * (k < FREE - 12 ? 1 : 0);
      out.hop = .05 * Math.max(0, sway) * (k < FREE - 12 ? 1 : 0);
      if (inside(k, r.drop + 20, r.drop + 30)) out.blink = true;
      if (k >= FREE - 8) out.look = [1, 0];
    }
  }
  // The look between them, once it has come to this: everything stops.
  if (inside(k, r.big + 26, r.drop - 8)) { out.look = [hasFinger ? -1.4 : 1.4, 0]; out.blink = inside(k, r.big + 34 + seat * 6, r.big + 37 + seat * 6); }
  out.dx = x - home;
  return out;
}

const act: Act = {
  loop: LOOP,
  when: ["recess", "lunch", "evening"],
  seats: [{ x: HOME[0], y: 0, face: 3 }, { x: HOME[1], y: 0, face: 1 }],
  least: 2,
  pose,
  stand: [{ x: 0, y: .05, draw: (_s, k) => present(k) }],
};
export default act;
