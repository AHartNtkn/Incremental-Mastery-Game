/** Counting in threes on the bricks of the Patchwork Terrace (buildings/along.1/paving.py): a hop takes three bricks,
 *  which light up, and calls their number. Along the back row and home along the front one, all on the right of the
 *  terrace, where no neighbor's roof stands in the way: 3, 6, 9 and, arms thrown up, "10"! The friend says no, shows how it
 *  is done, with great dignity: 3, 6, 9... 10. A silence, a fit of laughing, and they do it hand in hand: 3, 6, 9, 12. */
import type { Dot, Solids, V3 } from "../../../../../src/life/draw";
import type { Act, Arm, Body, Face, Pose } from "../../../../../src/life/figure";
import { span, swing } from "../../../../../src/life/motion";
import { C45 } from "../../../../../src/life/pixels";

/** Where seat 0 stands in the building (building.json). */
const AT = { x: 1.35, y: -.75 };
type Spot = { x: number; y: number };
/** A place in the building's units, from seat 0. */
const at = (x: number, y: number): Spot => ({ x: x - AT.x, y: y - AT.y });
/** The middles of paving.py's two rows of bricks, to hop on. */
const FRONT = -1.71, REAR = -1.21;
/** Where one starts, behind the bricks, and lands after each hop: three bricks further every time. */
const PATH = [at(AT.x, AT.y), at(2.1, REAR), at(4.2, REAR), at(3.15, FRONT), at(1.4, FRONT)];
/** The same for the middle of the two hand in hand, who need more room on the left. */
const BOTH = [at(1.9, AT.y), at(2.1, REAR), at(4.1, REAR), at(3.15, FRONT), at(1.9, FRONT)];
/** The friend's seat, and where the first one watches from, both behind the bricks. */
const SEAT = at(3.1, -.6), ASIDE = at(3.9, -.65);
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
const along = (k: number, a: number, path = PATH): Spot => {
  const [n, t] = hopping(k, a), from = path[n], to = path[Math.min(4, n + 1)], u = swing(flight(t));
  return { x: from.x + (to.x - from.x) * u, y: from.y + (to.y - from.y) * u };
};
/** One hopping on their own: a hand ahead and a hand behind, both low. */
const hopper = (k: number, a: number): Spot & Pose => {
  const [n, t] = hopping(k, a), air = bounce(t), face: Face = n < 2 ? 1 : 3, ahead = n < 2 ? 1 : -1, up = .2 * Math.max(0, air);
  return { ...along(k, a), face, hop: air, arms: [[ahead, .1, .42, -.26 + up], [ahead === 1 ? -1 : 1, .1, -.42, -.1 + up]] };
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
  const [, t] = hopping(k, RUN3), air = bounce(t), done = k >= TWELVE + 4, c = along(k, RUN3, BOTH);
  return {
    x: c.x + side * APART, y: c.y, face: 0,
    hop: done ? .24 * Math.abs(Math.sin((k - TWELVE - 4) * Math.PI / 10)) : air,
    arms: [[side, .28, 0, done ? .46 : -.1 + .4 * Math.max(0, air)]], blink: done,
  };
};
/** Where one of the pair is at its start or its end. */
const beside = (p: Spot, side: -1 | 1): Spot => ({ x: p.x + side * APART, y: p.y });

const START = PATH[0], END = PATH[4];
/** Where the first one comes up to the friend, to hear the same "10". */
const JOINING = at(3.05, FRONT);

function first(k: number): Spot & Pose {
  if (k < RUN1) return { ...START, ...stand(1, within(k, 6, 8)) };
  if (k < TEN1) return hopper(k, RUN1);
  if (k < NO + 12) return { ...END, ...triumph(k) };
  // The finger and the cross: the arms sink, and they turn to look.
  if (k < SULK) return { ...END, face: 1, arms: rest, blink: within(k, SULK - 8, SULK - 6) };
  if (k < TRUDGE) return { ...END, face: 1, ...droop(k) };
  if (k < THERE) return go(k, TRUDGE, THERE, END, ASIDE, { ...droop(k), face: 1, step: Math.floor(k / 5) % 4 });
  // Still low when the friend begins, then up to watch.
  if (k < JOIN) return { ...ASIDE, ...stand(within(k, THERE, THERE + 6) ? 0 : 3, k % 47 < 2), hop: -.16 * (1 - swing(part(k, RUN2 + 6, RUN2 + 16))) };
  if (k < JOINED) return go(k, JOIN, JOINED, ASIDE, JOINING, walk(k, 3));
  if (k < LAUGH) return { ...JOINING, ...stand(3, within(k, HUSH + 14, HUSH + 16)) };
  if (k < BACKUP) return { ...JOINING, ...laugh(k, 0) };
  if (k < RUN3) return go(k, BACKUP, RUN3 - 6, JOINING, beside(BOTH[0], -1), k < RUN3 - 6 ? walk(k, 3) : { face: 0, arms: rest });
  if (k < HOME) return pair(k, -1);
  return go(k, HOME, LOOP - 14, beside(BOTH[4], -1), START, k < LOOP - 14 ? walk(k, 0) : stand(1));
}

function friend(k: number): Spot & Pose {
  if (k < NO) return { ...SEAT, ...stand(3, k % 53 < 2), hop: k >= TEN1 + 4 ? 0 : -.05 * Math.max(0, Math.sin(Math.PI * part((k - RUN1) % HOP, DOWN, HOP))) };
  if (k < SULK + 8) return { ...SEAT, face: 0, lean: -.04, arms: [[-1, .4, .05, .22 + .06 * Math.sin(k * Math.PI / 5)], [1, .12, .06, -.34]], hold: finger };
  if (k < TRUDGE + 8) return { ...SEAT, ...stand(3) };
  if (k < RUN2) return go(k, TRUDGE + 8, RUN2 - 8, SEAT, START, k < RUN2 - 8 ? walk(k, 3) : stand(1));
  if (k < TEN2) return hopper(k, RUN2);
  if (k < HUSH) return { ...END, ...proud, blink: within(k, TEN2 + 22, TEN2 + 24) };
  // Slowly it dawns: down off the toes, and a look at the other one.
  if (k < LAUGH) return { ...END, ...(k < HUSH + 8 ? proud : stand(1, within(k, HUSH + 18, HUSH + 20))) };
  if (k < BACKUP) return { ...END, ...laugh(k, 3) };
  if (k < RUN3) return go(k, BACKUP, RUN3 - 6, END, beside(BOTH[0], 1), k < RUN3 - 6 ? walk(k, 1) : { face: 0, arms: rest });
  if (k < HOME) return pair(k, 1);
  return go(k, HOME, HOME + 30, beside(BOTH[4], 1), SEAT, k < HOME + 30 ? walk(k, 1) : stand(3));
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
/** The twelve in the order they are counted: the back row left to right, then the front row right to left. */
const BRICKS = [
  ...[7, 8, 9, 10, 11, 12].map((i) => at(-4.2 + .7 * i, REAR)),
  ...[13, 12, 11, 10, 9, 8].map((j) => at(-4.55 + .7 * j, FRONT)),
];
const lit = (k: number, n: number) => COUNTS.some(([a, off]) => within(k, a + Math.floor(n / 3) * HOP + UP + 3 * (n % 3 + 1), off));
/** Each three in a colour of their own, so that they can be counted. */
const THREES = ["#f4964c", "#e16052"];
const lights = BRICKS.map((b, n) => ({
  x: b.x, y: 1.5,
  draw: (s: Solids, k: number) => {
    s.floor = [0, 0, 0, 0];
    if (lit(k, n)) s.box(THREES[Math.floor(n / 3) % 2], 0, b.y - .22 - 1.5, 0, .6, .42, .1);
  },
}));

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
  if (who === 1 && within(k, HUSH + 2, LAUGH - 2)) return ["...", { x: (END.x + JOINING.x) / 2, y: END.y }];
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
      if (at >= DOWN || (n === 3 && k >= TWELVE)) return [String(3 * (n + 1)), along(k, RUN3, BOTH)];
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
  x: (k: number) => along(Math.max(k, RUN3), RUN3, BOTH).x, y: (k: number) => along(Math.max(k, RUN3), RUN3, BOTH).y - .05,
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
  x: BOTH[4].x, y: NEAR + .1,
  draw: (s: Solids, k: number): Dot[] => {
    s.floor = [0, 0, 0, 0];
    return Array.from({ length: 46 }, (_, i) => {
      const t = k - TWELVE - (i * 7) % 13, z = 2.5 - t * .065 + (i * 17 % 29) * .08;
      if (t < 0 || z < .1 || z > 3.6 || k >= LOOP - 6) return [];
      const x = ((i * 29 % 46) / 45 - .5) * 3.8 + .1 * Math.sin((t + i * 5) / 4);
      const at = (dx: number, dz: number): Dot => [x + dx, 0, z + dz + BOTH[4].y - (NEAR + .1), BITS[i % BITS.length]];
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
