/** Picnic on the crocodile's sandbank. One lays four sandwiches out of the basket and the other counts them, twice,
 *  and after each count they take a slow look over their shoulders: the crocodile only looks back. So the biggest
 *  sandwich is nudged along the sand to its door with one foot, and they stand back. Nobody takes it. One creeps up and
 *  opens it: the pickle. They pull faces, shut it, bow politely and leave it, and at last it all goes back in the basket. */
import type { Dot, Solids, V3 } from "../../../../../src/life/draw";
import type { Act, Arm, Body, Face, Pose } from "../../../../../src/life/figure";
import { mod, span, swing } from "../../../../../src/life/motion";

const LOOP = 552;
/** Both stand on the sand facing us, seat 0 at the building's `at` (the activity's middle is then at (2.65, -1.5)). They
 *  stand back on the sand, BEHIND it, so that the row has the front to itself. */
const SEATS: { x: number; y: number; face: Face }[] = [{ x: -.95, y: 0, face: 0 }, { x: .95, y: 0, face: 0 }];

const ease = (k: number, a: number, b: number) => swing(span(k, a, b));
const mix = (a: number, b: number, t: number) => a + (b - a) * t;
const within = (k: number, a: number, b: number) => k >= a && k < b;

/** The row along the front of the sand: the biggest first, then three. */
const SPOTS = [-.8, 0, .56, 1.12], ROW = -.34, BEHIND = .22;
/** Where the biggest one ends up, before the crocodile's door. */
const DOOR = -2.05;
const BASKET = { x: 0, y: .34 };

/** When each is taken out of the basket, the rightmost first; it is down LAY frames later. */
const OUT = [70, 52, 34, 16], LAY = 16;
/** The two counts: when each sandwich in turn is pointed at. */
const COUNTS = [[96, 107, 118, 129], [192, 202, 212, 222]];
/** The two looks back, from and to. */
const LOOKS = [[142, 188], [234, 274]];
/** The push, the stepping back, the creeping up, the opening, the pickle held up, shut again, the bow. */
const PUSH = 298, PUSHED = 334, BACK = 350, CREEP = 392, OPEN = 414, UP = 424, DOWN = 462, SHUT = 472, BOW = 482, BOWED = 508;
/** Packing up: the three small ones, then the big one. */
const PACK = [512, 520, 528], FETCH = 516, IN = 540;

/** Pixel art, with a dark edge so that it stands off the sand. */
const INKS: Record<string, string> = {
  c: "#b97a3e", w: "#faf3e0", y: "#ffeea2", g: "#72a759", G: "#98ca6c", r: "#e16052", d: "#54924f",
  b: "#a9713f", B: "#d8ab6e", k: "#7c4d2e", q: "#d9483f",
};
const SMALL = ["..c..",
               ".cwc.",
               "GgGgG",
               "crrrc",
               "ccccc"];
const BIG = ["....c....",
             "..ccwcc..",
             ".cwwwwyc.",
             "cwwwwwyyc",
             "GgGgGgGgG",
             "rrrqrrrqr",
             "cyyyyyyyc",
             ".ccccccc."];
/** The big one laid open: its lower half, and the top turned over beside it. */
const OPENED = ["..ccc.......",
                ".cwwwc.GgGg.",
                "cwwwwycrrrqc",
                "ccccccccccc."];
const PICKLE = ["..kk.",
                "..Gd.",
                ".GGdd",
                ".Gddd",
                "GGdGd",
                "Gdddd",
                "GdGdd",
                "Gdddd",
                ".dGd.",
                ".ddd.",
                "..d.."];
const HAMPER = ["...kkkk...",
                "..k....k..",
                ".k......k.",
                ".qwqwqwqw.",
                "kkkkkkkkkk",
                "bBbBbBbBbk",
                "BbBbBbBbBk",
                "bBbBbBbBbk",
                ".kkkkkkkk."];

/** A sprite about (x, y), its lowest row at height z. */
function sprite(art: string[], x: number, y: number, z: number, edge = "#4e2c2f"): Dot[] {
  const w = art[0].length, h = art.length, dots: Dot[] = [];
  const at = (i: number, j: number) => art[j]?.[i] ?? ".";
  for (let j = -1; j <= h; j++) for (let i = -1; i <= w; i++) {
    const c = at(i, j), rim = c === "." && [at(i - 1, j), at(i + 1, j), at(i, j - 1), at(i, j + 1)].some((n) => n !== ".");
    if (c !== "." || rim) dots.push([x + (i - (w - 1) / 2) / 10, y, z + (h - 1 - j + .5) * Math.SQRT2 / 10, rim ? edge : INKS[c]]);
  }
  return dots;
}

/** Where sandwich i is at frame k: its x, y and height, or nothing while it is in the basket. */
function where(i: number, k: number): [number, number, number] | undefined {
  const out = OUT[i];
  if (k < out + 3) return;
  /** 0 in the basket, 1 in its place, over an arc between. */
  const arc = (t: number, x: number): [number, number, number] => [mix(BASKET.x, x, t), mix(BASKET.y - .05, ROW, t), mix(.55, 0, t) + .7 * Math.sin(Math.PI * t)];
  if (k < out + LAY) return arc(ease(k, out + 3, out + LAY), SPOTS[i]);
  if (i) {
    const home = PACK[i - 1];
    if (k < home) return [SPOTS[i], ROW, 0];
    return k < home + 14 ? arc(1 - ease(k, home, home + 14), SPOTS[i]) : undefined;
  }
  // The biggest is nudged to the door, and at the very end carried back in one hand.
  const x = mix(SPOTS[0], DOOR, nudged(k)), lifted = ease(k, FETCH + 2, FETCH + 8);
  if (!lifted) return [x, ROW, 0];
  const held: [number, number, number] = [mix(x, SEATS[0].x + path(DX[0], Math.min(k, IN)) - .62, lifted), mix(ROW, -.2, lifted), .6 * lifted];
  if (k < IN) return held;
  const u = ease(k, IN, IN + 10);
  return u < 1 ? [mix(held[0], BASKET.x, u), mix(held[1], BASKET.y - .05, u), mix(held[2], .55, u) + .5 * Math.sin(Math.PI * u)] : undefined;
}
/** The push, in three little nudges. */
const nudged = (k: number) => [0, 1, 2].reduce((sum, n) => sum + ease(k, PUSH + n * 12, PUSH + n * 12 + 8) / 3, 0);

/** Which sandwich the count has reached, and which number that is. */
function counted(k: number): number | undefined {
  for (const times of COUNTS) {
    if (k < times[0] || k >= times[3] + 12) continue;
    return times.filter((t) => k >= t).length;
  }
}

function food(_s: Solids, k: number): Dot[] {
  k = mod(k, LOOP);
  const n = counted(k);
  return [0, 1, 2, 3].flatMap((i) => {
    const at = where(i, k);
    if (!at) return [];
    const [x, y, z] = at, lift = n === i + 1 ? .14 : 0;
    if (i === 0 && k >= OPEN && k < SHUT) return sprite(OPENED, x, y, z);
    return sprite(i ? SMALL : BIG, x, y, z + lift);
  });
}
const hamper = (): Dot[] => sprite(HAMPER, 0, 0, 0, "#3a2532");

/** The number the counter has got to, in a bubble over its head, clear of the tallest. */
const DIGITS = [[".#.", "##.", ".#.", ".#.", "###"], ["###", "..#", "###", "#..", "###"], ["###", "..#", ".##", "..#", "###"], ["#.#", "#.#", "###", "..#", "..#"]];
function bubble(_s: Solids, k: number): Dot[] | void {
  const n = counted(mod(k, LOOP));
  if (!n) return;
  const rows = ["..#####..", ".#.....#.", "#.......#", "#.......#", "#.......#", "#.......#", "#.......#", ".#.....#.", "..#...#..", "...#.#...", "....#...."];
  const dots: Dot[] = [];
  rows.forEach((row, j) => {
    const a = row.indexOf("#"), b = row.lastIndexOf("#");
    for (let i = a; i <= b; i++) {
      const digit = DIGITS[n - 1][j - 2]?.[i - 3] === "#";
      dots.push([(i - 4) / 10, 0, 4 - j * Math.SQRT2 / 10, row[i] === "#" ? "#4c3d48" : digit ? "#9e3443" : "#faf3e0"]);
    }
  });
  return dots;
}

/** The crocodile's eyes, drawn over themselves (building.png): each pupil slid toward the sandbank. Pixels of the
 *  building's picture, 280 by 136, the pupils' left edges at x 150 and 165, their top at y 63. */
const PUPIL = [["#4c3d48", "#4c3d48", "#4c3d48"], ["#4c3d48", "#4c3d48", "#4c3d48", "#3a2532"], ["#4c3d48", "#4c3d48", "#3a2532", "#10142b"], ["#10142b", "#10142b", "#0d021e", "#0d021e"]];
const WHITE = [["#faf3e0", "#faf3e0", "#faf3e0"], ["#e6e3e3", "#e6e3e3", "#e6e3e3", "#e6e3e3"], ["#e6e3e3", "#e6e3e3", "#c8c1c8", "#c8c1c8"], ["#b4abc2", "#b4abc2", "#b4abc2", "#b4abc2"]];
/** How far toward them it looks, 0 to 3 pixels: while they look back, and at the two of them after the pickle. */
const glance = (k: number) => Math.round(3 * Math.max(...[...LOOKS, [BACK + 8, CREEP + 4], [BOWED, IN]].map(([a, b]) => ease(k, a + 6, a + 16) - ease(k, b - 4, b + 8))));
/** The eyes' stand is at (-.05, 1.5), which is 26 pixels right of the building's middle and 1 up from its foot. */
const onBuilding = (px: number, py: number, colour: string): Dot => [(px - 166 + .5) / 10, 0, -(py - 107 + .5) * Math.SQRT2 / 10, colour];
function eyes(_s: Solids, k: number): Dot[] | void {
  const by = glance(mod(k, LOOP));
  if (!by) return;
  return [150, 165].flatMap((left) => [
    ...WHITE.flatMap((row, j) => row.map((c, i) => onBuilding(left + i, 63 + j, c))),
    ...PUPIL.flatMap((row, j) => row.map((c, i) => onBuilding(left + i + by, 63 + j, c))),
  ]);
}

/** A sour face under the eyes: a wavy mouth with the tip of a tongue out. */
function yuck(p: Body): Dot[] {
  if (p.face === 2 || p.eyeline === undefined) return [];
  const x = p.at(1)[0] + p.fx * .14, z = p.eyeline - .25, y = -.4;
  return [...[[-2, 0], [-1, 1], [0, 0], [1, 1], [2, 0]].map(([i, j]): Dot => [x + i / 10, y, z + j * .14, "#4e0632"]), [x, y, z - .14, "#e16052"], [x + .1, y, z - .14, "#e16052"]];
}

const step = (k: number) => Math.floor(k / 4) % 4;
/** Eased from value to value: [frame, value]. */
function path(keys: [number, number][], k: number) {
  let v = keys[0][1];
  for (let i = 1; i < keys.length; i++) v += (keys[i][1] - keys[i - 1][1]) * ease(k, keys[i - 1][0], keys[i][0]);
  return v;
}
/** Whether a path is on the move. */
const moving = (keys: [number, number][], k: number) => keys.some(([t, v], i) => i > 0 && v !== keys[i - 1][1] && within(k, keys[i - 1][0] + 1, t - 1));

/** Where each goes, by seat: along the sand, and back from the front. */
const DX: [number, number][][] = [
  // The layer: along to lay the far ones, round behind the big one, after it, home, creeping up, home, fetching it.
  [[0, 0], [16, 0], [26, .98], [34, .98], [44, .48], [52, .48], [62, 0], [276, 0], [296, .65], [PUSH, .65], [PUSHED, -.6], [PUSHED + 6, -.6], [BACK + 6, 0], [CREEP, 0], [OPEN - 4, -.45], [BOW - 6, -.45], [BOW, -.25], [BOWED, -.25], [FETCH, -.75], [FETCH + 8, -.75], [IN, 0]],
  // The counter walks along behind the row as it counts.
  [[0, 0], [84, 0], [96, -.75], [107, -.45], [118, -.12], [129, 0], [180, 0], [192, -.75], [202, -.45], [212, -.12], [222, 0], [BOW - 8, 0], [BOW, -.2], [BOWED, -.2], [BOWED + 8, -.55], [PACK[0], -.3], [PACK[1], -.1], [PACK[2], 0]],
];
const DY: [number, number][] = [[0, 0], [BACK - 6, 0], [BACK + 8, .28], [CREEP, .28], [CREEP + 14, 0]];

function pose(i: number, k: number): Pose {
  k = mod(k, LOOP);
  /** Toward the other. */
  const inner = i === 0 ? 1 : -1;
  const dx = path(DX[i], k), dy = i === 1 && within(k, CREEP, BOW) ? .28 * (1 - ease(k, BOW - 10, BOW)) : path(DY, k);
  const p: Pose = { dx, dy: BEHIND + dy, blink: mod(k - [7, 49][i], 79) < 2 };
  if (moving(DX[i], k) || (moving(DY, k) && !(i === 1 && within(k, CREEP, BOW)))) p.step = step(k);
  const arm = (out: number, forward: number, up: number, side: -1 | 1 = inner): Arm => [side, out, forward, up];

  // The look back: round to the side, then right round to it, a long moment, and back again.
  for (const [a, b] of LOOKS) {
    if (!within(k, a + i * 3, b + i * 3)) continue;
    const u = k - a - i * 3, long = b - a, side = i === 0 ? 1 : 3;
    p.face = u < 10 || u >= long - 8 ? side : 2;
    if (p.face === side) p.look = [0, 1];
    delete p.step;
  }

  if (i === 0) {
    // Laying out: a hand from the basket to the sand.
    for (const t of OUT) if (within(k, t - 2, t + LAY + 2)) {
      const u = ease(k, t + 2, t + LAY);
      p.arms = [arm(.3, .3, mix(.02, -.42, u))];
    }
    if (within(k, PUSH - 4, PUSHED + 2)) {
      // One foot out, ever so carefully, arms out for balance.
      const tap = [0, 1, 2].reduce((v, n) => v + ease(k, PUSH + n * 12 - 4, PUSH + n * 12 + 4) - ease(k, PUSH + n * 12 + 6, PUSH + n * 12 + 12), 0);
      p.legs = [[.16 + .2 * tap, .36, .06], [0, 0, 0]];
      p.arms = [[-1, .3, .05, .05], [1, .4, 0, .12]];
      p.lean = .09;
      p.look = [-1, -1];
      delete p.step;
    }
    if (within(k, CREEP, OPEN - 4)) { p.hop = .05 * Math.abs(Math.sin((k - CREEP) / 8 * Math.PI)); p.arms = [arm(.05, .3, -.1, -1), arm(.05, .3, -.1, 1)]; p.look = [-1, 0]; }
    if (within(k, OPEN - 4, UP)) { p.arms = [arm(.2, .3, mix(-.4, -.2, ease(k, OPEN, UP)), -1)]; p.lean = -.12; p.look = [-1, -1]; }
    if (within(k, UP, DOWN + 8)) {
      // Held up at arm's length, as far from its nose as it can.
      const u = ease(k, UP, UP + 12) - ease(k, DOWN - 4, DOWN + 8);
      p.arms = [arm(mix(.2, .5, u), mix(.3, .05, u), mix(-.2, .3, u), -1)];
      p.lean = .14 * u;
      const sour = within(k, UP + 14, DOWN - 4);
      if (sour) { p.wink = -1; p.look = [1, 0]; }
      else p.look = [-1, 1];
      p.hold = (_s, b, [h]: V3[]) => [...sprite(PICKLE, h[0] - .06, h[1] - .12, h[2] - .2, "#132635"), ...(sour ? yuck(b) : [])];
    }
    if (within(k, DOWN + 8, SHUT + 4)) { p.arms = [arm(.2, .3, -.38, -1)]; p.look = [-1, -1]; }
    if (within(k, FETCH - 4, IN + 6)) {
      // At the very end, between finger and thumb.
      const up = ease(k, FETCH + 2, FETCH + 8), toss = ease(k, IN, IN + 6);
      p.arms = [k < IN ? arm(mix(.25, .4, up), .25, mix(-.38, -.02, up), -1) : arm(.3, .3, mix(.05, -.3, toss))];
      if (up === 1 && k < IN) p.look = [1, 0];
    }
  } else {
    // Counting: a finger at each in turn, and a little nod to it.
    for (const times of COUNTS) if (within(k, times[0] - 4, times[3] + 12)) {
      const n = Math.max(0, times.filter((t) => k >= t - 3).length - 1);
      const x = SEATS[1].x + dx - .45;
      const tap = Math.max(...times.map((t) => ease(k, t - 4, t) - ease(k, t + 3, t + 8)));
      p.arms = [arm(Math.max(.05, Math.min(.5, x - SPOTS[n])), .3, mix(-.12, -.32, tap))];
      p.look = [SPOTS[n] < SEATS[1].x + dx - .2 ? -1 : 0, -1];
      p.hop = .06 * tap;
    }
    if (within(k, UP + 8, DOWN)) {
      // Leans right away from it.
      p.lean = .14 * (ease(k, UP + 8, UP + 18) - ease(k, DOWN - 10, DOWN));
      p.wink = 1;
      p.look = [1, 0];
      p.arms = [arm(.02, .42, .02, -1), arm(.02, .42, .02, 1)];
      p.hold = (_s, b) => yuck(b);
    }
    if (within(k, PACK[0] - 8, PACK[2] + 4)) p.arms = [arm(.3, .3, -.32 + .2 * Math.abs(Math.sin((k - PACK[0]) / 10 * Math.PI)))];
  }

  // Stood back, and watching: now and then they look at each other.
  if (within(k, BACK + 10, CREEP)) {
    if (within(k, BACK + 30, BACK + 40)) p.face = i === 0 ? 1 : 3;
    else p.look = [-1, 0];
  }
  // They settle it: a look at each other and a nod.
  if (within(k, 278 + i * 2, 292 + i * 2) && i === 1) { p.face = 3; p.hop = .1 * Math.sin(Math.PI * span(k, 280, 292)); if (p.hop < 0) p.hop = 0; }
  // The bow, both together.
  if (within(k, BOW, BOWED)) {
    const u = ease(k, BOW, BOW + 9) - ease(k, BOWED - 9, BOWED);
    p.lean = -.15 * u;
    p.sunk = .14 * u;
    p.blink = u > .5;
    p.arms = [arm(-.1, .3, -.2, -1), arm(.2 * u, 0, -.3 + .2 * u, 1)];
    delete p.wink;
    delete p.look;
  }
  return p;
}

export default {
  loop: LOOP,
  when: ["lunch", "recess"],
  seats: SEATS,
  least: 2,
  pose,
  stand: [
    { x: -.05, y: 1.5, draw: eyes },
    { ...BASKET, draw: hamper },
    { x: 0, y: ROW - .02, draw: food },
    { x: (k) => SEATS[1].x + path(DX[1], mod(k, LOOP)), y: -.6, draw: bubble },
  ],
} satisfies Act;
