/** A small moment at the packing house (buildings/bring.2), in the left jumbo ball tub. The top of a head comes up
 *  among the balls, has a look each way, and sinks. Nothing. A ball stirs. Nothing. Another one. Nothing at all... and up
 *  they burst, balls hopping, one balanced on their head. A wobble, a bow, the ball rolls off the way they tip, and they
 *  sink back out of sight. The tub's front balls and rim are drawn again before them, so that they are in it. */
import { MATERIALS, type Dot, type Solids } from "../../../../../src/life/draw";
import type { Act, Arm, Body, Face, Pose } from "../../../../../src/life/figure";
import { span, swing } from "../../../../../src/life/motion";
import { C45, px, stamp } from "../../../../../src/life/pixels";

const LOOP = 240;
/** Peeking, gone, the burst, the bow, the ball leaving the head, going down again. */
const PEEK = 10, DOWN = 48, BURST = 130, BOW = 168, ROLL = 180, END = 210;

const ease = (k: number, a: number, b: number) => swing(span(k, a, b));
const within = (k: number, a: number, b: number) => k >= a && k < b;
const arc = (t: number) => (t <= 0 || t >= 1 ? 0 : 4 * t * (1 - t));

// ---- Where things are, on the building picture's pixels (280 by 136; the ground under its middle is at 140, 108). ----

/** From the seat toward us, so that the feet's line is row 108: everything of them below it is gone. */
const D = -.35;
/** The column of the middle of their picture, and the row of their feet's line. */
const MID = 96, LINE = 108;
/** Always sunk this much, so that the line cuts them; how high they are is made up with `hop`. */
const SUNK = 1.7;

/** The lowest the camera sees of their body, legs and arms (which are black) left out. */
function belly(s: Solids) {
  return Math.min(...s.list.filter((q) => q.colour !== MATERIALS.black).map((q) => q.lo[1] + q.lo[2]));
}

/** How much of them is up: 0 gone, 1 peeking (eyes just over the balls), 2 all the way. In between, between. */
const WAY: [number, number][] = [
  [0, 0], [PEEK, 0], [PEEK + 14, 1], [DOWN, 1], [DOWN + 3, 1.07], [DOWN + 14, 0],
  [BURST, 0], [BURST + 7, 2.2], [BURST + 12, 1.93], [BURST + 17, 2],
  [BOW, 2], [BOW + 10, 1.5], [ROLL + 8, 1.5], [ROLL + 18, 2], [END, 2], [END + 18, 0], [LOOP, 0],
];
function much(k: number) {
  const n = WAY.findIndex(([at]) => at > k), [a, from] = WAY[n - 1], [b, to] = WAY[n];
  return from + (to - from) * ease(k, a, b);
}

/** The highest the camera sees of them (y + z), standing on the ground. */
function crown(s: Solids) {
  return Math.max(...s.list.map((q) => q.kind === "ball" ? q.c[1] + q.c[2] + q.r * Math.hypot(1, q.tall)
    : q.kind === "cone" && q.axis === 2 ? q.c[1] + q.r1 + q.hi[2] : q.hi[1] + q.hi[2]));
}

// ---- A ball, as big as those in the tub. ----

const BALL = [".ccd.",
              "clccg",
              "cccdg",
              "ccdag",
              ".ggg."];
const RED = { l: "#eeada4", c: "#e16052", d: "#c34a48", a: "#9e3443", g: "#6f0f32" };
/** About the pixel at column c and row r. */
const ball = (c: number, r: number) => stamp(BALL, RED, c - 2, r + 2);

/** The ball on their head: there as they come up, wobbling; it rolls off to the right and drops in among the others. */
function headBall(s: Solids, p: Body, k: number, hop: number): Dot[] {
  if (!within(k, BURST, ROLL + 17)) return [];
  const top = crown(s), lean = p.at(top)[0];
  // Its middle, in columns from theirs and in pixels up from the line.
  const sits = Math.floor((top + hop - SUNK) * C45 * 10) + 2;
  const wobble = within(k, BURST + 14, BOW) ? Math.round(1.2 * Math.sin((k - BURST - 14) / 2.6) * (1 - ease(k, BOW - 12, BOW))) : 0;
  let c = Math.round(lean * 10) + wobble, r = sits;
  if (k >= ROLL) {
    // Along the top of the head, then over its side and down.
    const roll = span(k, ROLL, ROLL + 6), fall = span(k, ROLL + 6, ROLL + 16);
    c += Math.round(3 * Math.min(1, roll) ** 2 + 4 * Math.max(0, fall));
    r = fall <= 0 ? sits - Math.round(roll * roll) : Math.round(sits - 1 + (4 - sits + 1) * fall * fall);
  }
  // Placed before the hop lifts it, as all they hold is.
  return ball(c, r - Math.round((hop - SUNK) * C45 * 10));
}

function pose(_seat: number, k: number): Pose {
  const up = much(k);
  // They look each way while peeking, and watch the ball go.
  const face: Face = within(k, 30, 36) ? 3 : within(k, 39, 45) ? 1 : 0;
  const balancing = within(k, BURST + 4, BOW), bowing = within(k, BOW, ROLL + 14), proud = within(k, ROLL + 18, END);
  const sway = balancing ? .05 * Math.sin((k - BURST) / 2.6 + 1.6) * (1 - ease(k, BOW - 12, BOW)) : 0;
  const tip = .13 * ease(k, ROLL - 6, ROLL + 4) * (1 - ease(k, ROLL + 8, ROLL + 18));
  const arms: Arm[] = balancing ? [[-1, .4, 0, .08 + sway * 2], [1, .4, 0, .08 - sway * 2]]
    : bowing ? [[-1, .36, -.1, .22], [1, .36, -.1, .22]]
      : proud ? [[-1, .26, 0, .4], [1, .26, 0, .4]] : [];
  return {
    dy: D, sunk: SUNK, face, arms, lean: sway + tip,
    blink: [33, 34, 156, 157, 206, 207].includes(k) || within(k, BOW + 4, ROLL) || within(k, ROLL + 20, ROLL + 26),
    // Every kind has its eyes at its own height, known only once it is built; `hop` is read after this.
    hold(s, p: Body): Dot[] {
      const own = p.eyeline ?? 1.3, top = crown(s);
      // The `hop` that hides them, shows the eyes just over the balls, and shows all of them but their legs.
      const gone = SUNK - top - .15, all = SUNK + .35 - belly(s), peek = Math.min(SUNK + 1.15 - own, all - .4);
      const hop = up <= 1 ? gone + (peek - gone) * up : peek + (all - peek) * (up - 1);
      p.pose.hop = hop;
      return headBall(s, p, k, hop);
    },
  };
}

// ---- The tub's front, over itself, and the balls that stir. ----

/** ball-tubs.png's left tub from column 87 and row 99, as far as it is opaque. */
const TUB = [".....aa.b.aab....",
             "....ccdabccdabe..",
             "..fddcd.g.ddaghi.",
             ".jfd...ddc...dhj.",
             "jcccd..ccd..ccdaj",
             "jcccc..ccc..cccaj",
             "jcccdddccddaccdaj",
             "jdddcccdgcccdgagj",
             "jfkccccdacccdalfj",
             "jffdcccdgcccdgffm",
             "njffdddajdddaffmo",
             "nphhfffffffffqqqo",
             "kkphhhhhfrrrrqqml",
             ".nkpphhhrrrrrqmo.",
             ".nkkpppprrrrrllo.",
             ".kkkkkkkkkmmmlll.",
             ".pkkkkkkmmmmmllq.",
             "..ppkkkkmmmmmqq..",
             "...ppppkmmrrrq...",
             "....pppprrrrr...."];
/** The columns and rows of TUB's top left pixel. */
const LEFT = 87, TOP = 99;
/** For each column from LEFT, the first row that stands before them: the rim at the sides, the front balls between. */
const FRONT = [102, 102, 102, 103, 105, 104, 104, 105, 105, 104, 104, 105, 105, 104, 105, 103, 102, 102];
/** The stand's own pixel is at column 95, row 110 of the building. */
const at = (col: number, row: number): [number, number] => [col - 95, 109 - row];

/** ball-tubs.png's own pixels. */
const INK: Record<string, string> = {
  a: "#9e3443", b: "#8d7165", c: "#e16052", d: "#c34a48", e: "#30151b", f: "#faf3e0", g: "#7c2938", h: "#e6e3e3", i: "#2a566a",
  j: "#8b7cac", k: "#745f99", l: "#4d2b73", m: "#5e448b", n: "#461c7a", o: "#130063", p: "#e9dabc", q: "#b4abc2", r: "#c8c1c8",
};

function front(): Dot[] {
  return TUB.flatMap((row, j) => [...row].flatMap((q, i): Dot[] => (q in INK && TOP + j >= FRONT[i] ? [px(...at(LEFT + i, TOP + j), INK[q])] : [])));
}

/** A ball of the tub that stirs: from when, for how long, where it lies, how high it goes and how far aside. It ends
 *  where it began and is not drawn then, so that the tub is as it was. */
type Stir = [from: number, long: number, col: number, row: number, high: number, aside: number];
const STIRS: Stir[] = [
  // making way as they sink
  [DOWN + 6, 10, 93, 102, 2, -1], [DOWN + 9, 10, 100, 104, 1, 1],
  // one... and, much later, another
  [76, 14, 99, 101, 3, 1], [102, 9, 93, 101, 2, -1], [111, 9, 93, 101, 2, 1],
  // the burst
  [BURST, 17, 91, 103, 11, -6], [BURST + 1, 15, 101, 103, 8, 7], [BURST + 2, 14, 92, 101, 13, -5], [BURST + 3, 13, 100, 101, 12, 6],
  // where the one from their head lands, and where they go down
  [ROLL + 16, 10, 101, 104, 3, 1], [END + 12, 10, 94, 102, 2, -1], [END + 15, 9, 99, 103, 1, 1],
];

function stirred(k: number): Dot[] {
  return STIRS.flatMap(([from, long, col, row, high, aside]) => {
    const t = span(k, from, from + long), h = Math.round(high * arc(t));
    if (t <= 0 || t >= 1 || (!h && !Math.round(aside * arc(t)))) return [];
    return ball(...at(col + Math.round(aside * arc(t)), row - h));
  });
}

export default {
  loop: LOOP,
  when: [],
  seats: [{ x: 0, y: 0, face: 0 }],
  least: 1,
  pose,
  stand: [{ x: -.05, y: -2 / (10 * C45) - .35, draw: (_s: Solids, k: number) => [...front(), ...stirred(k)] }],
} satisfies Act;
