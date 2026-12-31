/** A small moment on the pencil tower's curly slide (buildings/lowest.2): a proper run-up off the mat and up the shaving,
 *  to a stop short of the first bend, where the legs spin in a little cloud and they get nowhere. A creep higher, a look
 *  round at us full of hope, one foot slips, and the long way down on their tummy, chin on hands, resigned. */
import type { Dot, Solids } from "../../../../../src/life/draw";
import type { Act, Body, Face, Pose } from "../../../../../src/life/figure";
import { span, swing } from "../../../../../src/life/motion";
import { C45, px } from "../../../../../src/life/pixels";

const LOOP = 252;
const mix = (a: number, b: number, t: number) => a + (b - a) * t;
const ease = (k: number, a: number, b: number) => swing(span(k, a, b));

// The frames at which things happen.
const TURN = 12, BACK = 18, READY = 40, RUN = 58, CARRY = 72, PEDAL = 84, CREEP = 130, HOPE = 146, SLIP = 166, FLOP = 174, SLIDE = 182, MAT = 222, RISE = 234, STAND = 244;

/** Where their feet are f of the way down the slide (slide-left.py), from the bottom, where seat 0 is: [right, up the
 *  picture] (y and z of the building's units added, as the camera adds them). */
const slide = (f: number): [number, number] => [-(3.74 - .4 * Math.cos(3 * Math.PI * f)) + 4.14, 1.6 - 3 * f + .14 + 6.65 * Math.pow(1 - f, 1.2) + 1.26];
/** How far down the slide the spinning is done, and how high the creeping gets. */
const SPIN = .8, TOP = .72;
/** Where the run-up starts, off the mat. */
const START = -1.7;

/** How far down the slide they are, from the run's arrival to the end. */
function along(k: number) {
  if (k < CARRY) return 1;
  if (k < PEDAL) return mix(1, SPIN, Math.sin(Math.PI / 2 * span(k, CARRY, PEDAL)));
  if (k < CREEP) return SPIN + .008 * Math.sin((k - PEDAL) * Math.PI / 8);
  if (k < HOPE) return mix(SPIN, TOP, ease(k, CREEP, HOPE));
  if (k < SLIP) return TOP;
  if (k < SLIDE) return mix(TOP, TOP + .025, ease(k, SLIP, SLIP + 5));
  return mix(TOP + .025, 1, ease(k, SLIDE, MAT));
}
function where(k: number): [number, number] {
  if (k < BACK) return [0, 0];
  if (k < READY) return [0, mix(0, START, span(k, BACK, READY))];
  if (k < RUN) return [0, START - .14 * ease(k, READY + 4, RUN - 4) * (1 - ease(k, RUN - 4, RUN))];
  if (k < CARRY) return [0, mix(START, 0, span(k, RUN, CARRY) ** 1.4)];
  return slide(along(k));
}

/** The height over the line of the eyes of one lying down, and how far they are sunk to do it (eleven pixels). */
const EYES = 1.35, DOWN = 11 / (10 * C45);
/** 0 on their feet to 1 flat on their tummy. */
const flat = (k: number) => ease(k, FLOP, SLIDE) - ease(k, RISE, STAND);

/** A pixel of a resident's own picture, c right and r up from where they stand, lifted as `hop` and `sunk` will move it. */
const own = (c: number, r: number, colour: string, hop: number, down: number): Dot => [(c + .5) / 10, -1, (r + .5 + down) / 10 / C45 + 1 - hop, colour];

const INK = "#230820", WHITE = "#faf3e0", PALE = "#b0d3db", GOLD = "#f9cc69";

/** Lying down: whatever the kind, its eyes come to the same height, with its chin in its hands and its heels in the air. */
function lying(k: number) {
  return (s: Solids, p: Body) => {
    const t = flat(k), eye = p.eyeline ?? 1.45, hop = DOWN + t * (EYES - eye);
    p.pose.hop = hop;
    if (t < .75) return [];
    const dots: Dot[] = [];
    // Heels in the air behind them, one and then the other, lazily.
    const beat = k < MAT ? Math.sin((k - SLIDE) * Math.PI / 14) : k < MAT + 6 ? 0 : -1;
    for (const q of [-1, 1]) {
      const up = Math.round(1.4 * q * beat);
      for (let i = 0; i <= 6; i++) s.ball("black", q * (.25 + .25 * i / 6), .5, (5.5 + (7 + up) * i / 6 + 11) / (10 * C45) - hop - .5, .07);
      for (const [c, r] of [[4, 0], [5, 0], [6, 0], [4, 1], [5, 1], [6, 1], [5, 2], [6, 2]]) dots.push(own(q < 0 ? -c - 1 : c, 13 + up + r, r === 2 ? "#9e3443" : INK, hop, 11));
    }
    // Chin in their hands: elbows wide on the floor, a forearm up from each, a round hand under each cheek.
    for (const q of [-1, 1]) for (const [c, r] of [[6, 0], [5, 0], [5, 1], [4, 1], [3, 2], [2, 2], [1, 2], [2, 3], [1, 3]]) dots.push(own(q < 0 ? -c - 1 : c, r, INK, hop, 11));
    return dots;
  };
}

/** Full of hope: two little glints by their eyes. */
function glint(k: number) {
  return (_s: Solids, p: Body) => {
    const eye = Math.round((p.eyeline ?? 1.45) * 10 * C45), dots: Dot[] = [];
    for (const [c, r, a] of [[-9, eye + 3, HOPE + 5], [8, eye + 5, HOPE + 10]]) {
      const t = k - a;
      if (t < 0 || t > 8) continue;
      dots.push(own(c, r, WHITE, 0, 0));
      if (t > 1 && t < 7) for (const [i, j] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) dots.push(own(c + i, r + j, GOLD, 0, 0));
    }
    return dots;
  };
}

function doing(k: number): Pose {
  const blink = [5, 6, 154, 155, 162, 246, 247].includes(k);
  const hang: Pose["arms"] = [[-1, .05, 0, -.32], [1, .05, 0, -.32]];
  const pump = (every: number): Pose["arms"] => { const a = Math.floor(k / every) % 2 ? .18 : -.18; return [[-1, .18, .12 + a, -.1 + a], [1, .18, .12 - a, -.1 - a]]; };
  if (k < TURN) return { face: 2, arms: hang, blink };
  if (k < BACK) return { face: 0, arms: hang };
  if (k < READY) return { face: 0, step: Math.floor((k - BACK) / 3) % 4, arms: hang };
  // Wound up: a lean back, a paw at the ground, arms swinging.
  if (k < READY + 4) return { face: 2, arms: hang };
  if (k < RUN) return { face: 2, step: k >= RUN - 4 ? 1 : Math.floor((k - READY) / 4) % 2 ? 1 : 0, arms: [[-1, .2, -.2, -.2], [1, .2, -.2, -.2]] };
  if (k < PEDAL) return { face: 2, step: Math.floor(k / 2) % 4, arms: pump(4) };
  if (k < CREEP) return { face: 2, step: k % 4 < 2 ? 1 : 3, arms: pump(4) };
  if (k < HOPE) return { face: 2, step: Math.floor(k / 3) % 4, arms: pump(6) };
  // Stopped. A look round at us: did it work? Hands clasped.
  if (k < HOPE + 3) return { face: 2, arms: hang };
  if (k < SLIP) return { face: 0, blink, hop: k >= HOPE + 6 && k < HOPE + 12 ? .14 : 0, arms: [[-1, -.14, .22, -.02], [1, -.14, .22, -.02]], hold: glint(k) };
  // One foot goes; arms round and round.
  if (k < FLOP) {
    const w = Math.sin((k - SLIP) * Math.PI / 4);
    return { face: 0, lean: k < SLIP + 2 ? .05 : -.13, arms: [[-1, .38, 0, .18 + .22 * w], [1, .38, 0, .18 - .22 * w]] };
  }
  return { face: 0 };
}

function pose(_seat: number, k: number): Pose {
  const [dx, dy] = where(k);
  if (k >= FLOP && k < STAND) {
    // On their tummy: a long sigh of a blink on the way and again on the mat.
    const blink = (k >= 196 && k < 201) || (k >= MAT + 3 && k < RISE - 1) || (k >= FLOP && k < FLOP + 3);
    return { face: 0 as Face, dx, dy, sunk: DOWN, blink, hold: lying(k) };
  }
  return { ...doing(k), dx, dy };
}

/** The near rim of the trough, as it is in slide-left.png: [row, first column, its letters]. */
const RIM: [number, number, string][] = [[88, 108, "af"], [89, 109, "kf"], [90, 109, "af"], [91, 110, "f"], [92, 110, "kf"], [93, 110, "lf"], [94, 111, "f"], [95, 111, "f"], [96, 111, "f"], [97, 111, "f"], [98, 111, "f"], [99, 111, "f"], [100, 110, "kf"], [101, 110, "kn"], [102, 109, "kf"], [103, 109, "kn"], [104, 108, "kkn"], [105, 108, "kn"], [106, 107, "kf"], [107, 107, "kn"], [108, 106, "kn"], [109, 105, "kkn"], [110, 105, "kn"], [111, 104, "kf"], [112, 104, "kn"], [113, 103, "kf"], [114, 103, "kk"]];
const RIM_INK: Record<string, string> = { a: "#d57c47", f: "#724f40", k: "#c39d63", l: "#a57c5f", n: "#3a2532" };
/** The rim's stand piece is this far nearer us than the seat, which puts its own (0, 0) at column 99, row 131. */
const NEAR = -2;
const rim = (_s: Solids, k: number): Dot[] =>
  // Only while they are on the slide: in front of it, off the mat, nothing of it may cover them.
  where(k)[1] < 0 ? [] : RIM.flatMap(([row, col, letters]) => [...letters].map((q, i) => px(col + i - 99, 130 - row, RIM_INK[q])));

/** Dust and the little cloud, about their feet. */
function dust(_s: Solids, k: number): Dot[] {
  const m: Dot[] = [], [dx, dy] = where(k);
  const rows = (up: number) => Math.round((up - NEAR) * 10 * C45);
  const col = Math.round(dx * 10), row = rows(dy);
  const dot = (c: number, r: number, colour: string) => m.push(px(col + c, row + r, colour));
  /** A round puff, pale beneath. */
  const puff = (c: number, r: number, size: number) => {
    for (let i = -size; i <= size; i++) for (let j = -size; j <= size; j++) if (i * i + j * j <= size * size + (size > 1 ? 1 : 0)) dot(c + i, r + j, j < 0 || i === size ? PALE : WHITE);
  };
  // Pawing the ground, then off: little kicks of dust left where they were made.
  for (const a of [READY + 8, READY + 16, RUN + 1, RUN + 5, RUN + 9]) {
    const t = (k - a) / 10;
    if (t >= 0 && t < 1) for (const q of [-1, 1]) puff(Math.round(q * (4 + 4 * t)), rows(where(a)[1]) - row + Math.round(3 * t), t < .5 ? 1 : 0);
  }
  // Legs going round and round in a cloud, thinning as they tire and creep.
  if (k >= PEDAL && k < HOPE) {
    const tired = k >= CREEP, speed = tired ? .5 : 1, turn = (k - PEDAL) * speed * Math.PI / 5;
    for (let i = 0; i < 6; i++) {
      if (tired && i % 2) continue;
      const a = turn * .5 + i * Math.PI / 3;
      puff(Math.round(6 * Math.cos(a)), Math.round(1 + 2.2 * Math.sin(a)), tired ? 1 : Math.sin(a) > .5 ? 1 : 2);
    }
    // The feet themselves, a wheel of them.
    for (let i = 0; i < 3; i++) {
      const a = -turn * 1.6 - i * 2 * Math.PI / 3, c = Math.round(3.5 * Math.cos(a)), r = Math.round(1 + 2 * Math.sin(a));
      for (const [p, q] of [[0, 0], [1, 0], [0, 1], [1, 1]]) dot(c + p - 1, r + q, INK);
    }
  }
  // The foot that slips: its leg shoots out sideways and down the slide.
  if (k >= SLIP + 1 && k < FLOP + 2) {
    const n = Math.min(7, (k - SLIP) * 2);
    for (let i = 0; i < n; i++) { dot(-2 - i, 3 - Math.round(i * .5), INK); dot(-2 - i, 2 - Math.round(i * .5), INK); }
    for (const [p, q] of [[0, 0], [1, 0], [0, 1], [0, 2]]) dot(-2 - n + p, 2 - Math.round(n * .5) + q, INK);
    for (let i = 0; i < 3; i++) dot(-4 - n - i, 3 - Math.round(n * .5) + i * 2, WHITE);
  }
  // Sliding: two soft streaks left behind, up the slope.
  if (k >= SLIDE + 6 && k < MAT - 6) for (const q of [-1, 1]) for (let h = 0; h < 7; h++) dot(q * 5 + Math.round(h * .4) + (q > 0 ? 1 : 0), 15 + h + (q > 0 ? 2 : 0), h < 4 ? WHITE : PALE);
  // Coming to rest on the mat: a soft puff to each side.
  const t = span(k, MAT - 3, MAT + 9);
  if (t > 0 && t < 1) for (const q of [-1, 1]) puff(Math.round(q * (8 + 3 * swing(t))), 1 + Math.round(2 * t), t < .6 ? 1 : 0);
  // A sigh.
  const sigh = span(k, MAT + 4, MAT + 12);
  if (sigh > 0 && sigh < 1) puff(-8 - Math.round(3 * swing(sigh)), 5 + Math.round(2 * sigh), sigh < .65 ? 1 : 0);
  return m;
}

export default {
  loop: LOOP,
  when: [],
  seats: [{ x: 0, y: 0, face: 2 }],
  least: 1,
  pose,
  stand: [{ x: 0, y: NEAR, draw: rim }, { x: 0, y: NEAR - .05, draw: dust }],
} satisfies Act;
