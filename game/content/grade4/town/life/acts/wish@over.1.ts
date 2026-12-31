/** A small moment on the toss house's roof (buildings/over.1). Somebody walks out past the last column and gazes up at the
 *  gold star, folds their hands, squeezes both eyes shut and wishes with their whole body, up on tiptoe. One eye opens a
 *  crack: nothing. Shut again, harder. Unseen, the star gives one slow twinkle and lets fall a tiny spark, which drifts
 *  down and settles on their head. They peep again, see nothing, sigh, and go back the way they came, softly glowing. */
import { draw, type Dot, type Solids, type V3 } from "../../../../../src/life/draw";
import type { Act, Body, Face, Hold, Pose } from "../../../../../src/life/figure";
import { mod, span, swing } from "../../../../../src/life/motion";
import { px, spot } from "../../../../../src/life/pixels";

const LOOP = 288;
/** The frames at which things happen. */
const GO = 6, THERE = 30, FOLD = 54, SHUT = 66, PEEP = 104, AGAIN = 122, TWINKLE = 132, FALL = 146, HANDOVER = 182, LANDS = 198, PEEP2 = 208, LOOK = 218, SIGH = 226, TURN = 246, HOME = 276;

/** From the seat to where they wish: clear of the last column, by the roof's edge. */
const SPOT = 1.85;
/** building.json's `at`, and the roof's right edge, both in the building's own units. */
const AT = 2.2, EDGE = 4.4;
/** The middle of the gold star (winners-star.py), from the seat: how far right, and how high on screen (y + z). */
const STAR = { x: -AT, up: 5.5 };
/** How high above their feet the falling spark passes from the sky to their own picture: over every head. */
const OVER = 2.9;

const WHITE = "#faf3e0", PALE = "#ffeea2", GOLD = "#f9cc69", ORANGE = "#f4964c", INK = "#83364f";
const mix = (a: number, b: number, t: number) => a + (b - a) * t;
const ease = (k: number, a: number, b: number) => swing(span(k, a, b));

const X = (k: number) => SPOT * (ease(k, GO, THERE) - ease(k, TURN + 4, HOME));

type Eyes = "open" | "shut" | "tight" | "peep";
/** A kind draws its eyes by asking `blink` three times: once for their colour, then once for each eye, whether it has no
 *  upper pixel (figure.ts Body.eyes). Answering those in turn opens one eye and leaves the other a slit, or, for eyes
 *  screwed tight, leaves both as dark slits, which show better than a blink. */
function eyed(p: Pose, eyes: Eyes): Pose {
  let asked = 0;
  return Object.defineProperty(p, "blink", { enumerable: true, get: () => {
    const n = asked++ % 3;
    return eyes === "shut" || (eyes === "tight" && n > 0) || (eyes === "peep" && n === 2);
  } });
}

/** A twinkle: a bright heart and four rays `r` pixels long, about column c and row w. */
function glint(c: number, w: number, r: number, ray = ORANGE, heart = WHITE, gap = 0): Dot[] {
  const dots: Dot[] = [];
  for (let i = gap + 1; i <= r; i++) for (const [a, b] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) dots.push(px(c + a * i, w + b * i, i === 1 ? PALE : ray));
  if (!gap) dots.push(px(c, w, heart));
  return dots;
}
/** The spark itself: a tiny gold cross with a white heart, edged so that it shows against the yellow roof and the paper. */
function spark(at: V3, k: number): Dot[] {
  const [c, w] = spot(at), big = Math.floor(k / 5) % 2 === 0, dots: Dot[] = [];
  for (const [a, b] of [[2, 0], [-2, 0], [0, 2], [0, -2], [1, 1], [-1, 1], [1, -1], [-1, -1]]) if (big || Math.abs(a) !== 2 && Math.abs(b) !== 2) dots.push(px(c + a, w + b, ORANGE));
  for (const [a, b] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) dots.push(px(c + a, w + b, PALE));
  dots.push(px(c, w, WHITE));
  return dots;
}

/** The star's one slow twinkle, and the spark on its way down to them. */
function sky(_: Solids, k: number): Dot[] {
  const dots: Dot[] = [], [c, w] = spot([STAR.x, 0, STAR.up]);
  const t = span(k, TWINKLE, TWINKLE + 30);
  if (t > 0 && t < 1) {
    const r = Math.round(7 * Math.sin(Math.PI * t));
    // Rays from beyond its points, then a little ring of light between them.
    dots.push(...glint(c, w, 6 + r, ORANGE, WHITE, 6));
    if (r >= 3) for (const [a, b] of [[1, 1], [-1, 1], [1, -1], [-1, -1]]) for (let i = 6; i <= 3 + r; i++) dots.push(px(c + a * i, w + b * i, i < 8 ? WHITE : ORANGE));
    if (r >= 5) dots.push(px(c - 1, w + 1, WHITE), px(c, w + 1, WHITE), px(c, w + 2, WHITE));
  }
  if (k >= FALL && k < HANDOVER) {
    const path = (j: number): V3 => {
      const u = span(j, FALL, HANDOVER), v = .5 * u + .5 * swing(u);
      // Out and down in one lazy arc, swaying like a feather.
      return [mix(STAR.x + .2, SPOT, v) + .28 * Math.sin(u * Math.PI * 3) * (1 - u), 0, mix(STAR.up - .7, OVER, u) + .5 * Math.sin(Math.PI * u)];
    };
    for (const [late, colour] of [[10, ORANGE], [5, GOLD]] as const) if (k - late >= FALL) dots.push(px(...spot(path(k - late)), colour));
    dots.push(...spark(path(k), k));
  }
  return dots;
}

/** A soft rim of light about everything of them, `much` 0 to 1. */
function halo(s: Solids, k: number, much: number): Dot[] {
  const list = s.list, pic = draw((o) => { o.list = list; o.floor = [0, 0, 0, 0]; }, 44, 48, 38);
  const solid = (i: number, j: number) => i >= 0 && j >= 0 && i < pic.w && j < pic.h && pic.data[(j * pic.w + i) * 4 + 3] === 255;
  const near = (i: number, j: number, far: number) => {
    for (let a = -far; a <= far; a++) for (let b = -far; b <= far; b++) if (Math.abs(a) + Math.abs(b) <= far && solid(i + a, j + b)) return true;
    return false;
  };
  const dots: Dot[] = [];
  for (let j = 0; j < pic.h; j++) for (let i = 0; i < pic.w; i++) {
    if (solid(i, j)) continue;
    const c = i - pic.left, w = pic.foot - j - 1;
    if (near(i, j, 1)) { if (much > .35) dots.push(px(c, w, much > .7 && mod(i + j + Math.floor(k / 6), 4) < 2 ? WHITE : PALE)); }
    // The outer light breathes: one pixel in four, changing places slowly.
    else if (much > .6 && near(i, j, 2) && mod(i + j + Math.floor(k / 9), 4) === 0) dots.push(px(c, w, ORANGE));
  }
  return dots;
}

/** Everything that belongs to their own picture: folded hands, the spark's landing, the glow, the sigh. */
const worn = (k: number): Hold => (s, p: Body, hands) => {
  const dots: Dot[] = [], eyes = p.eyeline ?? 1.3;
  s.floor = [-3, EDGE - AT - X(k), -1, 3];
  const top = Math.max(...s.list.map((q) => q.hi[2])), front = -Math.min(...s.list.map((q) => q.lo[1]));
  const half = Math.max(...s.list.map((q) => q.hi[0]));

  // Folded hands: elbows out, both fists together under the chin, in front of them. They come up from their sides.
  const fold = ease(k, FOLD, SHUT) - ease(k, LOOK, SIGH);
  if (hands.length === 2 && p.face === 0 && fold > 0) {
    const knot: V3 = [p.at(eyes)[0], -front - .02, Math.max(.35, eyes - .55)];
    hands.forEach((from, i) => {
      const q = i ? 1 : -1, end: V3 = [mix(from[0] + q * .1, knot[0] + q * .06, fold), mix(from[1], knot[1], fold), mix(from[2] - .38, knot[2], fold)];
      const elbow: V3 = [from[0] + q * .2 * fold, mix(from[1], knot[1], .5 * fold), Math.min(from[2], end[2]) - .14 * fold];
      for (let n = 0; n <= 10; n++) {
        const t = n / 10;
        s.ball("black", ...([0, 1, 2].map((c) => mix(mix(from[c], elbow[c], t), mix(elbow[c], end[c], t), t)) as V3), .075);
      }
    });
    if (fold > .9) {
      s.ball("black", knot[0], knot[1], knot[2], .15);
      // A glint of knuckles, to tell the clasp from a dark body.
      const [c, w] = spot(knot);
      dots.push(px(c - 1, w + 1, "#b4abc2"), px(c, w + 1, "#b4abc2"));
    }
  }

  // Trying so hard: two little strokes each side of their head, more the second time.
  const hard = (k >= SHUT + 12 && k < PEEP - 2) || (k >= AGAIN + 8 && k < TWINKLE + 26);
  if (hard && Math.floor(k / 6) % 3 !== 2) {
    const [c, w] = spot([p.at(eyes)[0], 0, eyes + .25]), out = Math.ceil(half * 10) + 2;
    for (const q of [-1, 1]) {
      const x = c + (q < 0 ? -out - 1 : out);
      dots.push(px(x, w, INK), px(x + q, w + 1, INK));
      if (k >= AGAIN) dots.push(px(x + q, w - 2, INK), px(x + 2 * q, w - 2, INK));
    }
  }

  const crown: V3 = [p.at(top)[0], -.1, top + .42];
  // The glow: from the moment it lands, strongest as they set off, and gone by the time they are home.
  const glow = ease(k, LANDS, LANDS + 24) - .5 * ease(k, HOME - 12, HOME) - .5 * ease(k, HOME, LOOP - 2);
  if (glow > 0) dots.push(...halo(s, k, glow));
  if (k >= HANDOVER && k < LOOP - 14) {
    const t = span(k, HANDOVER, LANDS), sway = .18 * Math.sin(Math.PI * 2 * Math.min(1, t));
    dots.push(...spark([mix(0, crown[0], swing(t)) + sway * (1 - Math.min(1, t)), 0, mix(OVER, crown[2] + crown[1], swing(t))], k));
    // It settles with a tiny ring of light.
    const age = k - LANDS;
    if (age >= 0 && age < 10) {
      const [c, w] = spot(crown), r = 3 + Math.floor(age / 3);
      for (const [a, b] of [[1, 0], [-1, 0], [.8, .7], [-.8, .7], [0, 1]]) dots.push(px(c + Math.round(a * r), w + Math.round(b * r), age < 5 ? WHITE : ORANGE));
    }
  }
  // Motes of the glow, rising off them and left behind as they go.
  if (k >= LANDS + 16 && k < LOOP - 8) for (let i = 0; i < 3; i++) {
    const age = mod(k - LANDS - i * 13, 39) / 39, [c, w] = spot([(i - 1) * (half + .2) + (X(k) > 0 && k >= TURN ? .3 * age : 0), 0, mix(.4 + .3 * i, top + .3, age)]);
    if (age < .75) dots.push(...glint(c, w, age > .25 && age < .55 ? 1 : 0, ORANGE, age < .5 ? WHITE : PALE));
  }
  // The sigh: a small soft puff, drifting off.
  const sigh = k - SIGH - 4;
  if (sigh >= 0 && sigh < 18) {
    const [c, w] = spot([-half - .2 - sigh * .025, 0, eyes - .35 - sigh * .012]);
    for (const [a, b] of sigh < 6 ? [[0, 0], [1, 0]] : [[0, 0], [1, 0], [-1, 0], [0, 1], [-3, -1], [-4, -1]]) dots.push(px(c + a, w + b, sigh < 12 ? "#ffffff" : "#e6e3e3"), px(c + a, w + b - 1, "#ac98c4"));
  }
  return dots;
};

function pose(_seat: number, k: number): Pose {
  const x = X(k), base: Pose = { dx: x, hold: worn(k) };
  const walking = (k >= GO && k < THERE) || (k >= TURN + 4 && k < HOME);
  let face: Face = 3, eyes: Eyes = "open";
  if (walking) face = k < TURN ? 1 : 3;
  else if (k < GO || k >= HOME) face = 3;
  else if (k >= FOLD - 6 && k < TURN) face = 0;
  const p: Pose = { ...base, face, step: walking ? Math.floor(k / 4) % 4 : undefined };

  if (k >= THERE && k < FOLD - 6) {
    // Gazing up at it: rising a little, stars in their eyes.
    p.hop = .14 * (ease(k, THERE + 4, THERE + 12) - ease(k, FOLD - 14, FOLD - 6));
    if (k === 44 || k === 45) eyes = "shut";
  }
  if (k >= FOLD - 6 && k < LOOK + 8) {
    // Hands to be folded: from the shoulders, drawn by `worn`.
    p.arms = [[-1, 0, 0, 0], [1, 0, 0, 0]];
  }
  // The first wish, and the harder one: up on tiptoe, trembling.
  const first = ease(k, SHUT, SHUT + 24) - ease(k, PEEP - 4, PEEP + 2), second = ease(k, AGAIN, AGAIN + 18) - ease(k, PEEP2 - 8, PEEP2);
  const up = .18 * first + .3 * second;
  if (up > 0) p.hop = up;
  const tremble = (k >= SHUT + 14 && k < PEEP - 4) || (k >= AGAIN + 10 && k < FALL + 14);
  if (tremble && Math.floor(k / 2) % 2) p.dx = x + .1;
  if ((k >= SHUT && k < PEEP) || (k >= AGAIN && k < PEEP2)) eyes = "tight";
  // One eye, a crack.
  if ((k >= PEEP && k < AGAIN - 2) || (k >= PEEP2 && k < LOOK)) eyes = "peep";
  if (k >= AGAIN - 2 && k < AGAIN) eyes = "tight";
  if (k >= SIGH && k < TURN) {
    // A breath in, and all of it out again.
    const sag = ease(k, SIGH + 4, SIGH + 10) - ease(k, TURN - 6, TURN);
    p.hop = k < SIGH + 4 ? .14 : -.14 * sag;
    p.arms = [[-1, .08, .04, -.38], [1, .08, .04, -.38]];
    if (sag > .4) eyes = "shut";
  }
  if (k === 2 || k === LOOP - 5 || k === LOOP - 4) eyes = "shut";
  return eyed(p, eyes);
}

export default {
  loop: LOOP,
  when: [],
  seats: [{ x: 0, y: 0, face: 3 }],
  least: 1,
  pose,
  stand: [{ x: 0, y: -.3, draw: sky }],
} satisfies Act;
