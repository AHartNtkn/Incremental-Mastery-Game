/** Bean bag toss at the toss house (buildings/over.1). Two take turns from the footprints on the mat: each calls a number
 *  and throws, a slow high lob, and the hole gulps it down and wobbles. Whoever watches draws an X in the air, which drifts
 *  up to hang over that number, so that a second line plot grows above the roof. One points at 3 every time and every time
 *  gets 4, crosser and crosser, until at last: straight through 3. Both leap about, and the X's twinkle away.
 *
 *  Places are in the pixels of the building's pictures: a column from its middle, a row up from the ground at its front. */
import type { Dot, Solids } from "../../../../../src/life/draw";
import type { Act, Arm, Body, Face, Hold, Pose } from "../../../../../src/life/figure";
import { span, swing } from "../../../../../src/life/motion";
import { C45, px, spot, stamp } from "../../../../../src/life/pixels";

const LOOP = 480;
const mix = (a: number, b: number, t: number) => a + (b - a) * t;
const ease = (k: number, a: number, b: number) => swing(span(k, a, b));
const within = (k: number, a: number, b: number) => k >= a && k < b;

/** building.json's `at`, where seat 0 stands, and how far along the mat the other one is. */
const AT = { x: -2.4, y: -1.4, z: .1 }, APART = 5.1;
/** The stand's y at which its pixels' rows are the building's. */
const LEVEL = -AT.y - AT.z;

type Throw = {
  /** Who, the frame they call their number at, what they call, and where it goes. */
  who: 0 | 1; at: number; call: number; hole: number;
  /** Frames from the call until the bag leaves the hand. */ wind: number;
};
const THROWS: Throw[] = [
  { who: 0, at: 0, call: 3, hole: 4, wind: 24 },
  { who: 1, at: 72, call: 2, hole: 2, wind: 24 },
  { who: 0, at: 140, call: 3, hole: 4, wind: 24 },
  { who: 1, at: 210, call: 2, hole: 2, wind: 24 },
  { who: 0, at: 276, call: 3, hole: 4, wind: 24 },
  { who: 0, at: 364, call: 3, hole: 3, wind: 24 },
];
/** Frames in the air. */
const FLIGHT = 28;
const release = (t: Throw) => t.at + t.wind, landing = (t: Throw) => release(t) + FLIGHT;
const WIN = landing(THROWS[5]), FADE = 456;

// ---- What each does. ----

/** The arm a thrower uses, seen from behind: the one on the side of the holes (side -1 is then screen right). */
const HAND = [-1, 1] as const;
const BAGS = ["greenblock", "purple"];

/** A bean bag in the hand. */
const bagIn = (who: number): Hold => (s, _p, hands) => { const [x, y, z] = hands[0]; s.ball(BAGS[who], x, y - .04, z + .08, .22, .8); };

/** The last row a resident's picture has room for. */
const TOP = 36;
/** A digit, and the bubble it is called in. */
const DIGITS: Record<number, string[]> = { 2: ["ddd", "..d", "ddd", "d..", "ddd"], 3: ["ddd", "..d", ".dd", "..d", "ddd"] };
const BUBBLE = [".kkkkk.", "kwwwwwk", "kwwwwwk", "kwwwwwk", "kwwwwwk", "kwwwwwk", "kwwwwwk", "kwwwwwk", ".kkkkk."];
const headRow = (s: Solids, p: Body) => spot([0, 0, p.eyeline ?? Math.max(...s.list.map((q) => q.hi[2])) - .25])[1];
const bubble = (s: Solids, p: Body, n: number, side: number): Dot[] => {
  const r = Math.min(TOP, headRow(s, p) + 11), c = side < 0 ? -12 : 6, tail = side < 0 ? c + 5 : c + 1;
  return [...stamp(BUBBLE, { k: "#230820", w: "#faf3e0" }, c, r, -.6), ...stamp(DIGITS[n], { d: "#230820" }, c + 2, r - 2, -.6), px(tail, r - 9, "#230820", -.6)];
};

/** Crossness: a little storm cloud of their own over the head; then a bigger one, with lightning. */
const CLOUDS = [
  ["..ll.ll.", ".llllllc", "llllcccc", ".cccccc.", "...y....", "..y....."],
  ["...lll..ll..", ".lllllllllll", "llllllllllcc", "cccccccccccc", ".cccccccccc.", "..yy....yy..", ".yy....yy...", "..y.....y..."],
];
const cross = (s: Solids, p: Body, how: number, k: number): Dot[] => {
  const rows = CLOUDS[how - 2], bob = Math.floor(k / 6) % 2, r = Math.min(TOP - 3, spot([0, 0, Math.max(...s.list.map((q) => q.hi[2]))])[1] + 1 + rows.length);
  return stamp(rows, { l: "#b4abc2", c: "#5e448b", y: "#ffeea2" }, -Math.floor(rows[2].length / 2) + bob, r, -.6);
};

const rest = (q: -1 | 1): Arm => [q, .12, 0, -.32];

function throwing(t: Throw, who: 0 | 1, k: number): Pose {
  const q = HAND[who], n = k - t.at, w = t.wind, other = (q === 1 ? -1 : 1) as -1 | 1;
  // The call: they point up at their number.
  if (n < 14) {
    const up = ease(n, 0, 5) - ease(n, 10, 14);
    return { face: 2, arms: [[q, mix(.12, .42, up), .04 * up, mix(-.32, .35, up)], rest(other)], hold: (s, p) => bubble(s, p, t.call, -q) };
  }
  // The wind-up: the bag swung low and out, up a little, low again, and away.
  if (n < w) {
    const u = (n - 14) / (w - 14);
    const keys: [number, number, number][] = [[.12, 0, -.32], [.34, -.28, -.2], [.3, .2, .12], [.38, -.32, -.14]];
    const at = Math.min(2.999, u * 3), i = Math.floor(at), m = swing(at - i);
    const [out, fwd, z] = keys[i].map((v, j) => mix(v, keys[i + 1][j], m));
    return { face: 2, arms: [[q, out, fwd, z], [other, .28, 0, -.16]], hop: -.1 * Math.sin(Math.PI * u) ** 2, lean: -q * .05 * ease(n, w - 8, w), hold: bagIn(who) };
  }
  // Away: the arm follows it up, and stays there.
  const up = ease(n, w, w + 5) - ease(n, w + 16, w + 24);
  return { face: 2, arms: [[q, mix(.38, .16, up), mix(-.32, .22, up), mix(-.14, .44, up)], rest(other)], hop: n < w + 8 ? .12 * Math.sin(Math.PI * span(n, w, w + 8)) : 0 };
}

/** Tracing an X in the air, at arm's length toward the holes. */
function tracing(who: 0 | 1, n: number): Pose {
  const q = who ? -1 : 1, first = n < 5, m = swing(span(first ? n : n - 5, 0, 4));
  const out = first ? mix(.16, .38, m) : mix(.38, .16, m), up = mix(.38, .16, m);
  return { face: 0, arms: [[q, out, 0, up], rest(q === 1 ? -1 : 1)] };
}
/** When the watcher begins to draw, counted from the bag's landing. */
const DRAW = 4, DRAWN = 10;

/** After a miss the caller turns to us, crosser each time. */
function fuming(how: number, n: number, k: number): Pose {
  const hold: Hold | undefined = how > 1 ? (s, p) => cross(s, p, Math.min(3, how), k) : undefined;
  if (how === 1) {   // Huh? A scratch of the head.
    const rub = .05 * Math.sin(n / 2);
    return { face: 0, arms: [[-1, .18 + rub, 0, .44], rest(1)], lean: .07 };
  }
  if (how === 2) {   // Two stamps, arms stiff.
    const stamping = within(n, 4, 20) ? Math.abs(Math.sin(Math.PI * (n - 4) / 8)) : 0;
    return { face: 0, hop: .24 * stamping, arms: [[-1, .3, 0, -.34], [1, .3, 0, -.34]], lean: within(n, 4, 20) ? (n < 12 ? .06 : -.06) * stamping : 0, blink: n > 20, hold };
  }
  // Hopping mad, fists shaken.
  const jump = within(n, 2, 32) ? Math.abs(Math.sin(Math.PI * (n - 2) / 10)) : 0;
  return { face: 0, hop: .36 * jump, arms: [[-1, .3, 0, .08 + .3 * jump], [1, .3, 0, .38 - .3 * jump]], blink: true, hold };
}

function pose(seat: number, k: number): Pose {
  const who = seat as 0 | 1, here = { dx: 0 };
  const blink = (who ? [50, 51, 180, 181, 330, 331, 400, 401] : [66, 67, 200, 201, 345, 346, 475, 476]).includes(k);
  // The last one in: leaping about, turned to us and to each other.
  if (within(k, WIN + 4, WIN + 46)) {
    const n = k - WIN - 4 - who * 3;
    const jump = within(n, 0, 39) ? Math.abs(Math.sin(Math.PI * n / 13)) : 0;
    const face: Face = within(n, 13, 26) ? (who ? 3 : 1) : 0;
    const arms: Arm[] = face ? [[-1, .08, .2, .3 + .1 * jump], [1, .08, .2, .3 + .1 * jump]] : [[-1, .34, 0, .22 + .18 * jump], [1, .34, 0, .22 + .18 * jump]];
    return { ...here, face, hop: .8 * jump, arms: n >= 0 && n < 39 ? arms : [] };
  }
  const t = THROWS.filter((t) => k >= t.at).pop();
  if (!t) return { ...here, blink };
  const n = k - landing(t), watch = t.who !== who;
  // The other one draws the X...
  if (watch && within(n, DRAW, DRAW + DRAWN + 2)) return { ...here, ...tracing(who, Math.min(DRAWN - 1, n - DRAW)) };
  // ...and a miss is still being fumed over while the next one calls.
  const own = THROWS.filter((o) => o.who === who && k >= o.at).pop();
  if (own && own.call !== own.hole && within(k - landing(own), 4, watch ? 34 : 40)) {
    const how = THROWS.filter((o) => o.who === who && o.at <= own.at && o.call !== o.hole).length;
    return { ...here, ...fuming(how, k - landing(own) - 4, k) };
  }
  if (watch) {
    // ...and then watches, leaning to see the bag fly.
    const see = ease(k, release(t), release(t) + 10) - ease(k, landing(t), landing(t) + 4);
    return { ...here, face: 2, blink, lean: (who ? .06 : -.06) * see };
  }
  if (k < landing(t) + 6) return { ...here, blink, ...throwing(t, who, Math.min(k, landing(t))) };
  if (t.call === t.hole && n < 24) {   // Got it: a pleased little bob.
    const b = Math.abs(Math.sin(Math.PI * (n - 6) / 9));
    return { ...here, face: 0, hop: .16 * b, blink: true, arms: [[-1, .3, 0, -.06], [1, .3, 0, -.06]] };
  }
  return { ...here, face: 2, blink };
}

// ---- The bags in the air, and the holes that gulp them. ----

const colOf = (hole: number) => (hole - 3) * 15;
/** The middle of a hole, in the building's picture. */
const HOLE_ROW = 6;
const BAG = [".kkkk.",
             "kccaak",
             "kcaaak",
             "kaaaak",
             ".kkkk."];
const SMALL = ["aaa", "aaa"];
const SKINS = [{ k: "#1e3841", a: "#88ba5d", c: "#a5da74" }, { k: "#230820", a: "#8662b3", c: "#ac98c4" }];

/** A hole as targets.png has it (cols 134 to 145, rows 96 to 106 of the picture): the ring, over the plain blue board. */
const RING = ["..cccccc....",
              "..dddddddd..",
              ".ddefffffdd.",
              "gddfffhhfffd",
              "gddfihhhhjfd",
              "gddfhhhhhhfd",
              ".ddffhhhhffd",
              ".ddffffffffd",
              "..bbddddddbb",
              "..bbbbbbbbbb"];
const RING_INK = { c: "#faf3e0", d: "#c8c1c8", e: "#e16052", f: "#9e3443", g: "#1e3986", h: "#10142b", i: "#3a2532", j: "#0d021e" };

/** The bag in flight, and at the end the hole that takes it, shaken from side to side. */
function bags(_s: Solids, k: number): Dot[] {
  const dots: Dot[] = [];
  for (const t of THROWS) {
    const n = k - release(t), m = k - landing(t), c1 = colOf(t.hole);
    const skin = SKINS[t.who];
    if (within(n, 0, FLIGHT)) {
      // From the thrower's hand, high over everything, and softly down into the hole.
      const u = n / FLIGHT, c0 = Math.round((AT.x + t.who * APART) * 10) + (t.who ? -7 : 7);
      const c = Math.round(mix(c0, c1, u)), r = Math.round(mix(3, HOLE_ROW, u) + (t.at === THROWS[5].at ? 36 : 32) * 4 * u * (1 - u));
      dots.push(...stamp(BAG, skin, c - 3, r + 2));
    } else if (within(m, 0, 22)) {
      // The ring gives a slow shiver as it swallows.
      const dx = within(m, 3, 7) ? 1 : within(m, 7, 11) ? -1 : within(m, 11, 15) ? 1 : 0;
      if (dx) {
        const ring = RING.map((row) => row.replace(/b/g, "."));
        dots.push(...stamp(Array(11).fill("o".repeat(12)), { o: "#2f4f98" }, c1 - 6, 11), ...stamp(ring, RING_INK, c1 - 6 + dx, 10));
      }
      if (m < 3) dots.push(...stamp(BAG, skin, c1 - 3 + dx, HOLE_ROW + 2));
      else if (m < 7) dots.push(...stamp(SMALL, skin, c1 - 1 + dx, HOLE_ROW));
    }
  }
  return dots;
}

// ---- The line plot in the air. ----

/** The first row clear of the roof's columns over each number, the gold star too. */
const TOPS: Record<number, number> = { 2: 67, 3: 84, 4: 60 };
/** The plot's stand is this many rows up, for its picture to reach. */
const HIGH = 40;
type Mark = { born: number; from: [number, number]; to: [number, number] };
const MARKS: Mark[] = THROWS.map((t, i) => {
  const by = t.who ? 0 : 1, below = THROWS.slice(0, i).filter((o) => o.hole === t.hole).length;
  return { born: landing(t) + DRAW, from: [Math.round((AT.x + by * APART) * 10) + (by ? -9 : 9), 20], to: [colOf(t.hole), TOPS[t.hole] + 3 + below * 9] };
});
/** The pixels of an X in the order the finger makes them: down to the right, then down to the left. */
const STROKES: [number, number][] = [
  ...[0, 1, 2, 3, 4, 5].flatMap((i): [number, number][] => [[i, i], [i + 1, i + (i === 5 ? 1 : 0)]]),
  ...[0, 1, 2, 3, 4, 5].flatMap((i): [number, number][] => [[6 - i, i], [5 - i, i + (i === 5 ? 1 : 0)]]),
];

/** A pale rim round an X's pixels, so that it stands clear of whatever is behind. */
function rimmed(cells: [number, number][], c: number, r: number, ink: string, rim: string): Dot[] {
  const inside = new Set(cells.map(([i, j]) => `${i},${j}`)), edge = new Map<string, Dot>();
  for (const [i, j] of cells) for (const [a, b] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {
    const key = `${i + a},${j + b}`;
    if (!inside.has(key)) edge.set(key, px(c + i + a - 3, r - j - b + 3 - HIGH, rim));
  }
  return [...edge.values(), ...cells.map(([i, j]) => px(c + i - 3, r - j + 3 - HIGH, ink))];
}

function plot(_s: Solids, k: number): Dot[] {
  return MARKS.flatMap((m, i): Dot[] => {
    const n = k - m.born;
    if (n < 0) return [];
    const last = i === MARKS.length - 1;
    // Drawn where the finger is, then it floats up to its place.
    const u = swing(span(n, DRAWN + 2, DRAWN + (last ? 18 : 24)));
    const c = Math.round(mix(m.from[0], m.to[0], u)), bob = u === 1 && within((k + i * 9) % 48, 0, 24) ? 1 : 0;
    const r = Math.round(mix(m.from[1], m.to[1], u) + 8 * Math.sin(Math.PI * u)) + bob;
    const cells = STROKES.slice(0, (n + 1) * 3);
    // All together at the end: gold, a twinkle, a speck, gone.
    const gone = k - (FADE + i * 2);
    if (gone >= 14) return [];
    if (gone >= 9) return [px(c, r - HIGH, "#e3b347")];
    if (gone >= 4) return rimmed([[3, 1], [3, 2], [1, 3], [2, 3], [3, 3], [4, 3], [5, 3], [3, 4], [3, 5]], c, r, "#e3b347", "#faf3e0");
    const glint = k >= WIN + 8 && (Math.floor(k / 6) + i) % 3 === 0;
    const dots = rimmed(cells, c, r, glint ? "#d57c47" : "#9e3443", glint ? "#ffeea2" : "#faf3e0");
    if (glint || (last && u === 1 && k < FADE)) for (const [a, b] of [[-7, 3], [7, -2]]) dots.push(px(c + a, r + b - HIGH, "#e3b347"), px(c + a + 1, r + b - HIGH, "#e3b347"), px(c + a - 1, r + b - HIGH, "#e3b347"), px(c + a, r + b + 1 - HIGH, "#e3b347"), px(c + a, r + b - 1 - HIGH, "#e3b347"));
    return dots;
  });
}

export default {
  loop: LOOP,
  when: ["recess", "clubs"],
  seats: [{ x: 0, y: 0, face: 2 }, { x: APART, y: 0, face: 2 }],
  least: 2,
  pose,
  stand: [
    { x: -AT.x, y: LEVEL + HIGH / (10 * C45), draw: plot },
    { x: -AT.x, y: LEVEL, draw: bags },
  ],
} satisfies Act;
