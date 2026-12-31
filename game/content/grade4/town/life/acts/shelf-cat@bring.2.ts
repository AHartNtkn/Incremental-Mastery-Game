/** The ginger cat of the packing house bring.2, which sits on the shelf above the balls and minds everybody's business:
 *  its tail swings, its ears turn, it looks down at whoever is below, washes a paw, dozes off, and wakes as if it had
 *  never been asleep. `cat` draws it in any pose, for the activities that meet it; cat(s, {}) is it at rest.
 *
 *  It used to be part of the building's picture, behind the crate of balls on the lift's landing and behind a rod of the
 *  lift. A creature is drawn over the whole building, so the cat is drawn here together with those pieces (copied from
 *  building.py), and only the pixels it changes are kept. The whopper crate (big-lot.py) covers a little more, and
 *  its pixels are left alone too, except by what hangs or reaches in front of it: the tail and a raised paw. */
import { draw, Solids, type Dot, type V3 } from "../../../../../src/life/draw";
import type { Act } from "../../../../../src/life/figure";
import { mod, span, swing } from "../../../../../src/life/motion";
import { C45, px, spot, stamp } from "../../../../../src/life/pixels";

export type CatPose = {
  /** How far the hanging tail's end swings: -1 (left) to 1 (right). */ tail?: number;
  /** -1 laid back to 1 pricked up. */ ears?: number;
  /** A flick of its left and right ear (as we see them), each 0 to 1. */ twitch?: [number, number];
  /** The head turned: -1 (to our left, face almost gone) to 1 (right). Looking at someone below is about ±.4. */ turn?: number;
  /** The head tipped: -1 (looking down) to 1 (nose in the air). */ nod?: number;
  /** Eyes closed. */ shut?: boolean;
  /** Wide eyes, pricked ears, a little start: 0 to 1 (the eyes change from .5). */ surprise?: number;
  /** 0 closed to 1, one enormous meow (the eyes squeeze shut from .6 unless `shut` says otherwise). */ mouth?: number;
  /** 0 to 1, a breath in. */ breath?: number;
  /** 0 to 1: the head sinks and nods off, eyes closed from .5, ears slack. */ asleep?: number;
  /** A front paw: 0 resting on the shelf, 1 raised beside its head, 2 swiped forward and down. `pawAt` says where. */ bat?: number;
  /** 0 to 1: the paw at its mouth, being washed, with its tongue out from .9. */ lick?: number;
  /** Which paw `bat` and `lick` move: -1 the one on our left (the default), 1 on our right. */ paw?: -1 | 1;
};

/** Where the cat sits, in the building's units (building.json). */
const HOME: V3 = [.72, 1.25, 6];
/** Its (0, 0, 0) on the building picture's pixels: columns right and rows up of the building's (0, 0, 0). */
const COL = Math.round(HOME[0] * 10), ROW = Math.round((HOME[1] + HOME[2]) * C45 * 10);
const W = 70, H = 120, FOOT = 112;

const clamp = (v: number, a = 0, b = 1) => Math.min(b, Math.max(a, v));
const mix = (a: V3, b: V3, t: number): V3 => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t];

/** The paw's middle, from the cat's own (0, 0, 0). */
function pawPlace({ bat = 0, lick = 0, paw = -1 }: CatPose): V3 {
  const rest: V3 = [paw * .24, -.52, .1];
  if (lick > 0) return mix(rest, [paw * .3, -.95, .7], clamp(lick));
  const up: V3 = [paw * .78, -.6, 1.15], down: V3 = [paw * .55, -1.15, .3];
  return bat <= 1 ? mix(rest, up, clamp(bat)) : mix(up, down, clamp(bat - 1));
}
/** Where that paw is, in the building's units: for a ball that it bats. */
export const pawAt = (pose: CatPose): V3 => pawPlace(pose).map((v, i) => v + HOME[i]) as V3;

/** The tail: a strip hanging over the shelf's edge, its end swinging. */
function tail(s: Solids, pose: CatPose, [x, y, z]: V3) {
  const t = clamp(pose.tail ?? 0, -1, 1), wide = .24 + .14 * clamp(pose.surprise ?? 0);
  for (let i = 0; i < 5; i++) s.box("orange", x + .55 + .4 * t * ((4 - i) / 4) ** 1.6, y - .55, z - .7 + .2 * i, wide, .2, .2);
}
/** A raised paw and the leg it is on. */
function arm(s: Solids, pose: CatPose, [x, y, z]: V3) {
  const at = pawPlace(pose), side = pose.paw ?? -1, from: V3 = [side * .28, -.2, .5];
  for (let i = 0; i < 6; i++) { const [a, b, c] = mix(from, at, i / 6); s.ball("orange", x + a, y + b, z + c, .15); }
  s.ball("cream", x + at[0], y + at[1], z + at[2], .18);
}

/** The whole cat about `o`, and the pixels of its face that are set by hand. */
function body(s: Solids, pose: CatPose, o: V3): Dot[] {
  const [x, y, z] = o, dots: Dot[] = [];
  const asleep = clamp(pose.asleep ?? 0), surprise = clamp(pose.surprise ?? 0), mouth = clamp(pose.mouth ?? 0), breath = clamp(pose.breath ?? 0);
  const lick = clamp(pose.lick ?? 0), moved = lick > .02 || (pose.bat ?? 0) > .02, side = pose.paw ?? -1;
  const yaw = 1.5 * clamp(pose.turn ?? 0, -1, 1), pitch = .6 * clamp((pose.nod ?? 0) - .2 * asleep - .25 * lick + .35 * mouth, -1, 1);
  const ears = clamp((pose.ears ?? 0) - .7 * asleep + surprise, -1, 1);

  s.ball("orange", x, y + .15, z + .42 + .03 * breath, .56 + .025 * breath);
  s.ball("cream", x, y - .28, z + .38 + .03 * breath, .28);

  // The head: a ball about its middle, and everything on it turned and tipped with it.
  const head: V3 = [x, y - .2 - .12 * asleep, z + 1.12 + .025 * breath - .1 * asleep + .1 * surprise + .1 * mouth];
  const place = (dx: number, dy: number, dz: number): V3 => {
    const py = dy * Math.cos(pitch) + dz * Math.sin(pitch), pz = dz * Math.cos(pitch) - dy * Math.sin(pitch);
    return [head[0] + dx * Math.cos(yaw) - py * Math.sin(yaw), head[1] + dx * Math.sin(yaw) + py * Math.cos(yaw), head[2] + pz];
  };
  s.ball("orange", ...head, .48);
  ([-1, 1] as const).forEach((q, n) => {
    const flick = pose.twitch?.[n] ?? 0, low = Math.max(0, -ears);
    const [ex, ey, ez] = place(q * (.32 + .1 * low + .12 * flick), .1, .28 - .1 * low - .06 * flick);
    s.cone("orange", ex, ey, ez, .25, 0, .65 + .14 * Math.max(0, ears) - .28 * low - .2 * flick);
  });

  // Seen from the front enough to be drawn.
  const front = (p: V3) => p[1] - head[1] < -.14;
  const shut = pose.shut ?? (asleep >= .5 || mouth >= .6), wide = surprise >= .5;
  // Turned or tipped far, the eyes and nose stand out further, so that they still read.
  const off = clamp(Math.abs(yaw) / 1.5 + Math.abs(pitch) / .6);
  for (const q of [-1, 1]) {
    const eye = place(q * .22, -.49 - .05 * off, .1);
    if (!front(eye)) continue;
    const [c, r] = spot([eye[0], eye[1] - .05, eye[2]]);
    if (!shut && !wide) {
      if (off < .2) s.box("black", eye[0], eye[1] - .05, eye[2] - .08, .12, .1, .16);
      else dots.push(px(c, r, "#0d021e", -2), px(c, r - 1, "#0d021e", -2));
      continue;
    }
    if (wide) dots.push(...stamp([".ww.", "wkkw", "wkkw", ".ww."], { w: "#faf3e0", k: "#0d021e" }, c - (q < 0 ? 2 : 1), r + 2, -2));
    else dots.push(...stamp(mouth >= .6 ? (q < 0 ? ["k..", ".kk", "k.."] : ["..k", "kk.", "..k"]) : ["k.k", ".k."], { k: "#4e2c2f" }, c - 1, r + (mouth >= .6 ? 1 : 0), -2));
  }

  const nose = place(0, -.42 - .14 * clamp(Math.abs(yaw) / 1.5), -.19);
  s.ball("cream", ...nose, .17 + .03 * clamp(Math.abs(yaw) / 1.5));
  // A pink tip to a nose held up in profile.
  if (mouth <= .08 && pitch > .3 && Math.abs(yaw) > .8) {
    const [c, r] = spot([nose[0] + .14 * Math.sign(yaw), nose[1], nose[2] + .1]);
    dots.push(px(c, r, "#c34a48", -2));
  }
  if (front(nose)) {
    const [c, r] = spot([nose[0], nose[1] - .17, nose[2]]);
    if (mouth > .08) {
      const rows = mouth < .35 ? [".kk.", ".pp."] : mouth < .65 ? [".kkkk.", "kkkkkk", ".kppk."]
        : mouth < .9 ? [".kkkk.", "kwkkwk", "kkkkkk", "kppppk", ".kkkk."]
          : ["..kkkk..", ".kwkkwk.", "kkwkkwkk", "kkkkkkkk", "kkppppkk", ".kppppk.", "..kkkk.."];
      dots.push(...stamp(rows, { k: "#4e0632", p: "#d89898", w: "#faf3e0" }, c - rows[0].length / 2, r, -2));
      // A pink nose to top it.
      dots.push(px(c - 1, r + 1, "#c34a48", -2), px(c, r + 1, "#c34a48", -2));
    }
  }

  for (const q of [-1, 1]) if (!(moved && q === side)) s.ball("cream", x + q * .24, y - .52, z + .1, .17);
  if (moved) arm(s, pose, o);
  if (lick >= .9) {
    const [c, r] = spot([nose[0] + side * .06, nose[1] - .5, nose[2] - .08]);
    dots.push(px(c, r, "#d89898", -2), px(c - 1, r, "#d89898", -2), px(c, r - 1, "#c34a48", -2));
  }
  tail(s, pose, o);
  return dots;
}

/** building.py's pieces around the cat: the rack and its shelf, the landing, the rods of the lift and the crate on it. */
function around(k: Solids) {
  for (const x of [-1.45, 1.45]) for (const y of [1, 2.2]) k.box("purple", x, y, 0, .3, .3, 9.4);
  k.box("purple", 0, 2.2, 9.1, 3.2, .3, .35);
  k.box("purple", 0, 1, 5.75, 3.2, 1.5, .25);
  k.box("purple", 0, -.1, 4.45, 3.3, 1.5, .35);
  for (const x of [-1.15, 1.15]) k.box("metal", x, .9, 4.8, .12, .1, 4.4);
  k.box("card", 0, .45, 4.8, 1.6, 1, .55);
  k.box("cream", 0, .41, 4.8 + .55 * .28, 1.6 * .42, .08, .55 * .36);
  for (const [y, n] of [[.8, 2], [1.2, 1]]) for (let i = 0; i < n; i++) k.ball("red", (i - (n - 1) / 2) * .56, y, 4.8 + .55 + .15, .3);
}

/** The buildings' outline (look.py), which draw() only gives an edge with nothing behind it: the cat's orange is darkened
 *  wherever it stands out from something well behind it. */
const EDGE: Record<string, string> = { "#f4964c": "#7c2938", "#f9cc69": "#8b5846", "#d57c47": "#4e2c2f", "#c39d63": "#4e2c2f" };
/** The height on screen of the shelf's front edge, above which all that is behind the cat is far behind it. */
const SHELF = Math.round((1 + 6) * C45 * 10) + 2;

const picture = (build: (s: Solids) => Dot[] | void) => draw((s) => { s.floor = [0, 0, 0, 0]; return build(s); }, W, H, FOOT).data;
let bare: Uint8ClampedArray | undefined, front: Uint8ClampedArray | undefined, whopper: Uint8ClampedArray | undefined;

/** The cat in a pose, about its own (0, 0, 0) where building.json puts it. */
export function cat(s: Solids, pose: CatPose): Dot[] {
  s.floor = [0, 0, 0, 0];
  bare ??= picture(around);
  // Those of them that stand before the cat.
  front ??= picture((k) => {
    for (const x of [-1.15, 1.15]) k.box("metal", x, .9, 4.8, .12, .1, 4.4);
    for (const x of [-1.45, 1.45]) k.box("purple", x, 1, 0, .3, .3, 9.4);
    k.box("card", 0, .45, 4.8, 1.6, 1, .55);
    for (const [y, n] of [[.8, 2], [1.2, 1]]) for (let i = 0; i < n; i++) k.ball("red", (i - (n - 1) / 2) * .56, y, 5.5, .3);
  });
  // What big-lot.py draws.
  whopper ??= picture((k) => {
    k.box("card", 0, -.2, 4.65, 3.1, 1, 1.25);
    for (const [y, z, n] of [[0, 6.05, 5], [.4, 6.08, 4]]) for (let i = 0; i < n; i++) k.ball("red", (i - (n - 1) / 2) * .58, y, z, .32);
  });
  const lit = picture((k) => { around(k); return body(k, pose, HOME); });
  const alone = picture((k) => body(k, pose, HOME));
  const loose = picture((k) => { tail(k, pose, HOME); if ((pose.lick ?? 0) > .02 || (pose.bat ?? 0) > .02) arm(k, pose, HOME); });
  const dots: Dot[] = [];
  for (let j = 0; j < H; j++) for (let i = 0; i < W; i++) {
    const at = (j * W + i) * 4;
    if (lit[at + 3] < 255 || (bare[at + 3] === 255 && lit[at] === bare[at] && lit[at + 1] === bare[at + 1] && lit[at + 2] === bare[at + 2])) continue;
    if (whopper[at + 3] === 255 && loose[at + 3] < 255) continue;
    const colour = "#" + [0, 1, 2].map((n) => lit[at + n].toString(16).padStart(2, "0")).join("");
    const edge = alone[at + 3] === 255 && FOOT - 1 - j > SHELF && [-4, 4, -4 * W, 4 * W].some((by) => alone[at + by + 3] < 255 && front![at + by + 3] < 255);
    dots.push(px(i - W / 2 - COL, FOOT - 1 - j - ROW, (edge && EDGE[colour]) || colour));
  }
  return dots;
}

const LOOP = 384;
const ease = (k: number, a: number, b: number) => swing(span(k, a, b));
/** Up between a and b, held, and down again between c and d. */
const bump = (k: number, a: number, b: number, c: number, d: number) => ease(k, a, b) - ease(k, c, d);

/** The creature's own life: what it is doing at frame k. */
function idle(k: number): CatPose {
  const blink = [30, 92, 160, 352].some((at) => k >= at && k < at + 3);
  const flick = (at: number) => bump(k, at, at + 2, at + 3, at + 7);
  // Looks down at someone on the left, then on the right.
  const left = bump(k, 40, 52, 74, 86), right = bump(k, 100, 112, 134, 146);
  // A wash of one paw, with little licks.
  const wash = bump(k, 168, 180, 214, 224), licks = wash > .99 ? .5 - .5 * Math.cos(2 * Math.PI * (k - 180) / 12) : 0;
  // Nods, catches itself, nods for good; then up with a start, and looks away as if nothing had happened.
  const asleep = .55 * bump(k, 232, 250, 254, 260) + bump(k, 262, 284, 318, 321);
  const start = bump(k, 318, 321, 328, 334), airs = bump(k, 334, 342, 364, 374);
  return {
    tail: Math.sin(2 * Math.PI * k / 96) * (1 - asleep) * (1 - start),
    breath: asleep > .5 ? .5 - .5 * Math.cos(2 * Math.PI * (k - 272) / 32) : 0,
    turn: -.4 * left + .4 * right + .62 * airs,
    nod: -.7 * (left + right) + .9 * airs - .2 * licks * wash,
    twitch: [flick(18) + flick(146) + flick(296), flick(96) + flick(228) + flick(378)],
    ears: .4 * (left + right),
    lick: wash * (1 - .22 * licks),
    asleep, surprise: start,
    shut: asleep >= .5 || (wash > .6) || airs > .6 || blink ? true : undefined,
  };
}

/** Little z's drifting up from its head while it sleeps. */
function snore(k: number): Dot[] {
  return [276, 292, 308].flatMap((at, n) => {
    const t = (k - at) / 22;
    if (t < 0 || t >= 1) return [];
    const [c, r] = spot([.8 + .7 * t + .08 * Math.sin(t * 7), 0, 2 + 1.8 * t]);
    return stamp(n === 1 || t > .5 ? ["zzzz", "..z.", ".z..", "zzzz"] : ["zzz", ".z.", "zzz"], { z: "#461c7a" }, c, r, -3);
  });
}

export default {
  loop: LOOP,
  when: [],
  seats: [],
  least: 0,
  pose: () => ({}),
  stand: [{ x: 0, y: 0, draw: (s, k) => [...cat(s, idle(mod(k, LOOP))), ...snore(mod(k, LOOP))] }],
} satisfies Act;
