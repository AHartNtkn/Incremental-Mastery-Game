/** Story time at the end of the day: one reads a big picture book from a small stack of books, the others sit on a
 *  braided rug and listen. Once a loop a page turns; one listener dozes off and wakes again. */
import type { Dot, Solids } from "../../../../../src/life/draw";
import { SIZE, type Act, type Face, type Hold, type Pose, type Thing } from "../../../../../src/life/figure";
import { smooth, span } from "../../../../../src/life/motion";
import { C45, line, px, type Spot } from "../../../../../src/life/pixels";

const LOOP = 96;
const RY = 1.5;   // where the reader sits
const SEATS: { x: number; y: number; face: Face }[] = [{ x: 0, y: RY, face: 0 }, { x: -2.6, y: .15, face: 1 }, { x: -1.6, y: -1.35, face: 2 }, { x: 0, y: -2.05, face: 2 },
  { x: 1.6, y: -1.35, face: 2 }, { x: 2.6, y: .15, face: 3 }];
const INK = "#38343f", HOP = .4243;   // the reader's height on its books: three pixels on screen

function rug(s: Solids) {
  for (const [r, z, c] of [[3.15, .02, "#8662b3"], [2.9, .03, "#f4e8cc"], [2.7, .04, "#b7a3cf"], [1.75, .05, "#f4e8cc"], [1.55, .06, "#b7a3cf"]] as const) s.cyl(c, 0, -.3, 0, r, z);
  for (const [r, n, c] of [[3.02, 30, "#b7a3cf"], [1.65, 15, "#d9655c"]] as const) {   // the braid: a ring of short stitches
    for (let i = 0; i < n; i++) {
      const a = 2 * Math.PI * (i + .5) / n;
      s.turned(c, r * Math.cos(a), -.3 + r * Math.sin(a), 0, .14, .24, .09, a);
    }
  }
}

function stool(s: Solids) {
  const book = (z: number, w: number, x: number, c: string) => {
    s.box(c, x, -.42, z, w, .9, .06); s.box("#f4e8cc", x + .05, -.38, z + .06, w - .14, .84, .14); s.box(c, x, -.42, z + .2, w, .9, .07); s.box(c, x - w / 2 + .08, -.43, z, .16, .9, .27);
  };
  book(0, 2.6, -.08, "#3f78c9"); book(.27, 2.3, .1, "#4aa35c");
}

// ---- the book, pixel by pixel: R cover, P page, e page edge, s the fold
const SPREAD = ["..eeee...eeee..",
                ".ePPPPe.ePPPPe.",
                "RPPPPPPsPPPPPPR",
                "RPPPPPPsPPPPPPR",
                "RPPPPPPsPPPPPPR",
                "RPPPPPPsPPPPPPR",
                "RPPPPPPsPPPPPPR",
                "RRRRRRRsRRRRRRR"];
const COL: Record<string, string> = { R: "#d9483f", P: "#fbf1d8", e: "#d9c49a", s: "#c4a878" };
/** The two pictures, by "column,row" of the spread. */
const PICTURES: Record<string, string> = {
  "2,2": "#f2bd3a", "3,2": "#f2bd3a", "2,3": "#f2bd3a", "3,3": "#f2bd3a",   // a sun over a hill
  "4,4": "#7fb356", "3,5": "#7fb356", "4,5": "#7fb356", "5,5": "#7fb356", "2,5": "#7fb356",
  "11,2": "#d9483f", "10,3": "#d9483f", "11,3": "#d9483f", "12,3": "#d9483f", "10,4": "#3f78c9", "11,4": "#6b4330", "12,4": "#3f78c9",   // a little house
  "9,5": "#7fb356", "10,5": "#7fb356", "11,5": "#7fb356", "12,5": "#7fb356",
};
/** The turning leaf: [column, first row, last row] for each moment, from the right page over to the left. */
const LEAF = [[[8, 1, 6], [9, 1, 6], [10, 1, 6], [11, 0, 5], [12, 0, 5], [13, 0, 4]],
              [[8, 0, 6], [9, -1, 5], [10, -1, 4], [11, -2, 3]],
              [[7, -2, 6], [8, -2, 5]],
              [[6, 0, 6], [5, -1, 5], [4, -1, 4], [3, -2, 3]],
              [[6, 1, 6], [5, 1, 6], [4, 1, 6], [3, 0, 5], [2, 0, 5], [1, 0, 4]]];
const TURN = 58, EACH = 3;
function leafAt(k: number): number | undefined {
  const i = Math.floor((k - TURN) / EACH);
  return 0 <= i && i < LEAF.length ? i : undefined;
}

const DEPTH = -.8;
/** The pixel at column c, row r (from the top) of the reader's picture, before its hop. */
const pix = (c: number, r: number, colour: string) => px(c - SIZE.w / 2, SIZE.foot - r - 1, colour, DEPTH);
const reading = (k: number, thing?: Thing): Hold => (s, _p, hands) => {
  const left = 15, top = 40;   // in the lap, low enough that the reader looks over it
  const m: Dot[] = [], i = leafAt(k);
  // An upgrade's own thing has its middle where the book's is.
  if (thing) m.push(...(thing(s, 0, DEPTH, (SIZE.foot - top - 4) / 10 / C45 - DEPTH, k) ?? []));
  else {
    SPREAD.forEach((row, r) => [...row].forEach((ch, c) => { if (ch !== ".") m.push(pix(left + c, top + r, PICTURES[`${c},${r}`] ?? COL[ch])); }));
    if (i !== undefined) for (const [c, a, b] of LEAF[i]) for (let r = a; r <= b; r++) m.push(pix(left + c, top + r, r === a || r === b ? "#d9c49a" : "#fffaf0"));
  }
  // Arms round to the two covers; the right hand goes up a little with the page.
  const lift = i !== undefined ? [1, 2, 3, 1, 0][i] : 0;
  const ends: Spot[] = [[left - 1, top + 4], [left + 15, top + 4 - lift]];
  hands.forEach(([x, y, z], h) => {
    // From its side, out to an elbow, and in to the cover.
    const [ec, er] = ends[h];
    const c0 = Math.floor((x * 10) + SIZE.w / 2), r0 = Math.floor(SIZE.foot - (y + z) * C45 * 10), side = ec < 22 ? -1 : 1;
    const elbow: Spot = [Math.max(c0 * side, (ec + side) * side) * side, Math.max(er - 2, r0 + 1)];
    for (const [c, r] of [...line([c0, r0], elbow), ...line(elbow, [ec, er])]) m.push(pix(c, r, INK));
    const inward = ec < 22 ? 1 : -1;
    for (const [dc, dr] of [[0, 0], [0, 1], [inward, 0], [inward, 1]]) m.push(pix(ec + dc, er + dr, INK));
  });
  return m;
};

const ease = (k: number, a: number, b: number) => smooth(span(k, a, b));
const Z: Spot[] = [[0, 0], [1, 0], [2, 0], [3, 0], [2, 1], [1, 2], [0, 3], [1, 3], [2, 3], [3, 3]];
/** A little z floating up from the sleeper's head, whatever its height. */
const snooze = (k: number): Hold => (s) => {
  const top = Math.max(...s.list.map((q) => q.hi[2])), m: Dot[] = [];
  for (const [a, b] of [[28, 38], [38, 48]]) {
    if (a <= k && k < b) {
      const up = Math.floor((k - a) / 4);
      for (const [c, r] of Z) m.push([(c - 6 - up) / 10, 0, top + .12 + (3 - r + up) * .141, "#5a4a94"]);
    }
  }
  return m;
};

function pose(i: number, k: number, thing?: Thing): Pose {
  const w = 2 * Math.PI * k / LOOP;
  if (i === 0) return {
    sit: true, hop: HOP, lean: .035 * Math.sin(w), blink: [10, 11, 44, 45, 82, 83].includes(k),
    arms: [[-1, 0, 0, -.25], [1, 0, 0, -.25]], hold: reading(k, thing),   // (the arms are drawn with the book)
  };
  const lean = .07 * Math.sin(2 * w + [0, 0, 1.7, 3.1, 4.4, 2.3][i]), blinking = (k + [0, 0, 17, 39, 61, 70][i]) % 48;
  const q: Pose = { sit: true, lean, blink: blinking === 4 || blinking === 5 };
  if (i === 1) {   // nods off, slowly, and wakes
    const d = ease(k, 14, 34) * (1 - ease(k, 50, 54));
    Object.assign(q, { lean: lean * (1 - d) - .15 * d, hop: -.15 * d + (52 <= k && k < 56 ? .1 : 0), blink: (18 <= k && k < 50) || [56, 57, 60, 61].includes(k), hold: snooze(k) });
  }
  if (i === 3 || i === 4) {   // delighted by the new page
    const a = ease(k, 72 + 2 * (i - 3), 78 + 2 * (i - 3)) * (1 - ease(k, 84, 92));
    if (a > 0 && i === 3) q.arms = [[-1, .15 + .15 * a, 0, -.3 + .55 * a], [1, .15 + .15 * a, 0, -.3 + .55 * a]];
    if (i === 4) Object.assign(q, { lean: lean + .09 * a, hop: .12 * Math.sin(Math.PI * ease(k, 74, 82)) });
  }
  return q;
}

export default {
  loop: LOOP,
  when: ["evening"],
  seats: SEATS,
  least: 2,
  pose,
  flat: [rug],
  stand: [{ x: 0, y: RY + .05, draw: stool }],
} satisfies Act;
