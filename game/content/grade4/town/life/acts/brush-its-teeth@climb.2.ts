// Brushing the crocodile's teeth (buildings/climb.2). One stands in the mouth, behind the lower teeth, with a toothbrush as
// long as a broom; a friend on the ground holds up a tube of toothpaste and squirts a stripe up onto the bristles. Tooth
// after tooth gets foam and a shine. Then the bubbles drift up its nose: nostril and eyes twitch, both people freeze for a
// long moment... and it passes. The scrubber bows, and the last bubble settles on the nose and pops.
//
// The tooth bird is drawn here too (`instead`): it keeps to the right-hand teeth while the left ones are brushed, watches with
// its head cocked, flutters up at the twitch, freezes with them, and settles again on a tooth that shines.
//
// Everything is placed by pixels of the building's canvas (280 by 136, its front's middle at 140, 108).
import type { Dot, Solids } from "../../../../../src/life/draw";
import type { Act, Arm, Body, Face, Pose } from "../../../../../src/life/figure";
import { bird, MIDDLE, TEETH as PERCHES, type BirdPose } from "./tooth-bird@climb.2";

const UP = 10 * Math.SQRT1_2;
/** building.json's `at`. */
const AT = [-1.8, 1.2, 2.72];
/** The friend's seat on the ground in front, at (-3.2, -1.3, 0) of the building, written as seen from seat 0's height. */
const FRIEND = { x: -1.4, y: -1.3 - AT[2] - AT[1] };
/** The scrubber stands this much nearer than seat 0, so that the lower teeth hide its feet. */
const NEAR = -.6;

const clamp = (v: number) => Math.max(0, Math.min(1, v));
const ease = (v: number) => { const x = clamp(v); return x * x * (3 - 2 * x); };
const between = (k: number, a: number, b: number) => k >= a && k < b;
type XY = [number, number];
const mix = (a: XY, b: XY, t: number): XY => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t];

/** A pixel of someone's own picture: across from their middle, and up from the row they stand on. */
const own = (x: number, up: number, colour: string): Dot => [(Math.round(x) + .5) / 10, 0, (Math.round(up) + .5) / UP, colour];

// ---- the story ----

/** When each tooth is scrubbed, left to right. */
const SCRUB: XY[] = [[48, 86], [106, 140], [178, 208]];
const SNEEZE = 226, PASSED = 298, BOW = 340;
/** How far right of seat 0 the scrubber is: frame, units. */
const WAY: XY[] = [[0, 0], [14, 0], [30, .4], [90, .4], [104, 1.35], [144, 1.35], [158, 2.3], [306, 2.3], [336, 0], [999, 0]];
function along(k: number): number {
  const n = WAY.findIndex(([at]) => at > k), [a, x0] = WAY[n - 1], [b, x1] = WAY[n];
  return x0 + (x1 - x0) * ease((k - a) / (b - a));
}
const walking = (k: number) => along(k) !== along(k + 1);
const scrubbing = (k: number) => SCRUB.some(([a, b]) => between(k, a, b));
/** The brush's to and fro, in pixels. */
const rub = (k: number) => (scrubbing(k) ? Math.round(2 * Math.sin((k / 9) * 2 * Math.PI)) : 0);
const frozen = (k: number) => between(k, SNEEZE + 8, PASSED);

// ---- the toothbrush ----

/** How far it is lowered to the teeth (1) rather than held upright like a broom (0). */
const lowered = (k: number) => ease((k - 14) / 14) * (1 - ease((k - 306) / 12));
/** The middle of the bristles' free edge, from the scrubber's feet. */
function bristles(k: number): XY {
  const lift = SCRUB.reduce((v, [a, b]) => v + 3 * ease((k - b) / 6) * (1 - ease((k - b - 14) / 8)), 0);
  const still = frozen(k) || between(k, SNEEZE, SNEEZE + 8) ? 4 : 0;
  return [-16 + rub(k), 4 + Math.max(lift, still * (1 - ease((k - PASSED) / 8)))];
}

const HANDLE = "#5b86c2", SHINE = "#7bb4e0", EDGE = "#171976", HAIR = "#faf3e0", PART = "#b0d3db";

/** The brush from the hand: lying, its head out on the teeth, or standing, its head high over the hand. */
function brush(k: number, hand: XY): Dot[] {
  const t = lowered(k), cells = new Map<string, [number, number, string]>();
  const put = (x: number, y: number, c: string) => cells.set(`${Math.round(x)},${Math.round(y)}`, [Math.round(x), Math.round(y), c]);
  const [bx, by] = bristles(k), upright: XY = [hand[0] - 2, Math.min(34, hand[1] + 17)];
  // The head is a bar 9 long: flat, hairs down; or upright, hairs to the left.
  const mid = mix(upright, [bx, by + 3], t), flat = t > .5;
  const neck: XY = flat ? [mid[0] + 4, mid[1] + 1] : [mid[0] + 1, mid[1] - 4];
  const d: XY = [hand[0] - neck[0], hand[1] - neck[1]], l = Math.hypot(...d) || 1;
  const butt: XY = [hand[0] + (d[0] / l) * 6, Math.max(flat ? 4 : 0, hand[1] + (d[1] / l) * (flat ? 6 : 8))];
  {
    const [a, b] = [neck, butt];
    const n = Math.ceil(Math.hypot(b[0] - a[0], b[1] - a[1])) * 2;
    for (let i = 0; i <= n; i++) {
      const [x, y] = mix(a, b, i / n);
      put(x, y - 1, EDGE); put(x, y, HANDLE); put(x, y + 1, SHINE);
    }
  }
  for (let i = -4; i <= 4; i++) {
    if (flat) {
      put(mid[0] + i, mid[1] + 2, SHINE); put(mid[0] + i, mid[1] + 1, HANDLE);
      for (const j of [0, -1, -2, -3]) put(mid[0] + i, mid[1] + j, i % 2 ? PART : HAIR);
    } else {
      put(mid[0] + 2, mid[1] + i, HANDLE); put(mid[0] + 1, mid[1] + i, SHINE);
      for (const j of [0, -1, -2, -3]) put(mid[0] + j, mid[1] + i, i % 2 ? PART : HAIR);
    }
  }
  // A dark line about it, to read against the red mouth and the green snout.
  const rim: Dot[] = [];
  for (const [x, y] of cells.values()) for (const [a, b] of [[x - 1, y], [x + 1, y], [x, y - 1], [x, y + 1]]) if (!cells.has(`${a},${b}`) && b >= 0) rim.push(own(a, b, "#233461"));
  return [...rim, ...[...cells.values()].map(([x, y, c]) => own(x, y, c))];
}

/** A start, as the tickle gets bad: a "!" beside the head, then a drop of sweat for as long as they hold their breath. */
function alarm(k: number, p: Body, x: number): Dot[] {
  if (!between(k, SNEEZE + 8, PASSED)) return [];
  const y = Math.round((p.eyeline ?? 1.3) * UP) + 3;
  if (k < SNEEZE + 32) return [0, 2, 3, 4, 5].flatMap((b) => [own(x, y + b, "#ffeea2"), own(x + 1, y + b, "#f9cc69"), own(x + 2, y + b, "#3a2532")]);
  const low = y - Math.min(3, Math.floor((k - SNEEZE - 32) / 14));
  return [[0, 3], [0, 2], [-1, 1], [0, 1], [1, 1], [-1, 0], [0, 0], [1, 0], [0, -1]].map(([a, b]) => own(x + a, low + b, b < 1 && a < 1 ? "#faf3e0" : "#7bb4e0"));
}

/** How high the scrubber's eyes are at least, from the floor of the mouth. */
const EYES = 1.6;
function scrubber(k: number): Pose {
  const walk = walking(k), still = frozen(k), bowing = between(k, BOW + 4, BOW + 30);
  const dip = ease((k - BOW - 4) / 9) * (1 - ease((k - BOW - 21) / 9));
  const down = lowered(k) > .5;
  let face: Face = down ? 3 : 0;
  if (still || between(k, SNEEZE, PASSED + 14)) face = 0;
  const arms: Arm[] = !down ? [[-1, .2, .15, .1], bowing ? [1, .45, .1, .1 - .25 * dip] : [1, .12, .2, -.1]]
    : face === 3 ? [[1, .05, .36, -.05], [-1, 0, .36, .1]]
      : [[-1, .34, .18, -.05], [1, .1, .25, -.1]];
  return {
    face, arms,
    dx: along(k), dy: NEAR,
    sunk: .1 + .25 * dip,
    step: walk ? Math.floor(k / 4) % 4 : undefined,
    lean: walk ? 0 : scrubbing(k) ? -.04 - .025 * rub(k) : still ? 0 : -.06 * Math.sin(Math.PI * clamp((k - PASSED) / 20)) + .08 * dip * Math.sin(Math.PI * dip / 2),
    blink: dip > .75 || [6, 7, 96, 97, PASSED + 2, PASSED + 3, PASSED + 4, PASSED + 5, 378, 379].includes(k),
    look: still ? [-1, 1] : undefined,
    hold(_s: Solids, p: Body, hands) {
      // The brush is in the hand on the left of the picture.
      // The short ones stand on their toes, so that their eyes clear the teeth.
      const hop = Math.max(0, EYES - (p.eyeline ?? EYES)), high = Math.round(hop * UP);
      p.pose.hop = hop;
      const at = hands[0], hand: XY = [at[0] * 10 - .5, (at[1] + at[2]) * UP - .5 + high];
      // (What is returned is lifted with them, so the brush is drawn that much lower, to stay on the teeth.)
      return [...brush(k, hand).map(([x, y, z, c]): Dot => [x, y, z - hop, c]), ...alarm(k, p, 8)];
    },
  };
}

// ---- the friend and the toothpaste ----

/** When the paste is squeezed, and which tooth the brush is over then. */
const SQUIRT: [number, number][] = [[30, .4], [160, 2.3]];
const FLIGHT = 16;

/** A tube from the hand at its crimped end up to its cap, leaning right; squeezed, it is pinched in the middle. */
function tube(hand: XY, pinched: boolean): Dot[] {
  const dots: Dot[] = [], LONG = 12;
  for (let j = 0; j <= LONG; j++) {
    const x = Math.round(hand[0] + (j * 3) / LONG), y = hand[1] - 1 + j;
    const half = j === 0 ? 3 : j > LONG - 3 ? 1 : pinched && j > 2 && j < 6 ? 2 : 3;
    for (let i = -half - 1; i <= half + 1; i++) {
      const c = Math.abs(i) > half ? "#3a2532" : j === 0 ? "#8b7cac" : j > LONG - 3 ? (i < 0 ? "#e16052" : "#9e3443")
        : j >= 4 && j <= 6 ? (i < 0 ? "#54a89f" : "#368e90") : i === half ? "#b4abc2" : i > 0 ? "#e6e3e3" : "#faf3e0";
      dots.push(own(x + i, y, c));
    }
  }
  for (const i of [-3, -2, -1, 0, 1, 2, 3]) dots.push(own(hand[0] + i, hand[1] - 2, "#3a2532"));
  for (const i of [-1, 0, 1]) dots.push(own(hand[0] + 3 + i, hand[1] + LONG, "#3a2532"));
  return dots;
}

/** The stripe flying from the cap to the bristles. */
function stripe(k: number, from: XY): Dot[] {
  const dots: Dot[] = [];
  for (const [start, x] of SQUIRT) {
    if (!between(k, start, start + FLIGHT)) continue;
    // The bristles, seen from the friend's feet.
    const to: XY = [(AT[0] + x - (AT[0] + FRIEND.x)) * 10 - 16, 36];
    const over: XY = [from[0] + (to[0] - from[0]) * .2, 37];
    const t = (k - start) / FLIGHT, head = clamp(t * 1.5), tail = clamp(t * 1.5 - .55);
    for (let i = 0; i <= 40; i++) {
      const s = tail + ((head - tail) * i) / 40, [px, py] = mix(mix(from, over, s), mix(over, to, s), s);
      dots.push(own(px, py - 1, "#368e90"), own(px, py, "#faf3e0"), own(px + 1, py, "#faf3e0"), own(px + 1, py - 1, "#54a89f"));
    }
  }
  return dots;
}

function friend(k: number): Pose {
  const squeeze = SQUIRT.some(([a]) => between(k, a - 4, a + 12)), still = frozen(k);
  const raised = Math.max(...SQUIRT.map(([a]) => ease((k - a + 14) / 12) * (1 - ease((k - a - 20) / 12))), ease((k - 144) / 12) * (1 - ease((k - 312) / 16)));
  const cheer = between(k, BOW + 24, BOW + 40);
  return {
    face: 0,
    arms: [cheer ? [-1, .3, .05, .32 + .08 * Math.sin((k / 8) * 2 * Math.PI)] : [-1, .1, .25, -.05], [1, .48, .05, -.05 + .3 * raised]],
    lean: still ? 0 : squeeze ? .05 : .02 * Math.sin((k / 96) * 2 * Math.PI),
    blink: [20, 21, 80, 81, 130, 131, PASSED + 8, PASSED + 9, PASSED + 10, 366, 367].includes(k),
    look: still ? [0, 1] : between(k, 24, SNEEZE) || between(k, BOW, 370) ? [1, 1] : undefined,
    hold(_s: Solids, p: Body, hands) {
      const at = hands[1], hand: XY = [Math.max(9, Math.round(at[0] * 10 - .5) + 3), Math.round((at[1] + at[2]) * UP - .5)];
      return [...tube(hand, squeeze), ...stripe(k, [hand[0] + 3, hand[1] + 12]), ...alarm(k, p, -8)];
    },
  };
}

// ---- pictures placed on the building ----

/** A stand whose picture's pixels are given as the building's own, sorted at `y` from seat 0. */
function placed(y: number, x: number, draw: (k: number, put: (X: number, Y: number, colour: string) => void) => void, needs?: string) {
  const ox = Math.round(140 + (AT[0] + x) * 10), oy = Math.round(108 - (AT[1] + y + AT[2]) * UP);
  return {
    x, y, needs,
    draw(_s: Solids, k: number): Dot[] {
      const dots: Dot[] = [];
      draw(k, (X, Y, colour) => dots.push([(Math.round(X) - ox + .5) / 10, 0, (oy - Math.round(Y) - .5) / UP, colour]));
      return dots;
    },
  };
}
type Put = (X: number, Y: number, colour: string) => void;

/** The three lower teeth left of the tongue, copied pixel for pixel from bottom-teeth.png, from (106, 80). */
const TEETH = [
  ".............A...............",
  "...AB........A........AC.....",
  "...AA.......ADC......EAA.....",
  "..AFDBE....AFDGB.HE..AFDB....",
  ".AFFDGIE...FFDDIEEHHFFFDGIE..",
  "IDFFDGIJ..FFFDDGI..EFFFDGIK..",
  "AFFDDDGI..FFFDDGI..DFFDDDGI..",
  "FFFDDDGG.DFFFDDGGILDFFDDDGIL.",
  "FFFDDDGI..FFFDDDGLLFFFDDDGGL.",
  ".FFDDDG....FFDDD....FFDDDG...",
];
const TOOTH: Record<string, string> = { A: "#8b7cac", B: "#5e448b", C: "#745f99", D: "#e6e3e3", E: "#9e3443", F: "#faf3e0", G: "#c8c1c8", H: "#c34a48", I: "#b4abc2", J: "#7c2938", K: "#6f0f32", L: "#54924f" };
function teeth(_k: number, put: Put) {
  TEETH.forEach((row, j) => [...row].forEach((c, i) => c !== "." && put(106 + i, 80 + j, TOOTH[c])));
}

/** How far into the tickle: 0 none, 1, 2, then 3 the worst of it. */
const tickle = (k: number) => (k < SNEEZE - 6 || k >= PASSED - 6 ? 0 : k < SNEEZE + 10 ? 1 : k < SNEEZE + 30 ? 2 : 3);

/** Its nostril, at (108..111, 54..57) in building.png, flaring and twitching. */
function nostril(k: number, put: Put) {
  const n = tickle(k);
  if (!n) return;
  const on = Math.floor(k / (n === 3 ? 4 : 6)) % 2, rx = 2 + (on ? n * .5 : n * .15), ry = 1.6 + (on ? n * .3 : n * .1);
  for (let y = 51; y <= 59; y++) for (let x = 105; x <= 115; x++) {
    const d = ((x - 109.8) / rx) ** 2 + ((y - 55.3 + on) / ry) ** 2;
    if (d <= 1) put(x, y, y < 55 - on ? "#4c3d48" : "#0d021e");
    else if (d <= 2 && n > 1) put(x, y, y < 55 - on ? "#98ca6c" : "#2d514a");
  }
  // the little shakes of the snout
  if (on && n > 1) for (const [x, y] of [[101, 50], [100, 49], [101, 57], [100, 57], [99, 57], [103, 63], [102, 64]]) if (n > 2 || y === 57) put(x, y, "#2d514a");
}

/** The whites of its eyes in building.png, a row each from 61: first and last column of the left one; the right is 15 on. */
const WHITES: XY[] = [[151, 158], [150, 158], [149, 158], [149, 158], [150, 157], [150, 155]];
/** Its eyes, drawn over themselves: the pupils gone to its nose, a lid jumping up from below, first one eye then both. */
function eyes(k: number, put: Put) {
  const n = tickle(k), popped = between(k, POP, POP + 8);
  if (!n && !popped) return;
  const beat = Math.floor(k / 5) % 4;
  for (const side of [0, 1]) {
    const lid = popped ? 4 : n === 1 ? (beat === side * 2 ? 2 : 0) : n === 2 ? (beat === side * 2 ? 3 : 1) : [3, 1, 2, 0][(beat + side * 2) % 4];
    WHITES.forEach(([a, b], j) => {
      for (let x = a; x <= b; x++) {
        const i = x - a, pupil = j < 3 && i >= 1 && i <= 3;
        let c = pupil ? (j === 0 ? "#4c3d48" : "#10142b") : j === 0 ? "#b4abc2" : x >= b - 1 ? "#c8c1c8" : "#faf3e0";
        if (j >= 6 - lid) c = j === 6 - lid ? "#2d514a" : "#629265";
        put(x + side * 15, 61 + j, c);
      }
    });
  }
}

/** A round soap bubble or bit of foam. */
function bubble(put: Put, x: number, y: number, r: number, clear = false) {
  const R = Math.ceil(r);
  for (let b = -R; b <= R; b++) for (let a = -R; a <= R; a++) {
    const d = Math.hypot(a, b);
    if (d > r + .3) continue;
    if (d > r - .8) put(x + a, y + b, b > 0 || a > 0 ? "#5596c4" : "#b0d3db");
    else if (!clear || (a < 0 && b < 0)) put(x + a, y + b, "#faf3e0");
    else if (a > 0 && b > 0) put(x + a, y + b, "#b0d3db");
  }
}

const POP = BOW + 24;
/** The teeth's tips. */
const TIPS: XY[] = [[110, 81], [120, 81], [129, 81]];
/** Foam, shine, the paste on the bristles and the bubbles. */
function suds(k: number, put: Put) {
  // Where the bristles are on the building.
  const [bx, by] = bristles(k), X = Math.round(140 + (AT[0] + along(k)) * 10) + bx, Y = Math.round(108 - (AT[1] + NEAR + AT[2]) * UP) - by - 1;
  // Paste on the bristles from when it lands until it is scrubbed to foam.
  if (between(k, 42, 58) || between(k, 172, 188)) for (let i = -4; i <= 3; i++) { put(X + i, Y, i % 3 ? "#faf3e0" : "#54a89f"); put(X + i, Y + 1, "#368e90"); }
  for (const [n, [a, b]] of SCRUB.entries()) {
    const [x, y] = TIPS[n];
    // Foam gathers while the tooth is scrubbed, and melts after.
    const much = ease((k - a - 4) / (b - a - 8)) * (1 - ease((k - b - 4) / 18));
    if (much > .05) [[-5, 2, 3], [5, 1, 3.4], [-1, 4, 2.6], [8, 5, 2.2], [-8, -2, 2]].forEach(([dx, dy, r], i) => { if (much * 5 > i) bubble(put, x + dx, y + dy, r * Math.min(1, .5 + much)); });
    // Then it shines: a star that opens and closes, twice.
    for (const [from, size] of [[b + 6, 4], [b + 24, 2]]) {
      if (!between(k, from, from + 18)) continue;
      const r = Math.round(size * Math.sin((Math.PI * (k - from)) / 18)), cx = x, cy = y + 3;
      for (let i = -r - 1; i <= r + 1; i++) { put(cx + i, cy + 1, "#d57c47"); put(cx + 1, cy + i, "#d57c47"); }
      for (let i = -r; i <= r; i++) { put(cx + i, cy, "#ffeea2"); put(cx, cy + i, "#ffeea2"); }
      for (const [i, j] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) if (r > 2) put(cx + i, cy + j, "#f9cc69");
      put(cx, cy, "#faf3e0");
    }
  }
  // Bubbles float up from the last tooth and in under its nose: that is what tickles.
  for (let i = 0; i < 5; i++) {
    const t = (k - 188 - i * 9) / 36;
    if (t <= 0 || t >= 1) continue;
    const [x, y] = mix([127 - i * 3, 76], [111 + (i % 3) - 1, 58], ease(t));
    bubble(put, x + 3 * Math.sin(t * 7 + i), y, 1.6 + (i % 2), true);
  }
  // The last one rises by itself, settles on the tip of its nose, sits, and pops.
  const from = 312, lands = BOW + 4;
  if (between(k, from, POP)) {
    const t = clamp((k - from) / (lands - from)), [x, y] = mix([120, 66], [110, 43], ease(t));
    const sat = k >= lands ? Math.sin((k - lands) / 3) * .35 : 0;
    bubble(put, x - 9 * Math.sin(Math.PI * t), y, 3.6 + sat, true);
  } else if (between(k, POP, POP + 7)) {
    const r = 4 + (k - POP);
    for (let a = 0; a < 8; a++) for (const d of [r, r + 1]) put(110 + Math.cos((a * Math.PI) / 4) * d, 43 + Math.sin((a * Math.PI) / 4) * d, d === r ? "#faf3e0" : "#5596c4");
  }
}

// ---- the tooth bird ----

/** Its hops and its flutter: [from, to, which tooth, which tooth, how high]. High enough to be seen, under its eyes. */
const FLIGHTS: [number, number, number, number, number][] = [[18, 30, 4, 3, 5], [SNEEZE - 4, SNEEZE + 12, 3, 3, 6], [340, 353, 3, 4, 5]];

function perch(k: number): BirdPose {
  let at = PERCHES[4];
  for (const [a, b, from, to, high] of FLIGHTS) {
    if (k < a) break;
    const t = clamp((k - a) / (b - a)), p = PERCHES[from], q = PERCHES[to];
    at = [Math.round(p[0] + (q[0] - p[0]) * ease(t)), Math.round(p[1] + (q[1] - p[1]) * ease(t) + high * Math.sin(Math.PI * t))];
  }
  if (FLIGHTS.some(([a, b]) => k > a && k < b)) return { at, face: -1, as: "fly", flap: Math.floor(k / 3) % 2 === 0 };
  const shut = [8, 74, 150, PASSED + 6, 376].some((a) => between(k, a, a + 3));
  // Stock still, beak up.
  if (between(k, SNEEZE + 12, PASSED + 6)) return { at, face: -1, as: "up" };
  // Its head cocked at the brush, and straight again now and then.
  if (between(k, 36, 86) || between(k, 100, 150) || between(k, 166, SNEEZE - 4)) return { at, face: -1, as: "cock", shut, tail: between(k, 130, 134) };
  if (between(k, 356, 374)) return { at, face: -1, as: "front", shut };
  return { at, face: -1, as: "stand", shut, tail: between(k, PASSED + 14, PASSED + 18) };
}

/** The bird, and the crumbs of its day, as its own file has them at frame 0: the left one is brushed away, and another lands. */
function toothBird(k: number, put: Put) {
  const X = Math.round(140 + (2.8 + MIDDLE) * 10), Y = Math.round(108 - (.35 + 3.55) * UP);
  const own = (c: number, r: number, colour: string) => put(X + c, Y - r - 1, colour);
  for (const tooth of [4, 1]) {
    if (tooth === 1 && between(k, 112, 366)) continue;
    const [c, r] = PERCHES[tooth];
    for (const [u, h, colour] of [[2, -3, "#c9822e"], [1, -4, "#8a4b1c"], [2, -4, "#a8641f"], [1, -3, "#c9822e"]] as const) own(c - u, r + h, colour);
  }
  // The tooth it is going back to shines.
  if (between(k, 324, 342)) {
    const n = Math.round(4 * Math.sin((Math.PI * (k - 324)) / 18)), x = 172, y = 83;
    for (let i = -n - 1; i <= n + 1; i++) { put(x + i, y + 1, "#d57c47"); put(x + 1, y + i, "#d57c47"); }
    for (let i = -n; i <= n; i++) { put(x + i, y, "#ffeea2"); put(x, y + i, "#ffeea2"); }
  }
  for (const [x, , z, colour] of bird(undefined as unknown as Solids, perch(k))) own(Math.round(x * 10 - .5), Math.round(z * UP - .5), colour);
}

export default {
  loop: 384,
  instead: "tooth-bird@climb.2",
  when: ["morning", "evening"],
  seats: [{ x: 0, y: 0, face: 0 }, { ...FRIEND, face: 0 }],
  least: 2,
  pose: (seat, k) => (seat === 0 ? scrubber(k) : friend(k)),
  stand: [
    placed(2.5, 3.2, eyes),
    placed(2.4, 0, nostril),
    placed(.45 - AT[1], 0, teeth, "bottom-teeth"),
    placed(.35 - AT[1], 0, toothBird, "bottom-teeth"),
    placed(NEAR - .35, 0, suds),
  ],
} satisfies Act;
