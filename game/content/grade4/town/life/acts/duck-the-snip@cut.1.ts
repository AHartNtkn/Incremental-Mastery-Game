/** A small moment under the ribbon shop's great scissors (buildings/cut.1). Somebody strolls along whistling, stops under
 *  the blades and looks slowly up: one glint, one creak. A gasp, both hands clapped on the top of their head, down into a
 *  crouch; one eye peeks up; nothing; and out they tiptoe, sideways, still crouched. Once clear they pat themselves all
 *  over, measure their height against the wall with a flat hand, find it all there, and give a great sigh. */
import { MATERIALS, type Dot, type Solids, type V3 } from "../../../../../src/life/draw";
import type { Act, Body, Face, Hold, Pose } from "../../../../../src/life/figure";
import { span, swing } from "../../../../../src/life/motion";
import { px, spot, stamp } from "../../../../../src/life/pixels";

const LOOP = 300;
const ease = (k: number, a: number, b: number) => swing(span(k, a, b));
const mix = (a: number, b: number, t: number) => a + (b - a) * t;
const within = (k: number, a: number, b: number) => k >= a && k < b;

/** Where they are, from their seat: the far end of the stroll, under the scissors, and clear of them by the wall. */
const FAR_END = 1.8, UNDER = -.9, CLEAR = 1.7, WALL = 1.15;
/** How far they crouch: four pixels. */
const SQUAT = .566;
/** The frames at which things happen. */
const STOP = 74, UP = 82, GLINT = 98, CREAK = 108, GASP = 118, DOWN = 130, PEEK = 148, OUT = 174, CLEARED = 208, PAT = 216, BACK = 240, MEASURE = 250, SIGH = 276, HOME = 290, UNCREAK = 212;

// ---- Theirs. ----

const INK = "#10142b", CREAM = "#faf3e0", HAND = "#8b7cac", DARK = "#4c3d48";

/** Their own solids, arms aside. */
const body = (s: Solids) => s.list.filter((q) => !(q.kind === "ball" && q.r === .075) && q.colour !== MATERIALS.black);
/** How high their head goes, and how near us their front comes. */
const topOf = (s: Solids) => Math.max(...body(s).map((q) => q.hi[2]));
const frontOf = (s: Solids) => -Math.min(...body(s).map((q) => q.lo[1]));
const eyesOf = (s: Solids, p: Body) => p.eyeline ?? topOf(s) - .4;

function limb(s: Solids, a: V3, b: V3) {
  for (let i = 0; i < 8; i++) s.ball("black", mix(a[0], b[0], i / 7), mix(a[1], b[1], i / 7), mix(a[2], b[2], i / 7), .075);
}
/** An arm from the shoulder, out by an elbow, to a hand. */
function reach(s: Solids, from: V3, elbow: V3, to: V3) {
  limb(s, from, elbow);
  limb(s, elbow, to);
  s.ball("black", ...to, .11, .8);
}

/** Bent legs, when `d` down: their feet turned out under them. `tip` lifts one foot, then the other. */
function crouch(s: Solids, p: Body, d: number, half: number, tip = 0) {
  if (d <= .05) return;
  s.list = s.list.filter((q) => !(q.colour === MATERIALS.black && q.lo[2] < .1 && !(q.kind === "ball" && q.r === .075)));
  for (const q of [-1, 1]) {
    const lift = tip === q ? .16 : 0, foot: V3 = [q * .3, -.16, d + .09 + lift], knee: V3 = [q * (half + .1), -.12, d + .27 + lift / 2];
    s.ball("black", ...foot, .14, .75);
    limb(s, foot, knee);
    limb(s, knee, [q * .12, 0, d + .42]);
  }
  p.pose.hop = (p.pose.hop ?? 0) - d;
}

/** How near us its front comes at height z, a round thing only as near as it is there. */
const frontAt = (s: Solids, z: number) => Math.max(.12, ...body(s).filter((q) => q.lo[2] <= z && q.hi[2] >= z).map((q) =>
  q.kind === "ball" ? q.r * Math.sqrt(Math.max(0, 1 - ((z - q.c[2]) / (q.r * q.tall)) ** 2)) - q.c[1]
    : q.kind === "cone" && q.axis === 2 ? q.r0 + (q.r1 - q.r0) * (z - q.c[2]) / q.length - q.c[1] : -q.lo[1]));

/** A mouth under the eyes: whistling, or wide open. */
function mouth(s: Solids, p: Body, open: boolean): Dot[] {
  if (p.face === 2) return [];
  const side = p.face === 1 ? 1 : p.face === 3 ? -1 : 0, eyes = eyesOf(s, p);
  const x = side ? side * .17 : 0, [c, r] = spot([x, -frontAt(s, eyes), eyes]);
  return stamp(open ? ["aaa", "aba", "aaa"] : [".a.", "a.a", ".a."], { a: "#230820", b: "#6f0f32" }, c - 1, r - 2, -frontOf(s) - .02);
}

/** A note of the tune, pale round its edge to show against anything. */
const NOTE = [".aa.", ".a.a", ".a..", "aa..", "aa.."];
function note(c: number, r: number): Dot[] {
  const rim = [[-1, 0], [1, 0], [0, -1], [0, 1]].flatMap(([i, j]) => stamp(NOTE, { a: CREAM }, c + i, r + j, -.6));
  return [...rim, ...stamp(NOTE, { a: INK }, c, r, -.6)];
}
const whistling = (k: number): Hold => (s, p) => {
  const side = p.face === 3 ? -1 : 1, [, row] = spot([0, 0, eyesOf(s, p)]);
  const notes = [0, 11].flatMap((late) => {
    const t = (k + late) % 22;
    return t > 18 ? [] : note(side * (5 + Math.floor(t / 4)) - (side < 0 ? 3 : 0), row + Math.floor(t / 2.5) + Math.round(Math.sin(t / 2.5)));
  });
  return [...mouth(s, p, false), ...notes];
};

/** Both hands clapped on top of their head, `on` of the way there; `d` down in a crouch. */
const clutching = (on: number, d: number, tip: number, gasp: boolean): Hold => (s, p, hands) => {
  const top = topOf(s), front = frontOf(s), half = Math.abs(hands[0][0] - hands[1][0]) / 2;
  const dots: Dot[] = gasp ? mouth(s, p, true) : [];
  for (const [n, q] of [[0, -1], [1, 1]] as const) {
    const from = hands[n], to: V3 = [mix(q * (half + .12), q * .2, on), mix(0, -.2, on), mix(from[2] - .35, top + .02, on)];
    // Elbows stuck well out, so that it reads as hands on head and not as arms in the air.
    const elbow: V3 = [q * (half + mix(.08, .34, on)), mix(0, -front * .6, on), mix(from[2] - .2, mix(from[2], top, .5), on)];
    reach(s, from, elbow, to);
    if (on > .8) {
      const [c, r] = spot([0, -front - .05, top + .08]);
      dots.push(...stamp(q < 0 ? ["hhh.", "hhhh", ".d.d"] : [".hhh", "hhhh", "d.d."], { h: HAND, d: DARK }, c + (q < 0 ? -5 : 1), r + 1, -front - .05));
    }
  }
  crouch(s, p, d, half, tip);
  return dots;
};

/** Patting: each hand in turn on another part of them, with a little tick where it lands. */
const patting = (k: number): Hold => (s, p, hands) => {
  const top = topOf(s), front = frontOf(s), half = Math.abs(hands[0][0] - hands[1][0]) / 2, eyes = eyesOf(s, p);
  const n = Math.floor((k - PAT) / 4), now = n % 2, landed = (k - PAT) % 4 >= 1;
  // Head, cheek, tummy, side, knees.
  const places: [number, number][] = [[.24, top], [half, eyes - .1], [.2, hands[0][2] - .25], [half + .02, .6], [.2, .45], [half, hands[0][2]]];
  const dots: Dot[] = [];
  for (const [i, q] of [[0, -1], [1, 1]] as const) {
    const from = hands[i], [x, z] = places[(n + (now === i ? 0 : 5)) % places.length];
    const out = now === i && !landed ? .18 : 0;
    const to: V3 = [q * (x + out), -front - .05, z];
    reach(s, from, [q * (half + .25), -front * .5, mix(from[2], z, .5) - .08], to);
    if (now === i && landed) {
      const [c, r] = spot(to);
      for (const [a, b] of [[3, 0], [4, 0], [2, 3], [3, 4], [2, -3], [3, -4]]) dots.push(px(c + q * a - (q < 0 ? 1 : 0), r + b, CREAM, -1));
    }
  }
  return dots;
};

/** A flat hand from the top of the head out to the wall, level, and a chalk line left there. `out` 0 to 1 is how far the
 *  hand has slid, `drawn` how much of the line there is, `rest` whether the hand has come down. */
const measuring = (out: number, drawn: number, rest: number): Hold => (s, p, hands) => {
  const top = topOf(s), front = frontOf(s), half = Math.abs(hands[0][0] - hands[1][0]) / 2, y = -front - .05;
  const from = hands[1], far = half + .42;
  const to: V3 = [mix(mix(.14, far, out), half + .1, rest), y, mix(top + .03, from[2] - .35, rest)];
  reach(s, from, [mix(half + .3, half + .18, rest), y / 2, mix(mix(from[2], top, .5), from[2] - .2, rest)], to);
  const [c, r] = spot([0, y, top]), dots: Dot[] = [];
  // The mark: a bold chalk line at the height of their head, and the flat hand sliding along it.
  const start = Math.round(half * 10) + 1, end = Math.round(far * 10) + 5, long = Math.round((end - start) * drawn);
  if (drawn > 0) {
    for (let i = start; i <= start + long; i++) dots.push(px(c + i, r + 2, INK, y), px(c + i, r + 1, CREAM, y), px(c + i, r, CREAM, y), px(c + i, r - 1, INK, y));
    if (drawn > .9) for (let j = -2; j <= 3; j++) dots.push(px(c + end, r + j, CREAM, y), px(c + end + 1, r + j, INK, y));
  }
  if (rest < .4) {
    const [hc, hr] = spot(to);
    dots.push(...stamp(["hhhhh", "ddddd"], { h: HAND, d: DARK }, hc - 2, hr + 2, y));
  }
  return dots;
};

/** The sigh: a soft cloud of breath, drifting off and thinning. */
const PUFF = ["..aaa....", ".awwwaaa.", "awwwwwwwa", "awwwwwwwa", ".aawwwaa.", "...aaa..."];
const WISP = [".aa...aa.", "awwa.awwa", ".aa...aa."];
const sighing = (t: number): Hold => (s, p) => {
  const [c, r] = spot([0, 0, eyesOf(s, p) - .35]);
  const cloud = t > 0 && t < 1 ? stamp(t < .7 ? PUFF : WISP, { a: "#8b7cac", w: CREAM }, c - 11 - Math.round(t * 5), r + 2 - Math.round(t * 3), -1) : [];
  return [...mouth(s, p, false), ...cloud];
};

function pose(_seat: number, k: number): Pose {
  const blink = [4, 5, 58, 59, 94, 95, 232, 233, 296].includes(k);
  const walk = (face: Face, pace = 4): Pose => ({ face, step: Math.floor(k / pace) % 4, blink });
  // Off for a stroll, whistling: out one way, and back.
  if (k < 10) return { blink };
  if (k < 34) return { ...walk(1), dx: FAR_END * ease(k, 8, 34), hold: whistling(k) };
  if (k < 40) return { face: 0, dx: FAR_END, hold: whistling(k) };
  if (k < STOP) return { ...walk(3), dx: mix(FAR_END, UNDER, ease(k, 40, STOP + 2)), hold: whistling(k) };
  const under = { face: 0 as Face, dx: UNDER };
  // Hm? Slowly, up.
  if (k < GASP) return {
    ...under, blink: k < UP && blink, hold: k < UP ? whistling(k) : undefined,
    look: k < UP + 4 ? undefined : k < UP + 10 ? [0, .5] : [0, 1], hop: .14 * ease(k, UP + 4, UP + 18),
  };
  // Gasp! Hands on head, and down.
  if (k < OUT) {
    const jump = k < DOWN ? .22 * Math.sin(Math.PI * span(k, GASP, DOWN)) : 0;
    const on = ease(k, GASP + 3, GASP + 10), d = SQUAT * ease(k, DOWN, DOWN + 7);
    const peeking = within(k, PEEK, OUT - 6);
    const shiver = within(k, DOWN + 6, PEEK) && Math.floor(k / 3) % 2 ? .03 : 0;
    return {
      ...under, hop: jump, lean: shiver, arms: SHOULDERS, hold: clutching(on, d, 0, k < DOWN + 2),
      blink: k >= DOWN + 5 && !peeking, wink: peeking ? -1 : undefined, look: k < DOWN || peeking ? [0, 1] : undefined,
    };
  }
  // Out from under, sideways, on tiptoe.
  if (k < CLEARED) {
    const t = ease(k, OUT, CLEARED), tip = Math.floor((k - OUT) / 4) % 2 ? 1 : -1;
    return {
      face: 0, dx: mix(UNDER, CLEAR, t), lean: .04 * tip, hop: (k - OUT) % 4 < 2 ? .08 : 0, arms: SHOULDERS,
      hold: clutching(1, SQUAT, tip, false), look: within(k, OUT + 10, OUT + 22) ? [-1, 1] : [1, 0],
    };
  }
  const clear = { face: 0 as Face, dx: CLEAR };
  // Clear? Up again, and a look back.
  if (k < PAT) {
    const t = ease(k, CLEARED, PAT);
    return { ...clear, arms: SHOULDERS, hold: clutching(1 - t, SQUAT * (1 - t), 0, false), look: [-1, 1] };
  }
  // All there? Pat, pat, pat.
  if (k < BACK) return { ...clear, arms: SHOULDERS, hold: patting(k), blink, lean: .04 * Math.sin((k - PAT) / 4) };
  // Back to the wall.
  if (k < MEASURE) return { ...clear, dy: WALL * ease(k, BACK, MEASURE), step: Math.floor(k / 3) % 4, blink };
  const wall = { face: 0 as Face, dx: CLEAR, dy: WALL };
  // A flat hand on the head, along to the wall; a look: exactly as tall as ever.
  if (k < SIGH) {
    const out = ease(k, MEASURE + 5, MEASURE + 12), rest = ease(k, MEASURE + 17, MEASURE + 22);
    const nod = k >= MEASURE + 20 ? .1 * Math.abs(Math.sin((k - MEASURE - 20) / 2)) : 0;
    return { ...wall, arms: SHOULDERS, hold: measuring(out, out, rest), look: k >= MEASURE + 10 ? [1, 1] : [0, 1], hop: nod };
  }
  // Phew.
  if (k < HOME) {
    const t = span(k, SIGH, HOME);
    return { ...wall, blink: true, hop: .2 * Math.sin(Math.PI * Math.min(1, t * 2.5)), lean: .05 * Math.sin(Math.PI * t), hold: sighing(span(k, SIGH + 4, HOME)) };
  }
  // Back to where they came in.
  const t = ease(k, HOME, LOOP - 2);
  if (k < LOOP - 2) return { face: 3, dx: CLEAR * (1 - t), dy: WALL * (1 - t), step: Math.floor(k / 3) % 4 };
  return { blink };
}
/** Arms of no length, so that `hold` is told where the shoulders are. */
const SHOULDERS: Pose["arms"] = [[-1, 0, 0, 0], [1, 0, 0, 0]];

// ---- The great scissors. ----

/** Their blades below the pivot, copied pixel for pixel from building.png (each row: its row, first column, its colours). */
const BLADES: [number, number, string][] = [
  [76, 133, "biiii"], [76, 144, "kkkib"], [77, 133, "biiiiib"], [77, 141, "iiiiiib"], [78, 132, "oiiiiib"], [78, 141, "biiiiib"],
  [79, 133, "iiiiib"], [79, 142, "biiiiib"], [80, 133, "biiiib"], [80, 143, "biiiib"], [81, 133, "biiib"], [81, 143, "biiiib"],
  [82, 133, "biiib"], [82, 144, "biiib"], [83, 133, "biib"], [83, 144, "biiib"], [84, 132, "hiiib"], [84, 145, "biib"],
  [85, 132, "hiib"], [85, 146, "biib"], [86, 132, "bib"], [86, 146, "biib"], [87, 132, "bib"], [87, 147, "bib"],
  [88, 132, "bbr"], [88, 147, "bib"], [89, 131, "oibq"], [89, 147, "qbb"], [90, 130, "hb"], [90, 147, "b"], [90, 133, "r"],
];
const BLADE: Record<string, string> = { b: "#2f4f98", i: "#7bb4e0", k: "#5596c4", o: "#b0d3db", h: "#3e609d", q: "#745f99", r: "#5e448b" };
/** A pixel of the building's picture, drawn by a stand at the middle of its front. */
const there = (col: number, row: number, colour: string) => px(col - 140, 107 - row, colour);

function scissors(_s: Solids, k: number): Dot[] {
  const dots: Dot[] = [];
  // The creak: they slip down a pixel, catch, and slip again; and go back once nobody is under them.
  const slipped = within(k, CREAK, CREAK + 4) || within(k, CREAK + 7, UNCREAK);
  if (slipped) dots.push(...BLADES.flatMap(([row, from, inks]) => [...inks].map((c, i) => there(from + i, row + 1, BLADE[c]))));
  if (within(k, CREAK, CREAK + 14)) {
    const o = k < CREAK + 7 ? 0 : 1;
    for (const q of [-1, 1]) for (const [a, b] of [[0, 0], [1, -1], [2, -2], [0, 4], [1, 4], [2, 4], [0, 8], [1, 9], [2, 10]]) {
      const col = (q < 0 ? 129 - o : 150 + o) + q * a;
      dots.push(there(col, 85 - b, CREAM), there(col, 86 - b, INK));
    }
  }
  // The glint: a star that opens and shuts on one point.
  if (within(k, GLINT, GLINT + 10)) {
    const t = k - GLINT, long = [1, 2, 3, 4, 4, 4, 3, 2, 1, 1][t], col = 147, row = 88;
    dots.push(there(col, row, "#ffffff"));
    for (let n = 1; n <= long; n++) for (const [a, b] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) dots.push(there(col + a * n, row + b * n, n < 3 ? "#ffffff" : "#ffeea2"));
    if (long > 2) for (const [a, b] of [[1, 1], [-1, 1], [1, -1], [-1, -1]]) dots.push(there(col + a, row + b, "#ffeea2"));
  }
  return dots;
}

export default {
  loop: LOOP,
  when: [],
  seats: [{ x: 0, y: 0, face: 0 }],
  least: 1,
  pose,
  // The middle of the building's front, from where seat 0 stands (building.json: .9 right of it, 1.5 before it).
  stand: [{ x: -.9, y: 1.5, draw: scissors }],
} satisfies Act;
