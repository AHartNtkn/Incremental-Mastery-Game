// The little worm of lowest.2, the pencil tower: one curly pencil shaving, lightwood with a red scalloped edge like the
// slides it lives on. It peeks out of the right-hand hatch; being looked at, it rolls itself into a coil. Once a loop it
// rides the whole slide as that coil, going boing at every bend, rests on the mat, slips over its front edge out of sight,
// and by and by its eyes are in the dark of the hatch again.
//
// It is placed pixel by pixel. `curlUp` draws it in any pose from a `stand` piece at its building.json's place
// ([3.05, 1.7, 6.79]): x: X, y: (k) => curlDepth(pose). The slide's curve is slide-right.py's, the hatch building.py's.
import type { Dot, Solids } from "../../../../../src/life/draw";
import type { Act } from "../../../../../src/life/figure";
import { mod, span, swing } from "../../../../../src/life/motion";
import { C45, px } from "../../../../../src/life/pixels";

export type CurlPose = {
  /** How far down the slide, 0 (by the hatch) to 1 (on the mat); left out, it is at the hatch. */ ride?: number;
  /** At the hatch: -1 all gone inside, 0 its eyes and brow over the sill's dark, 1 head out, on the landing. */ out?: number;
  /** 0 a worm, its curls trailing, to 1 wound up into one round coil. */ coil?: number;
  /** The coil or head squashed flat (-1 .. 0) or drawn tall (0 .. 1). */ boing?: number;
  /** Turns of its curl: the coil's spiral rolls, the worm's ringlets ripple. Any number; 1 is once round. */ turn?: number;
  /** Where the pupils look: right and up, each -1, 0 or 1. */ look?: [number, number];
  blink?: boolean;
  /** Eyes shut in two happy arches. */ glad?: boolean;
  /** Moved so far, in pixels, right and up. */ dx?: number; dy?: number;
  /** Nothing is seen below this many pixels under where it rests (it slips behind an edge). */ cut?: number;
};

const EDGE = "#4e2c2f", BODY = "#e4bd83", LIT = "#faf3e0", LINE = "#8b5846", RED = "#c34a48", ROSE = "#e16052";
const WHITE = "#faf3e0", PUPIL = "#230820";
const AT = [3.05, 1.7, 6.79];
/** The stand piece's x, from the creature's place: a whole column, the hatch's middle. */
export const X = -.05;
const HOME_COL = 30, HOME_ROW = 60, PER_ROW = 1 / (10 * C45);
/** The middle of the right slide's ribbon, f of the way down (slide-right.py). */
const slide = (f: number): [number, number, number] => [3.74 - .4 * Math.cos(3 * Math.PI * f), 1.6 - 3 * f, .14 + 6.65 * Math.max(0, 1 - f) ** 1.2];
/** The piece is sorted 3 units nearer us than where it is, which also keeps the whole slide inside its picture. */
const lift = (pose: CurlPose) => Math.round(((pose.ride === undefined ? 1.6 : slide(pose.ride)[1]) - AT[1] - 3) / PER_ROW);
export const curlDepth = (pose: CurlPose) => lift(pose) * PER_ROW;

/** Only its two eyes, in the dark of the doorway, rising over the sill (out -1 to 0, a little higher to .2). */
function inside({ out = 0, look = [0, 0], blink }: CurlPose): Dot[] {
  const n = lift({ out }), dots: Dot[] = [], base = Math.round(64 + out * 4 + Math.max(0, out) * 2);
  const put = (c: number, r: number, colour: string) => { if (r >= 63) dots.push(px(c - HOME_COL, r - HOME_ROW - n, colour)); };
  for (const c0 of [HOME_COL - 3, HOME_COL + 1]) {
    if (blink) { for (let i = 0; i < 3; i++) put(c0 + i, base + 1, "#8d7165"); continue; }
    for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) put(c0 + i, base + j, WHITE);
    const a = c0 + Math.max(0, look[0]), b = base + Math.max(0, look[1] + (look[1] ? 0 : 1));
    for (const i of [0, 1]) for (const j of [0, 1]) put(a + i, b + j, PUPIL);
  }
  return dots;
}

export function curlUp(_s: Solids, pose: CurlPose = {}): Dot[] {
  const { out = 1, coil = 0, boing = 0, turn = 0, look = [0, 0], dx = 0, dy = 0, ride } = pose;
  if (ride === undefined && out <= -1) return [];
  if (ride === undefined && out <= .2) return inside(pose);
  // Where it rests, in the building's own pixels: the middle of its foot.
  let col: number, row: number;
  if (ride !== undefined) {
    const [x, y, z] = slide(ride);
    col = Math.floor(x * 10); row = Math.floor((y + z) * C45 * 10);
  } else {
    // In the hatch it sits in the doorway; coming out, it moves down on to the landing.
    const o = Math.max(0, out);
    col = HOME_COL; row = Math.round(58 + 4 * (1 - o) * (1 - coil));
  }
  col += Math.round(dx); row += Math.round(dy);
  const cells = new Map<string, [number, number, string]>();
  const put = (c: number, r: number, colour: string) => cells.set(`${c},${r}`, [c, r, colour]);
  /** A round or oval part about (cx, cy), `paint` choosing each pixel's colour, with a dark line about it. */
  const oval = (cx: number, cy: number, a: number, b: number, paint: (u: number, v: number, d: number) => string) => {
    const inside = (c: number, r: number) => ((c + .5 - cx) / a) ** 2 + ((r + .5 - cy) / b) ** 2 <= 1;
    for (let c = Math.floor(cx - a) - 1; c <= cx + a + 1; c++) for (let r = Math.floor(cy - b) - 1; r <= cy + b + 1; r++) {
      if (inside(c, r)) {
        const u = (c + .5 - cx) / a, v = (r + .5 - cy) / b;
        put(c, r, paint(u, v, Math.hypot(u, v)));
      } else if (inside(c - 1, r) || inside(c + 1, r) || inside(c, r - 1) || inside(c, r + 1)) put(c, r, EDGE);
    }
  };
  // The scallops of its painted edge: red all round the rim, deeper every other bit, and rolling with the curl.
  const scallop = (angle: number) => (Math.cos((angle - turn * 2 * Math.PI) * 7) > 0 ? .74 : .92);

  const cx = col + .5;
  let eyeCol = col, eyeRow: number;
  const wound = Math.max(0, (coil - .5) * 2), gathered = Math.min(1, coil * 2);
  if (coil < .5) {
    // The worm: ringlets trailing back and to the left, each rippling after the one before, then the head.
    // (They come out of the hatch after the head, and are gone inside the coil before it is half wound.)
    const tail = gathered > .4 ? 0 : ride !== undefined ? 3 : Math.max(0, Math.min(3, Math.round((out - .4) * 6)));
    for (let i = tail; i >= 1; i--) {
      const along = i * 3.6 * (1 - gathered), wave = Math.sin(2 * Math.PI * (turn * 2 - i * .3));
      const x = cx - along - (i ? 1 : 0), y = row + 2.6 + Math.round(wave * 1.3 * (1 - gathered)) - (i === 3 ? .5 : 0);
      const r = i === 3 ? 2.2 : 2.7;
      oval(x, y, r, r, (u, v, d) => (d < .34 ? LINE : v > .5 ? (Math.cos(u * 7 + turn * 4 * Math.PI) > 0 ? RED : ROSE) : v < -.4 ? BODY : u < 0 ? LIT : BODY));
    }
    const a = 3.6 * (1 - .22 * boing), b = 3.3 * (1 + .3 * boing);
    oval(cx, row + b, a, b, (u, v, d) => (d > .7 && (v < -.2 || u < -.6) ? (Math.cos(Math.atan2(v, u) * 7 - turn * 4 * Math.PI) > 0 ? RED : ROSE) : u < -.1 && v > -.1 ? LIT : BODY));
    eyeRow = Math.round(row + 2 * b - 3);
  } else {
    const R = 3.8 + 1.7 * wound, a = R * (1 - .28 * boing), b = R * (1 + .3 * boing);
    oval(cx, row + b, a, b, (u, v, d) => {
      const angle = Math.atan2(v, u);
      if (d > scallop(angle)) return Math.cos((angle - turn * 2 * Math.PI) * 7) > 0 ? RED : ROSE;
      // The spiral of the curl, winding in to the middle.
      const wind = mod(d * 1.7 - angle / (2 * Math.PI) + turn, 1);
      return wind < .3 ? LINE : wind > .65 ? LIT : BODY;
    });
    // The shaving's loose end, flicking.
    const flick = Math.round(Math.sin(turn * 4 * Math.PI));
    for (const [i, j] of [[0, 1], [1, 1], [2, 2]]) {
      const c = Math.floor(cx - a) - i, r = row + j + (i === 2 ? flick : 0);
      put(c, r, i === 2 ? RED : BODY);
      for (const [p, q] of [[c - 1, r], [c, r + 1], [c, r - 1]]) if (!cells.has(`${p},${q}`)) put(p, q, EDGE);
    }
    eyeRow = Math.round(row + 2 * b - 2);
  }
  // Two eyes standing up out of its brow.
  for (const side of [-1, 1]) {
    const c0 = side < 0 ? eyeCol - 3 : eyeCol + 1, happy = pose.glad, shut = pose.blink || happy;
    for (let i = -1; i <= 3; i++) for (let j = -1; j <= 3; j++) {
      const rim = i === -1 || i === 3 || j === -1 || j === 3, corner = (i === -1 || i === 3) && (j === -1 || j === 3);
      if (corner || (side < 0 ? i === 3 : i === -1)) continue;
      if (rim) put(c0 + i, eyeRow + j, EDGE);
    }
    for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) put(c0 + i, eyeRow + j, shut ? BODY : WHITE);
    if (happy) { put(c0, eyeRow, PUPIL); put(c0 + 1, eyeRow + 1, PUPIL); put(c0 + 2, eyeRow, PUPIL); }
    else if (shut) for (let i = 0; i < 3; i++) put(c0 + i, eyeRow + 1, PUPIL);
    else for (const i of [0, 1]) for (const j of [0, 1]) put(c0 + Math.max(0, look[0]) + i, eyeRow + Math.max(0, look[1] + (look[1] ? 0 : 1)) + j, PUPIL);
  }

  const n = lift(pose), dots: Dot[] = [];
  for (const [c, r, colour] of cells.values()) {
    // Inside the hatch, its roof, its frame and its sill hide what the dark doorway doesn't show.
    if (ride === undefined && out < .6 && coil < .5 && (r > 68 || c < 27 || c > 33 || r < 63 - Math.round((out - .2) * 10))) continue;
    if (pose.cut !== undefined && r < row - Math.round(dy) - pose.cut) continue;
    dots.push(px(c - HOME_COL, r - HOME_ROW - n, colour));
  }
  return dots;
}

const LOOP = 384;
/** How far its curl has turned when it sets off, so that the ride and the mat carry on from there. */
const SET_OFF = 212 / 96;
const ease = (k: number, a: number, b: number) => swing(span(k, a, b));
/** Up between a and b, held, and down again between c and d. */
const bump = (k: number, a: number, b: number, c: number, d: number) => ease(k, a, b) - ease(k, c, d);
const within = (k: number, a: number, b: number) => k >= a && k < b;

// The ride: three slides, each gathering speed into a bend, where it goes boing. [leaves, arrives, from, to]
const RUNS: [number, number, number, number][] = [[226, 244, 0, 1 / 3], [258, 276, 1 / 3, 2 / 3], [290, 308, 2 / 3, 1]];
/** A boing, t frames after landing on a bend: flat, then sprung up in the air, down, and a little settle. */
function spring(t: number): { boing: number; dy: number } {
  if (t < 0 || t >= 14) return { boing: 0, dy: 0 };
  const boing = [-.6, -1, -.8, .3, 1, .9, .6, .3, 0, -.5, -.6, -.3, 0, 0][t];
  return { boing, dy: [0, 0, 0, 1, 3, 5, 5, 3, 1, 0, 0, 0, 0, 0][t] };
}

/** Its own life: what it is doing at frame k. */
function own(k: number): CurlPose {
  const blink = [30, 31, 62, 63, 164, 165, 196, 197, 332, 333, 381, 382].includes(k);
  // The ride down.
  if (within(k, 212, 322)) {
    let f = 0, turn = 0;
    for (const [a, b, from, to] of RUNS) {
      const t = Math.min(1, Math.max(0, span(k, a, b)));
      if (k >= a) f = from + (to - from) * (t * t * .6 + t * .4);
      turn += 1.5 * t;
    }
    const jump = spring(k - 244).dy || spring(k - 244).boing ? spring(k - 244) : spring(k - 276).dy || spring(k - 276).boing ? spring(k - 276) : spring(k - 308);
    // Winding up, on the landing, before it lets go.
    const wind = bump(k, 214, 222, 224, 228);
    return {
      ride: f, coil: ease(k, 212, 222), turn: SET_OFF + turn - .35 * wind, dx: -3 * (1 - ease(k, 212, 224)), boing: jump.boing - .7 * wind, dy: jump.dy,
      glad: within(k, 246, 256) || within(k, 278, 288), look: within(k, 224, 320) ? [1, -1] : [1, 0], blink,
    };
  }
  // On the mat: it uncurls, very pleased, then creeps to the front edge and over it.
  if (within(k, 322, 366)) {
    const creep = ease(k, 344, 354), over = ease(k, 353, 366);
    return {
      ride: 1, coil: 1 - ease(k, 322, 332), turn: SET_OFF + 4.5 + .5 * ease(k, 342, 358), glad: within(k, 334, 344), blink,
      look: within(k, 345, 366) ? [-1, -1] : [0, 0], dy: -Math.round(3 * creep + 12 * over), cut: 4,
    };
  }
  // Out of sight, on the way back up inside the tower.
  if (within(k, 366, 372)) return { out: -1 };
  // At the hatch. Its eyes come up in the dark, it looks about, and leans out.
  const t = k >= 372 ? k - LOOP : k;
  // Seen! It winds itself up tight, peeps, and unwinds again.
  const shy = bump(k, 84, 92, 130, 144), duck = ease(k, 150, 162) - ease(k, 184, 196);
  return {
    out: t < 0 ? -1 + ease(t, -12, -2) : ease(k, 36, 52) - ease(k, 150, 162) + ease(k, 184, 198),
    coil: shy,
    boing: within(k, 92, 106) ? spring(k - 92).boing * .7 : within(k, 200, 212) ? .5 * Math.sin((k - 200) / 12 * 2 * Math.PI) : 0,
    turn: k / 96 + .5 * ease(k, 84, 92) - .5 * ease(k, 130, 144),
    look: within(k, 10, 24) ? [-1, 0] : within(k, 24, 38) ? [1, 0] : within(k, 70, 96) ? [0, -1] : within(k, 114, 122) ? [-1, 0]
      : within(k, 122, 130) ? [1, 0] : within(k, 168, 182) ? [-1, -1] : within(k, 200, 212) ? [1, -1] : [0, 0],
    blink: blink || (duck > .9 && within(k, 172, 176)) || within(k, 100, 112),
  };
}

export default {
  loop: LOOP,
  when: [],
  seats: [],
  least: 0,
  pose: () => ({}),
  stand: [{ x: X, y: (k: number) => curlDepth(own(mod(k, LOOP))), draw: (s, k) => curlUp(s, own(mod(k, LOOP))) }],
} satisfies Act;
