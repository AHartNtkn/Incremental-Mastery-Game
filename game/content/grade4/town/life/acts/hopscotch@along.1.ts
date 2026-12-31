/** Counting in threes along the front bricks of the Patchwork Terrace (buildings/along.1/paving.py): a hop takes three
 *  bricks, which light up, and calls their number: 3, 6, 9 and, arms thrown up, "10"! The friend says no, shows how it
 *  is done, with great dignity: 3, 6, 9... 10. A silence, a fit of laughing, and they do it hand in hand: 3, 6, 9, 12. */
import type { Dot, Solids, V3 } from "../../../../../src/life/draw";
import type { Act, Arm, Body, Face, Pose } from "../../../../../src/life/figure";
import { span, swing } from "../../../../../src/life/motion";
import { C45 } from "../../../../../src/life/pixels";

/** Where seat 0 stands in the building (building.json). */
const AT = { x: -4.3, y: -1.45 };
/** The middle of the j-th brick of paving.py's front row, from seat 0; one starts on brick 0 and counts from brick 1. */
const brick = (j: number) => -4.55 + .7 * j - AT.x;
/** The middle of that row, to hop along, and a place behind the bricks, to stand and watch. */
const ROW = -1.71 - AT.y, BACK = -.8 - AT.y;
/** Where one is after n hops of three bricks each. */
const land = (n: number) => (n ? brick(3 * n) : 0);
/** The friend's seat, and where the first one watches from. */
const SEAT = { x: 6.5, y: BACK }, ASIDE = 3;
/** Half the distance between the two hand in hand. */
const APART = .6;

const LOOP = 576;
/** A hop: crouch, fly, land and call the number. */
const HOP = 20, UP = 4, DOWN = 14;
/** When each of the three counts begins. */
const RUN1 = 14, RUN2 = 202, RUN3 = 438;
const TEN1 = RUN1 + 3 * HOP + DOWN, NO = 108, SULK = 138, TRUDGE = 150, THERE = 198;
const TEN2 = RUN2 + 3 * HOP + DOWN, JOIN = 300, JOINED = 322, HUSH = 326, LAUGH = 352, BACKUP = 390;
const TWELVE = RUN3 + 3 * HOP + DOWN, HOME = 528;

const within = (k: number, a: number, b: number) => k >= a && k < b;
const part = (k: number, a: number, b: number) => Math.min(1, Math.max(0, span(k, a, b)));
type Spot = { x: number; y: number };

/** Hands hanging. */
const rest: Arm[] = [[-1, .12, .06, -.34], [1, .12, .06, -.34]];
const stand = (face: Face, blink = false): Pose => ({ face, arms: rest, blink });
const walk = (k: number, face: Face): Pose => ({ face, step: Math.floor(k / 3) % 4, arms: rest });
/** On the way from a to b, facing as one goes. */
const go = (k: number, a: number, b: number, from: Spot, to: Spot, p: Pose): Spot & Pose => {
  const t = part(k, a, b);
  return { ...p, x: from.x + (to.x - from.x) * t, y: from.y + (to.y - from.y) * t };
};
/** The hop under way, and how far into it, for a count that began at frame a. */
const hopping = (k: number, a: number): [number, number] => { const n = Math.min(3, Math.floor((k - a) / HOP)); return [n, k - a - n * HOP]; };
const flight = (t: number) => part(t, UP, DOWN);
/** Crouch, fly and give at the knees on landing. */
const bounce = (t: number) => (within(t, UP, DOWN) ? .6 * Math.sin(Math.PI * flight(t)) : within(t, 1, UP) || within(t, DOWN, DOWN + 2) ? -.14 : 0);
const along = (k: number, a: number) => { const [n, t] = hopping(k, a); return land(n) + (land(n + 1) - land(n)) * swing(flight(t)); };
/** One hopping on their own, to the right: a hand ahead and a hand behind, both low. */
const hopper = (k: number, a: number): Spot & Pose => {
  const [, t] = hopping(k, a), air = bounce(t);
  return { x: along(k, a), y: ROW, face: 1, hop: air, arms: [[1, .1, .42, -.26 + .2 * Math.max(0, air)], [-1, .1, -.42, -.1 + .2 * Math.max(0, air)]] };
};

const triumph = (k: number): Pose => ({ face: 0, hop: .26 * Math.abs(Math.sin((k - TEN1) * Math.PI / 10)), arms: [[-1, .3, 0, .46], [1, .3, 0, .46]], blink: true });
/** Head and hands hanging. */
const droop = (k: number): Pose => ({ hop: -.16 * swing(part(k, SULK, SULK + 8)), arms: [[-1, .02, .12, -.42], [1, .02, .12, -.42]], look: [0, -1] });
/** Chest out, hands on hips, up on the toes, looking at us. */
const proud: Pose = { face: 0, hop: .1, arms: [[-1, .34, -.05, -.18], [1, .34, -.05, -.18]] };
/** Holding the belly and shaking. */
const laugh = (k: number, late: number): Pose => {
  const s = Math.abs(Math.sin((k - LAUGH + late) * Math.PI / 7));
  return { face: 0, hop: -.12 + .16 * s, lean: .07 * Math.sin((k + late * 3) * Math.PI / 14), blink: true, arms: [[-1, -.16, .2, -.16 + .05 * s], [1, -.16, .2, -.16 + .05 * s]] };
};
/** Side by side, facing us: the outer hand swings up with each hop, the inner one is in the other's (drawn as a stand). */
const pair = (k: number, side: -1 | 1): Spot & Pose => {
  const [, t] = hopping(k, RUN3), air = bounce(t), done = k >= TWELVE + 4;
  return {
    x: along(k, RUN3) + side * APART, y: ROW, face: 0,
    hop: done ? .24 * Math.abs(Math.sin((k - TWELVE - 4) * Math.PI / 10)) : air,
    arms: [[side, .28, 0, done ? .46 : -.1 + .4 * Math.max(0, air)]], blink: done,
  };
};

const START: Spot = { x: 0, y: 0 };
const JOINING: Spot = { x: land(4) - 1.6, y: ROW };

function first(k: number): Spot & Pose {
  if (k < RUN1) return { ...START, ...go(k, 2, RUN1, START, { x: 0, y: ROW }, stand(1, within(k, 6, 8))) };
  if (k < TEN1) return hopper(k, RUN1);
  const end = { x: land(4), y: ROW };
  if (k < NO + 12) return { ...end, ...triumph(k) };
  // The finger and the cross: the arms sink, and they turn to look.
  if (k < SULK) return { ...end, face: 3, arms: rest, blink: within(k, SULK - 8, SULK - 6) };
  if (k < TRUDGE) return { ...end, face: 3, ...droop(k) };
  if (k < THERE) return go(k, TRUDGE, THERE, end, { x: ASIDE, y: BACK }, { ...droop(k), face: 3, step: Math.floor(k / 5) % 4 });
  const aside = { x: ASIDE, y: BACK };
  // Still low when the friend begins, then up to watch.
  if (k < JOIN) return { ...aside, ...stand(within(k, THERE, THERE + 6) ? 0 : k < RUN2 ? 3 : 1, k % 47 < 2), hop: -.16 * (1 - swing(part(k, RUN2 + 6, RUN2 + 16))) };
  if (k < JOINED) return go(k, JOIN, JOINED, aside, JOINING, walk(k, 1));
  if (k < LAUGH) return { ...JOINING, ...stand(1, within(k, HUSH + 14, HUSH + 16)) };
  if (k < BACKUP) return { ...JOINING, ...laugh(k, 0) };
  if (k < RUN3) return go(k, BACKUP, RUN3 - 6, JOINING, { x: -APART, y: ROW }, k < RUN3 - 6 ? walk(k, 3) : { face: 0, arms: rest });
  if (k < HOME) return pair(k, -1);
  return go(k, HOME, LOOP - 4, { x: land(4) - APART, y: ROW }, START, k < LOOP - 4 ? walk(k, 3) : stand(1));
}

/** Where the friend steps out to from behind, to count. */
const FRONT: Spot = { x: 0, y: ROW };
function friend(k: number): Spot & Pose {
  if (k < NO) return { ...SEAT, ...stand(3, k % 53 < 2), hop: k >= TEN1 + 4 ? 0 : -.05 * Math.max(0, Math.sin(Math.PI * part((k - RUN1) % HOP, DOWN, HOP))) };
  const end = { x: land(4), y: ROW };
  if (k < SULK + 8) return { ...SEAT, face: 0, lean: -.04, arms: [[-1, .4, .05, .22 + .06 * Math.sin(k * Math.PI / 5)], [1, .12, .06, -.34]], hold: finger };
  if (k < TRUDGE + 34) return go(k, SULK + 8, TRUDGE + 34, SEAT, { x: 0, y: BACK }, walk(k, 3));
  if (k < RUN2) return go(k, TRUDGE + 34, RUN2 - 4, { x: 0, y: BACK }, FRONT, k < RUN2 - 4 ? walk(k, 0) : stand(1));
  if (k < TEN2) return hopper(k, RUN2);
  if (k < HUSH) return { ...end, ...proud, blink: within(k, TEN2 + 22, TEN2 + 24) };
  // Slowly it dawns: down off the toes, and a look at the other one.
  if (k < LAUGH) return { ...end, ...(k < HUSH + 8 ? proud : stand(3, within(k, HUSH + 18, HUSH + 20))) };
  if (k < BACKUP) return { ...end, ...laugh(k, 3) };
  if (k < RUN3) return go(k, BACKUP, RUN3 - 6, end, { x: APART, y: ROW }, k < RUN3 - 6 ? walk(k, 3) : { face: 0, arms: rest });
  if (k < HOME) return pair(k, 1);
  return go(k, HOME, HOME + 30, { x: land(4) + APART, y: ROW }, SEAT, k < HOME + 30 ? walk(k, 3) : stand(3));
}

const INK = "#2b2140", PAPER = "#faf3e0", RED = "#c34a48", BLUE = "#1e3986";
/** A raised finger above the hand that is up: a white cartoon glove, outlined, to be seen against anything. */
function finger(_s: Solids, _p: Body, hands: V3[]): Dot[] {
  const [x, y, z] = hands[0], GLOVE = [".kk..", ".kwk.", ".kwk.", ".kwk.", "kkwkk", "kwwwk", "kwwwk", ".kkk."];
  return GLOVE.flatMap((row, j) => [...row].flatMap((q, i): Dot[] => (q === "." ? [] : [[x + (i - 2) / 10, y - .1, z + (6 - j) / 10 / C45, q === "k" ? INK : "#faf3e0"]])));
}

function pose(seat: number, k: number): Pose {
  const { x, y, ...p } = seat ? friend(k) : first(k), home = seat ? SEAT : START;
  return { ...p, dx: x - home.x, dy: y - home.y };
}

// The bricks that light up.

/** When the lights of each count go out. */
const COUNTS = [[RUN1, TRUDGE], [RUN2, BACKUP], [RUN3, HOME + 30]];
const lit = (k: number, j: number) => COUNTS.some(([a, off]) => {
  const g = Math.floor((j - 1) / 3), i = (j - 1) % 3;
  return within(k, a + g * HOP + UP + 3 * (i + 1), off);
});
/** Each three in a colour of their own, so that they can be counted. */
const THREES = ["#f4964c", "#e16052"];
const lights = Array.from({ length: 12 }, (_, n) => {
  const j = n + 1;
  return {
    x: brick(j), y: 1.5,
    draw: (s: Solids, k: number) => {
      s.floor = [0, 0, 0, 0];
      if (lit(k, j)) s.box(THREES[Math.floor(n / 3) % 2], 0, -1.93 - AT.y - 1.5, 0, .6, .42, .1);
    },
  };
});

// What they call out.

const FONT: Record<string, string[]> = {
  "0": ["###", "#.#", "#.#", "#.#", "###"], "1": [".#.", "##.", ".#.", ".#.", "###"], "2": ["###", "..#", "###", "#..", "###"],
  "3": ["###", "..#", ".##", "..#", "###"], "6": ["###", "#..", "###", "#.#", "###"], "9": ["###", "#.#", "###", "..#", "###"],
  h: ["#.#", "#.#", "###", "#.#", "#.#"], a: [".#.", "#.#", "###", "#.#", "#.#"],
  ".": [".", ".", ".", ".", "#"],
  x: ["##...##", "###.###", ".#####.", "..###..", ".#####.", "###.###", "##...##"],
};
/** A bubble about x, the tip of its tail at height z, with a number or a red cross (x). */
function bubble(z: number, text: string): Dot[] {
  const rows = Array.from({ length: FONT[text[0]].length }, (_, j) => [...text].map((c) => FONT[c][j]).join("."));
  const W = rows[0].length + 6, H = rows.length + 6, left = -Math.floor(W / 2), dots: Dot[] = [];
  const put = (i: number, up: number, c: string) => dots.push([(left + i + .5) / 10, 0, z + (up + .5) / 10 / C45, c]);
  for (let j = 0; j < H; j++) for (let i = 0; i < W; i++) {
    const cx = Math.min(i, W - 1 - i), cy = Math.min(j, H - 1 - j);
    if (cx + cy < 1) continue;
    const ink = rows[j - 3]?.[i - 3] === "#";
    put(i, H + 1 - j, cx === 0 || cy === 0 || cx + cy === 1 ? INK : ink ? (text === "x" ? RED : BLUE) : PAPER);
  }
  const m = -left;
  for (const [i, up, c] of [[m - 1, 2, PAPER], [m, 2, PAPER], [m - 2, 2, INK], [m + 1, 2, INK], [m - 1, 1, INK], [m, 1, INK]] as const) put(i, up, c);
  return dots;
}
/** The number called at frame k of a count. */
const called = (k: number, a: number, until: number): string | undefined => {
  if (!within(k, a, until)) return undefined;
  const [n, t] = hopping(k, a);
  return n === 3 ? (t >= DOWN ? "10" : undefined) : t >= DOWN ? String(3 * (n + 1)) : undefined;
};
/** Who says what, and where. */
function said(k: number, who: 0 | 1): [string, Spot] | undefined {
  // Nothing to say.
  if (who === 1 && within(k, HUSH + 2, LAUGH - 2)) return ["...", { x: land(4) - .8, y: ROW }];
  // Ha, ha: turn and turn about.
  if (within(k, LAUGH + 2, BACKUP - 2) && (k - LAUGH + who * 9) % 18 < 11) return ["ha", who ? friend(k) : first(k)];
  if (who === 0) {
    const t = called(k, RUN1, NO + 14);
    if (t) return [t, first(k)];
  } else {
    if (within(k, NO + 8, SULK + 8)) return ["x", friend(k)];
    const t = called(k, RUN2, HUSH);
    if (t) return [t, friend(k)];
    // Hand in hand they call it together, from between them.
    if (within(k, RUN3, HOME)) {
      const [n, at] = hopping(k, RUN3);
      if (at >= DOWN || (n === 3 && k >= TWELVE)) return [String(3 * (n + 1)), { x: along(k, RUN3), y: ROW }];
    }
  }
  return undefined;
}
/** Nearer us than anyone, so that nothing hides it. */
const NEAR = -2;
const speech = (who: 0 | 1) => ({
  x: (k: number) => said(k, who)?.[1].x ?? 0, y: NEAR,
  draw: (s: Solids, k: number) => {
    const a = said(k, who);
    s.floor = [0, 0, 0, 0];
    return a ? bubble(2.75 + a[1].y - NEAR, a[0]) : [];
  },
});

// Their hands, joined, across the gap between them.
const HELD: [number, number] = [RUN3 - 6, HOME];
const hands = {
  x: (k: number) => (within(k, ...HELD) ? along(Math.max(k, RUN3), RUN3) : 0), y: ROW - .05,
  draw: (s: Solids, k: number) => {
    if (!within(k, ...HELD)) return;
    s.floor = [0, 0, 0, 0];
    const [, t] = hopping(Math.max(k, RUN3), RUN3);
    const z = .72 + (k >= TWELVE + 4 ? .24 * Math.abs(Math.sin((k - TWELVE - 4) * Math.PI / 10)) : bounce(t));
    for (let i = -8; i <= 8; i++) s.ball("black", i / 20, 0, z - .16 * (1 - (i / 9) ** 2), .08);
    s.ball("black", 0, 0, z - .16, .13);
  },
};

// Confetti over the twelve.
const BITS = ["#e16052", "#f9cc69", "#5596c4", "#98ca6c", "#eeada4", "#ac98c4"];
const confetti = {
  x: land(4), y: NEAR + .1,
  draw: (s: Solids, k: number): Dot[] => {
    s.floor = [0, 0, 0, 0];
    return Array.from({ length: 46 }, (_, i) => {
      const t = k - TWELVE - (i * 7) % 13, z = 2.5 - t * .065 + (i * 17 % 29) * .08;
      if (t < 0 || z < .1 || z > 3.6 || k >= LOOP - 6) return [];
      const x = ((i * 29 % 46) / 45 - .5) * 3.8 + .1 * Math.sin((t + i * 5) / 4);
      const at = (dx: number, dz: number): Dot => [x + dx, 0, z + dz + ROW - (NEAR + .1), BITS[i % BITS.length]];
      return [at(0, 0), at(.1, 0), ...(i % 2 ? [at(0, .14), at(.1, .14)] : [])];
    }).flat();
  },
};

export default {
  loop: LOOP,
  when: ["recess", "evening"],
  seats: [{ ...START, face: 1 }, { ...SEAT, face: 3 }],
  least: 2,
  pose,
  stand: [...lights, hands, speech(0), speech(1), confetti],
} satisfies Act;
