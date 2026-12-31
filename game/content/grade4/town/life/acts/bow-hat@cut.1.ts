import { draw, type Dot, type Solids } from "../../../../../src/life/draw";
import type { Act, Body, Pose } from "../../../../../src/life/figure";
import { px, stamp } from "../../../../../src/life/pixels";

// The bow hat on the Snip Shop's right reel (buildings/cut.1, bows.py): the great bow wobbles, two eyes and a brow come up
// behind it, look about and duck; then somebody rises underneath it and wears it as an enormous hat. Chin up, a slow look
// down one side of their nose and the other, a small gracious wave. The hat slides over their eyes, they push it up with one
// finger, down it comes over the whole face, two hands feel about for the way out, and they sink away, still waving.
//
// Nothing of whoever it is is drawn as usual (as peek@gone.1.ts does it): their own body is drawn aside and what shows of it
// is put back pixel by pixel, between the reel's top and the bow. Columns count from the seat, rows upward from it.

// The bow's own pixels in bows.png, its top left one at column -12, row 6 (image columns 178 to 201, rows 56 to 71), and
// what building.png has in their place and in the bow's shadow: the reel's bare top, which right-reel.png leaves as it is.
// Where nothing is there, the pixel is over the town's ground, which is never copied: the reel's top is drawn a little
// fuller there (`PATCH`), so that none of the bow is left behind.
const BOW = [
  "........................",
  "......aaa......aaa......",
  "....aabbbaa..aabbbaa....",
  "...abbbbbbcdabbbbbbcd...",
  "..abbbbbbbccbbbbbbbccd..",
  "..abbbbbbbccbbbbbbbccd..",
  "..abbbbbbbccbbbbbbbccd..",
  "..abbbbbbcceebbbbbccfd..",
  "...abbbbcceeeebbbcccdg..",
  "...acccccfeeehccccffdg..",
  "....dddddeeeehiddddd.g..",
  ".........jhhhik.........",
  ".........ihhill.........",
  "........................",
  "........................",
  "........................",
];
const BOW_INKS = { a: "#83364f", b: "#eeada4", c: "#d89898", d: "#4d2b73", e: "#e16052", f: "#b47a8f", g: "#4c3d48", h: "#c34a48", i: "#9e3443", j: "#6f0f32", k: "#4e0632", l: "#7c2938" };
const BARE = [
  "........................",
  "........................",
  ".........aaaaaa.........",
  "...b..aaaccccccaaa......",
  "..db.ecccccccccccca.....",
  "..ddaccccccccccccccea...",
  "..ddcccccccccccccccfa...",
  "..ddcccccccccccccccfca..",
  "...dfffffffffffffffgfe..",
  "...hccccccccccccccccca..",
  "....ccccccccccccccccci..",
  "....ccccccccccccfffff...",
  "....ccccccccccccccccc...",
  ".....cccccccccccccc.....",
  ".....ccffccccccccc......",
  ".......ffffffffff.......",
];
const BARE_INKS = { a: "#8b5846", b: "#926e83", c: "#e4bd83", d: "#faf3e0", e: "#724f40", f: "#d7ae76", g: "#c39d63", h: "#c8c1c8", i: "#8d7165" };

const LEFT = -12, TOP = 6;
/** The reel's wood and its far edge where the bow was and the picture behind has nothing. */
const PATCH = BOW.flatMap((row, j) => [...row].flatMap((q, i): Dot[] =>
  q === "." || BARE[j][i] !== "." ? [] : [px(LEFT + i, TOP - j, (BOW[j - 1]?.[i] ?? ".") === "." ? BARE_INKS.a : BARE_INKS.c)]));
/** The hat's rows above its place when it is properly on. */
const ON = 9;
/** Rows below this are down inside the reel. */
const CUT = -7;
/** Lifted this far, the body's own picture is out of its own. */
const GONE = 100;
const INK = "#0d021e", LIMB = "#38343f", SHADE = "#724f40", MOUTH = "#6f0f32";

/** Frame and value, eased from one to the next. */
type Way = [number, number][];
const ease = (t: number) => t * t * (3 - 2 * t);
function on(way: Way, k: number) {
  const n = way.findIndex(([at]) => at > k);
  if (n < 1) return way[n ? way.length - 1 : 0][1];
  const [a, from] = way[n - 1], [b, to] = way[n];
  return from + (to - from) * ease((k - a) / (b - a));
}
const at = (way: Way, k: number) => Math.round(on(way, k));

/** The row of their eyes: up behind the bow and down again, then up under it, and at the last away. */
const EYES: Way = [[30, -10], [42, 8], [72, 8], [80, -10], [92, -10], [108, -2], [248, -2], [280, -12]];
/** While the eyes are below this frame they are behind the bow; after it, under it. */
const UNDER = 86;
/** Where the hat sits once it is on: it slides over the eyes, is pushed up, slips right down, and settles home. */
const HAT: Way = [[174, ON], [183, 4], [193, 4], [200, ON], [208, ON], [216, 1], [252, 1], [280, 0]];
/** The bow's own wobble, before anyone and before the hat rises: columns aside. */
const WOBBLE: Way = [[10, 0], [14, -1], [18, 1], [22, -1], [26, 1], [30, 0], [84, 0], [87, -1], [90, 1], [93, 0]];
/** Columns their face is turned: one slow look to each side. */
const TURN: Way = [[128, 0], [134, -2], [141, -2], [151, 2], [157, 2], [163, 0]];

/** Their own body from the front, by the column and the rows above its eyes. Without its legs, and drawn on downward
 *  from its foot, so that nobody short shows their shoes for a chin or ends in mid air. */
function body(s: Solids, p: Body) {
  const eye = p.eyeline ?? 1.3, list = s.list.filter((q) => q.colour !== LIMB || q.lo[2] > eye - .3);
  const front = Math.max(0, ...list.filter((q) => q.lo[2] <= eye && q.hi[2] >= eye).map((q) => -q.lo[1]));
  const own = draw((o) => { o.list = list; }, 44, 48, 38), level = Math.floor((eye - front) * 10 * Math.SQRT1_2);
  const pixel = (c: number, r: number): string | undefined => {
    const j = 37 - (r + level), i = (j * 44 + 22 + c) * 4;
    if (j < 0 || j >= 48 || own.data[i + 3] < 255) return;
    return "#" + [0, 1, 2].map((n) => own.data[i + n].toString(16).padStart(2, "0")).join("");
  };
  return (c: number, r: number): string | undefined => {
    if (c < -8 || c > 7) return;
    const here = pixel(c, r);
    if (here || r >= 0) return here;
    for (let up = r + 1; up <= 0; up++) if (pixel(c, up)) return pixel(c, up + 1) ?? pixel(c, up);
  };
}

type Marks = Map<string, string>;
const put = (m: Marks, c: number, r: number, colour: string) => m.set(`${c},${r}`, colour);

/** The highest row of the bow in its place, by column: what is behind it shows only above that. */
const crest = new Map<number, number>();
BOW.forEach((row, j) => [...row].forEach((q, i) => { if (q !== "." && !crest.has(LEFT + i)) crest.set(LEFT + i, TOP - j); }));

function face(m: Marks, own: ReturnType<typeof body>, k: number, eye: number, lift: number) {
  const behind = k < UNDER, turn = at(TURN, k);
  // Behind the bow, only what is over its crest; under it, only what is below its brim, which comes down with them at last.
  const brim = k < 214 ? lift - 1 : -4 + Math.round(Math.min(0, eye + 2) / 2);
  const shows = (c: number, r: number) => r >= CUT && (behind ? r > (crest.get(c) ?? 0) : r <= brim);
  const dot = (c: number, r: number, colour: string) => { if (shows(c, r)) put(m, c, r, colour); };
  for (let c = -9; c <= 9; c++) for (let r = CUT; r <= eye + 14; r++) {
    const colour = own(c - (turn > 0 ? 1 : turn < 0 ? -1 : 0), r - eye);
    if (colour) dot(c, r, colour);
  }
  // The rim of where they come up, so that they are in the reel and not cut off.
  if (!behind) for (let c = -9; c <= 9; c++) if (m.has(`${c},${CUT}`)) put(m, c, CUT - 1, SHADE);

  if (k >= 214) return;
  // Looking about from behind the bow; then grandly shut; open again for the hat's mischief.
  const look = behind ? (k >= 48 && k < 57 ? -1 : k >= 58 && k < 68 ? 1 : 0) : 0;
  const blink = [45, 46, 70, 71, 111, 112, 166, 167, 204, 205].includes(k);
  const proud = k >= 116 && k < 164;
  for (const [c, q] of [[-3, -1], [2, 1]]) {
    const X = c + turn + look;
    if (blink) dot(X, eye, INK);
    // Looking down their nose: each eye a little lid, flat.
    else if (proud) { dot(X, eye, INK); dot(X + q, eye, INK); }
    else { const up = k >= 188 && k < 200 ? 1 : 0; dot(X + up, eye + up, INK); dot(X + up, eye + 1 + up, INK); }
    // One brow always a row higher than the other: somebody very superior.
    const up = q > 0 ? 1 : 0, lift = behind && k >= 62 && k < 70 && q > 0 ? 1 : 0;
    for (const i of [0, q]) dot(c + turn + i, eye + 3 + up + lift, INK);
  }
  if (behind) return;
  // A small pleased mouth, high at one corner; round with surprise when the hat comes down.
  const oh = (k >= 176 && k < 196) || k >= 210;
  for (const [i, j] of oh ? [[-1, -3], [0, -3], [-1, -4], [0, -4]] : [[-1, -3], [0, -3], [1, -2]]) dot(i + turn, eye + j, MOUTH);
}

/** A mitten at (c, r), its thumb toward the middle, on a short arm out from under the bow. */
function hand(m: Marks, side: -1 | 1, c: number, r: number) {
  const fc = side < 0 ? -8 : 7, fr = -5, n = Math.max(Math.abs(c - fc), Math.abs(r - fr), 1);
  const dot = (x: number, y: number) => { if (y >= CUT) put(m, x, y, LIMB); };
  for (let i = 0; i <= n; i++) dot(Math.round(fc + ((c - fc) * i) / n), Math.round(fr + ((r - fr) * i) / n));
  for (const [i, j] of [[0, 0], [1, 0], [-1, 1], [0, 1], [1, 1], [2, 1], [0, 2], [1, 2], [2, 2], [0, 3], [1, 3]]) dot(c + i * side, r + j);
}

function scene(s: Solids, p: Body, k: number): Dot[] {
  const eye = at(EYES, k), shift = at(WOBBLE, k);
  // The hat rides on their head on the way up, and afterwards has a will of its own.
  const lift = k < UNDER ? 0 : k < 174 ? Math.max(0, ON + Math.min(0, eye + 2)) + (k >= 116 && k < 164 ? 1 : 0) : at(HAT, k);
  const moved = lift > 0 || shift !== 0;
  const dots: Dot[] = moved ? [...stamp(BARE, BARE_INKS, LEFT, TOP), ...PATCH] : [];
  const m: Marks = new Map();
  if (eye > -10 || (k >= UNDER && k < 280)) face(m, body(s, p), k, eye, lift);
  dots.push(...[...m].map(([key, colour]) => { const [c, r] = key.split(",").map(Number); return px(c, r, colour); }));
  if (!moved && !m.size) return dots;

  // Wobbling, one side of the bow dips as the other rises.
  BOW.forEach((row, j) => [...row].forEach((q, i) => {
    if (q === ".") return;
    const c = LEFT + i, tip = shift && !lift && Math.abs(c) > 4 ? (Math.sign(c) === shift ? -1 : 1) : 0;
    dots.push(px(c + shift, TOP - j + lift + tip, BOW_INKS[q as keyof typeof BOW_INKS]));
  }));

  const hands: Marks = new Map();
  // A gracious wave, hardly more than the wrist.
  if (k >= 162 && k < 176) {
    const up = at([[162, -9], [166, 0], [172, 0], [176, -9]], k);
    hand(hands, 1, 9 + (Math.floor(k / 3) % 2), up);
  }
  // One finger, under the brim, and up it goes.
  if (k >= 184 && k < 205) {
    const rise = at([[184, -8], [192, 0], [201, 0], [205, -8]], k), tip = lift - 3 + rise;
    for (const [i, j] of [[0, 0], [0, -1], [0, -2], [0, -3], [0, -4], [0, -5], [1, -4], [2, -4], [0, -6], [1, -5], [2, -5], [1, -6], [2, -6]]) if (tip + j >= CUT) put(hands, 5 + i, tip + j, LIMB);
  }
  // Both hands out at its sides, patting about; then down they all go, one still waving.
  if (k >= 218 && k < 280) {
    for (const q of [-1, 1] as const) {
      const out = at([[218, 6], [225, 12], [248, 12], [256, q < 0 ? 8 : 12]], k), sinking = Math.min(0, eye);
      const feel = k < 248 ? [0, 2, 3, 1][Math.floor((k + (q < 0 ? 0 : 9)) / 5) % 4] : 0;
      const wave = q > 0 && k >= 248 ? Math.floor(k / 4) % 2 : 0;
      const r = (q > 0 && k >= 248 ? 0 : -3) + feel + sinking;
      if (r >= CUT - 1) hand(hands, q, (q < 0 ? -out - 1 : out) + wave + (feel > 1 ? -q : 0), r);
    }
  }
  return [...dots, ...[...hands].map(([key, colour]) => { const [c, r] = key.split(",").map(Number); return px(c, r, colour); })];
}

function wearer(k: number): Pose {
  return {
    // Every kind is built differently, and known only once it is: then all of it goes, and this picture comes instead.
    hold(s, p) {
      const shown = scene(s, p, k);
      s.list.length = 0;
      p.pose.hop = GONE;
      return shown.map(([x, y, z, colour]): Dot => [x, y, z - GONE, colour]);
    },
  };
}

export default {
  loop: 288,
  when: [],
  seats: [{ x: 0, y: 0, face: 0 }],
  least: 1,
  pose: (_, k) => wearer(k),
} satisfies Act;
