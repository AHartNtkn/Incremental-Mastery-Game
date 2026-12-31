/** Washing day: one pegs a little shirt on the line. The line is too high, so it bows down to their hands, and floats
 *  up again with the shirt when they let go; later they fetch it back and fold it away. Company plays peep behind the
 *  big sheet, legs showing all along. */
import type { Dot, Solids } from "../../../../../src/life/draw";
import type { Act, Arm, Face, Hold, Pose, Thing } from "../../../../../src/life/figure";
import { mod, smooth, span } from "../../../../../src/life/motion";
import { C45, line, px, round, type Spot } from "../../../../../src/life/pixels";

const LOOP = 96;
const SEATS: { x: number; y: number; face: Face }[] = [{ x: 2.5, y: -.14, face: 3 }, { x: -1.55, y: .57, face: 0 }];

// The line stands at y = 0, so that a column is a tenth of a unit and a row the height on screen.
const LEFT = -31, RIGHT = 30, HIGH = 16;   // the posts' columns; the line's row at its ends
const KNOT: Spot = [11, 15];           // right of this the line gives when pulled
const SPOT = 17, REST = 15;            // the shirt's middle column, and its top row when left hanging
const ROPE = "#6b4330", PEG = "#e4bd83", PEGDARK = "#8b5846";

const ease = (k: number, a: number, b: number) => smooth(span(k, a, b));
const bump = (k: number, a: number, b: number, c: number, d: number) => ease(k, a, b) - ease(k, c, d);

// ---- what hangs on it
const SHEET = ["wwwwwwwwwww",
               "wwwwwwwwwww",
               "wwwwwwwwwwd",
               "wwwwwwwwwwd",
               "wwwwwwwwwwd",
               "ppwwppwwppd",
               "wwppwwppwwd",
               "wwwwwwwwwwd",
               "wwwwwwwwwdd",
               "dwwwddwwwd."];
const SCARF = ["rrrrr",
               "ccccc",
               "rr.rr",
               "cc.cc",
               "rr.rr",
               "cc.cc",
               "rr.rr",
               "c.c..",
               "....."];
const MITTENS = [".ooo..ooo.",
                 ".bbb..bbb.",
                 "bbbb..bbbb",
                 "b.bb..bb.b",
                 ".bbb..bbb.",
                 "..b....b.."];
const SOCK = ["ccc...",
              "ggg...",
              "ggg...",
              "gyy...",
              "gyyg..",
              "ggggg.",
              ".ggggg",
              "..ddd."];
const SHIRT = ["lyyw.wyyd",
               "lyyywyyyd",
               "..yryry..",
               "..yrrry..",
               "..yyryy..",
               "..yyyyy..",
               "..ddddd.."];
const HALFWAY = ["yyyyy",
                 "yryry",
                 "yyryy",
                 "ddddd"];
const BUNDLE = [".lyy.",
                "lyryd",
                "ddddd"];
const INKS: Record<string, string> = {
  w: "#faf3e0", d: "#ac98c4", p: "#ee9aa6", r: "#d9483f", c: "#faf3e0", b: "#3f78c9", g: "#4aa35c", y: "#f9cc69", l: "#ffeea2", o: "#f4964c",
};

/** A thing hung from row `top` with its left at column c: the breeze swings it a pixel, the lower the more. */
function hung(rows: string[], c: number, top: number, k: number, y = 0, colours = INKS): Dot[] {
  // One gust a round, passing from left to right.
  const w = Math.sin(2 * Math.PI * k / 48 - c * .09), push = w > .6 ? 1 : w < -.6 ? -1 : 0;
  return rows.flatMap((row, j) => [...row].flatMap((q, i) => (q in colours ? [px(c + i + (j >= rows.length / 2 ? push : 0), top - j, colours[q], y)] : [])));
}
const peg = (c: number, row: number, y = 0): Dot[] => [px(c, row + 1, PEG, y), px(c, row, PEG, y), px(c, row - 1, PEGDARK, y)];
const rope = (pts: Spot[], y = 0): Dot[] => pts.slice(1).flatMap((b, i) => line(pts[i], b).map(([c, r]) => px(c, r, ROPE, y)));
/** The end of the line that gives: its height at the shirt is `top`, and the shirt's pegs hold it there. */
const loose = (top: number): Spot[] => [KNOT, [SPOT - 4, top], [SPOT + 4, top], [RIGHT, HIGH]];

/** Who has the line and shirt: the one pulling it down draws them, from their own hands. */
const pulling = (k: number) => (30 <= k && k < 64) || (72 <= k && k < 86);

function post(s: Solids, x: number, y: number) {
  s.box("wood", x + .05, y - .1, 0, .2, .2, 2.34); s.box("lightwood", x + .05, y - .13, 2.34, .3, .26, .12);
}
/** The far post is sorted behind whoever plays behind the sheet, so that it never crosses their face. */
const BACK = .71;
function farPost(s: Solids, _k: number, thing?: Thing) {
  if (!thing) post(s, LEFT / 10, -BACK);
}

function washing(s: Solids, k: number, thing?: Thing): Dot[] | void {
  if (thing) return;   // the upgrade's own line is already drawn at its building
  post(s, RIGHT / 10, 0);
  const m: Dot[] = rope([[LEFT, HIGH], [-8, 15], KNOT]);
  m.push(...hung(SHEET, -21, 15, k), ...peg(-20, 15), ...peg(-12, 15));
  m.push(...hung(SCARF, -9, 15, k));
  m.push(...hung(MITTENS, -4, 14, k), ...peg(-2, 15), ...peg(3, 15));
  m.push(...hung(SOCK, 7, 14, k), ...peg(8, 15));
  if (!pulling(k)) {
    const on = 64 <= k && k < 72, top = REST;
    m.push(...rope(on ? loose(top) : [KNOT, [SPOT, REST - 1], [RIGHT, HIGH]]));
    if (on) m.push(...hung(SHIRT, SPOT - 4, top - 1, k), ...peg(SPOT - 3, top), ...peg(SPOT + 3, top));
  }
  return m;
}

/** A wicker basket with a folded thing or two; the shirt lies on top when it is put away. */
function basket(s: Solids, k: number): Dot[] {
  s.box("card", 0, -.28, 0, .8, .56, .36);
  for (const y of [-.32, .22]) s.box("lightwood", 0, y, .34, .92, .1, .1);
  for (const q of [-1, 1]) { s.box("lightwood", q * .41, -.28, .34, .1, .56, .1); s.box("darkwood", q * .5, -.1, .28, .12, .2, .16); }
  s.ball("white", -.17, .02, .42, .2, .6); s.ball("pink", .18, .04, .42, .19, .6);
  if (k < 11 || k >= 91) s.ball("#f9cc69", .02, -.1, .47, .21, .65);
  const m: Dot[] = [];   // the weave, over and under
  for (let i = 0; i < 7; i++) for (let j = 0; j < 3; j++) if ((i + j) % 2 === 0) m.push([-.3 + .1 * i, -.29, .06 + .11 * j, "#8b5846"]);
  return m;
}

// ---- the one pegging
/** How far the line has come down to the hands. */
const pull = (k: number) => bump(k, 32, 40, 55, 63) + bump(k, 72, 78, 81, 86);
const tiptoe = (k: number) => bump(k, 37, 40, 54, 58) + bump(k, 75, 78, 82, 85);
const stoop = (k: number) => bump(k, 3, 9, 12, 18) + bump(k, 86, 90, 91, 95);
const pat = (k: number) => (48 <= k && k < 56 ? Math.sin(Math.PI * (k - 48) / 4) ** 2 : 0);

/** Is a dot behind the body? A rough look at each solid's box is enough for a rope. */
const hidden = (s: Solids, [x, y, z]: Dot) =>
  s.list.some((q) => x > q.lo[0] && x < q.hi[0] && (y + z) > q.lo[1] + q.lo[2] + .1 && (y + z) < q.hi[1] + q.hi[2] - .1 && q.lo[1] < y);

const washer = (k: number, at: { x: number; y: number }, hop: number, thing?: Thing): Hold => (s, body, hands) => {
  const facing = body.face === 0, reach = facing ? hands : [hands[1]];   // side on, it is the near hand that works
  const hx = reach.reduce((a, h) => a + h[0], 0) / reach.length, hy = Math.min(...reach.map((h) => h[1])), hz = reach.reduce((a, h) => a + h[2], 0) / reach.length;
  /** Where the hands are, in the line's columns and rows. */
  const col = round((at.x + hx) * 10), row = Math.floor((at.y + hy + hz + hop) * C45 * 10);
  /** A dot placed as for the line, moved into the resident's own picture. */
  const mine = (dots: Dot[]): Dot[] => dots.map(([x, y, z, c]): Dot => [x - at.x, y - at.y, z - hop, c]);
  const inHand = (dots: Dot[]) => {
    const fingers = reach.flatMap(([x, y, z]): Dot[] => [[x, y - .05, z, "#38343f"], [x + .1, y - .05, z, "#38343f"]]);
    return [...dots, ...fingers];
  };
  // With an upgrade's own line, the shirt never leaves the hands.
  const p = thing ? 0 : pull(k), up = row + 1;
  if (!thing && pulling(k)) {
    const top = round(REST + (up - REST) * p), mineNow = k < 56 || 78 <= k;
    // Pegged: on the line from the first peg until the hands take it back.
    const onLine = 42 <= k && k < 80;
    const m = mine(rope(loose(top))).filter((d) => !hidden(s, d));
    const sway = onLine ? k : 12;   // still while held
    const ripple = pat(k) > .5 ? 1 : 0;
    const shirtTop = k < 40 || k >= 80 ? up - 1 : top - 1;
    // From wherever this one's hands are to its place on the line, and back to them.
    const there = k < 64 ? ease(k, 30, 40) : 1 - ease(k, 80, 85), left = round(col - 4 + (SPOT - col) * there);
    m.push(...mine(hung(SHIRT, left + (k < 56 ? ripple : 0), shirtTop, sway)));
    if (42 <= k && k < 82) m.push(...mine(peg(SPOT - 3, top)));
    if (46 <= k && k < 80) m.push(...mine(peg(SPOT + 3, top)));
    return mineNow ? inHand(m) : m;
  }
  if (k < 11 || k >= 91 || (!thing && 64 <= k && k < 72)) return [];   // nothing in hand: in the basket, or up on the line
  // Out of the basket in a bundle, shaken open, and at the end folded up again.
  const front = (rows: string[], dy = 0, sway = 12) => mine(hung(rows, col - Math.floor(rows[0].length / 2), row + 1 + dy, sway, at.y + hy - .05));
  if (k < 19 || k >= 89) return inHand(front(BUNDLE));
  if (k >= 86) return inHand(front(HALFWAY));
  if (k < 21) return inHand(front(HALFWAY));
  // Two soft shakes, the hem flicking out.
  const flap = (23 <= k && k < 26) ? 6 : (27 <= k && k < 30) ? -6 : 12;
  return inHand(front(SHIRT, 0, flap === 12 ? 12 : flap > 6 ? 18 : -4));
};

const REACH: [number, number, number] = [.03, .42, .24];
function peggers(k: number, thing?: Thing): Pose {
  const face: Face = (19 <= k && k < 30) || (65 <= k && k < 71) ? 0 : 3;
  const d = stoop(k), high = thing ? bump(k, 30, 40, 81, 86) : bump(k, 30, 36, 56, 62) + bump(k, 72, 77, 81, 85), t = thing ? bump(k, 37, 40, 82, 85) : tiptoe(k);
  const full = !(k < 11 || k >= 91);
  // Hands: at the sides, down into the basket, out with the cloth, or up to the line.
  const mix = (a: number[], b: number[], u: number) => a.map((v, i) => v + (b[i] - v) * u) as [number, number, number];
  const down = [.08, .08, -.36], out = [0, .34, -.08], low = [.14, .3, -.36];
  // Empty handed again while the shirt is up on the line.
  const rest = full ? mix(out, down, thing ? 0 : bump(k, 55, 62, 71, 74)) : down;
  const now = mix(mix(rest, low, d), REACH, high);
  const arms: Arm[] = ([-1, 1] as const).map((q): Arm => {
    if (face === 0) return 65 <= k ? [q, .14, .06, -.32] : [q, -.02, .34, -.05 + (k === 24 || k === 28 ? .08 : 0)];
    // Side on, only the near hand (side 1) goes up to the line: the far one would wave about over its head.
    if (q === -1) return [q, .02, now[1] * .8, Math.min(now[2], -.2)];
    return [q, now[0], now[1], now[2] - .09 * pat(k)];
  });
  const at = { x: SEATS[0].x, y: SEATS[0].y }, hop = -.2 * d + .1 * t;
  const q: Pose = { face, arms, hop, blink: [8, 9, 67, 68].includes(k), lean: face === 0 && k >= 65 ? .08 * Math.sin(Math.PI * (k - 65) / 6) : 0 };
  q.hold = washer(k, at, hop, thing);
  return q;
}

// ---- the company: hidden behind the sheet (legs and, if tall, the top of them showing), peeping out
function peeper(k: number): Pose {
  const first = bump(k, 14, 20, 34, 40), boo = bump(k, 58, 62, 76, 82), out = Math.max(first, boo);
  const up = bump(k, 64, 67, 72, 76);
  const arms = ([-1, 1] as const).map((q): Arm => [q, .14 + .22 * up, .04, -.3 + .62 * up]);
  return {
    dx: -.95 * out, lean: -.13 * out,
    hop: -.24 * (1 - out) + .12 * (64 <= k && k < 72 ? Math.sin(Math.PI * (k - 64) / 8) : 0),
    arms, blink: [27, 28, 74, 75].includes(k) || mod(k - 90, LOOP) < 2,
  };
}

function pose(i: number, k: number, thing?: Thing): Pose {
  return i === 0 ? peggers(k, thing) : peeper(k);
}

export default {
  loop: LOOP,
  when: ["morning"],
  seats: SEATS,
  least: 1,
  pose,
  stand: [{ x: 0, y: BACK, draw: farPost }, { x: 0, y: 0, draw: washing }, { x: 1.6, y: -1.05, draw: basket }],
} satisfies Act;
