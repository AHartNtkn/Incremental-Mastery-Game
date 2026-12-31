import { draw, type Dot } from "../../../../../src/life/draw";
import type { Act, Arm, Body, Pose } from "../../../../../src/life/figure";
import { mod, smooth, span } from "../../../../../src/life/motion";
import { C45, px } from "../../../../../src/life/pixels";

// Leaning out of the window that is only drawn (buildings/gone.1, chalk-window.py): somebody behind it leans out to
// wave, finds that a drawn sill holds nobody up, windmills both arms, pulls back in and whistles.
//
// The window's lines are in front of them until they lean out: then all of them from the waist up is in front of it, and
// its sill, which only they are leaning on, sags under them. Columns here are counted from the window's middle and rows
// up from its bottom line, as chalk-window.png has them.

/** The window's rows from the top, its own colours, and its first column. */
const WINDOW = [
  "AAAAAAAAAAAAAA", "BCCCCCCCCCCCCB", "BCBBBBCCBBBBCB", "BB....BB....BB", "BB....BB....BB", "BCAAAACCAAAACB",
  "BCBBBBCCBBBBCB", "BB....BB....BB", "BB....BB....BB", "BCAAAACCAAAACB", "BCDDDDCCDDDDCB", "BBBBBBBBBBBBBB",
];
const CHALKS: Record<string, string> = { A: "#8b7cac", B: "#745f99", C: "#e6e3e3", D: "#faf3e0" };
const LEFT = -7;
/** The slate building.png has where the sill's three rows are, from the top: how far along each is dark, and lighter. */
const SLATE = [6, 5, 3].map((dark, i) => ({ dark, r: 2 - i }));
const slate = (c: number, r: number) => (c - LEFT < (SLATE.find((s) => s.r === r)?.dark ?? 0) ? "#132635" : "#2d514a");

/** Where they stand: this many pixels left of the window's middle, both eyes in its left panes and clear of the cat. */
const ASIDE = -3;
/** The radius of a resident's arm (figure.ts). */
const ARM = .075;
/** The seat is this many rows above the window's bottom line: far enough back that the chalk cat is in front. */
const BACK = 7;

/** Frame and value, eased from one to the next. */
type Way = [number, number][];
function on(way: Way, k: number) {
  const n = way.findIndex(([at]) => at > k);
  if (n < 1) return way[n ? way.length - 1 : 0][1];
  const [a, from] = way[n - 1], [b, to] = way[n];
  return from + (to - from) * smooth(span(k, a, b));
}

/** Out of the window: 0 behind it, 1 as far as a wave. */
const OUT: Way = [[18, 0], [28, 1], [102, 1], [112, 0]];
/** Pixels they come down as they come nearer, and further as the sill gives. */
const DOWN: Way = [[18, 0], [28, 2], [52, 2], [62, 5], [68, 3], [76, 6], [82, 3], [90, 6], [96, 4], [106, 0]];
/** How far the sill sags; it springs up past straight when they let go. */
const SAG: Way = [[50, 0], [62, 3], [68, 2], [76, 3], [82, 2], [90, 3], [98, 2], [103, -1], [107, 0]];
/** Pixels to the left, and the sway of their top. */
const ALONG: Way = [[18, 0], [28, -1], [58, -1], [66, -2], [74, 0], [82, -2], [90, 0], [98, -1], [108, 0]];
const SWAY: Way = [[18, 0], [28, -.06], [56, -.06], [64, -.15], [73, .11], [81, -.15], [89, .11], [96, -.08], [106, 0]];

const TEETER = [56, 98] as const, WHISTLE = [124, 156] as const;

function arms(k: number): Arm[] {
  if (k >= 30 && k < 52) return [[-1, .34 + .08 * Math.sin((k - 30) / 12 * 2 * Math.PI), 0, .37]];
  if (k >= TEETER[0] && k < TEETER[1]) {
    // Both round the same way, as the sails of a mill.
    const a = (k - TEETER[0]) / 11 * 2 * Math.PI, out = .35 + .15 * Math.cos(a), up = .4 * Math.sin(a);
    return [[-1, out, 0, -up], [1, out, 0, up]];
  }
  if (k >= TEETER[1] && k < 104) return [[-1, .3, 0, .2], [1, .3, 0, .2]];
  return [];
}

/** A quaver, its head at the lower left. */
const NOTE: [number, number][] = [[0, 0], [1, 0], [0, 1], [1, 1], [1, 2], [1, 3], [1, 4], [2, 4], [3, 3]];
function notes(k: number): Dot[] {
  return [WHISTLE[0], WHISTLE[0] + 16].flatMap((from, i): Dot[] => {
    const t = (k - from) / 20;
    if (t < 0 || t >= 1) return [];
    const c = Math.round(-10 - 2 * t - i + Math.sin(t * 5)), r = Math.round(8 + 9 * t);
    return NOTE.map(([x, y]) => px(c + x, r + y, t < .8 ? "#ffeea2" : "#c8c1c8"));
  });
}

function pose(_seat: number, k: number): Pose {
  const along = ASIDE + Math.round(on(ALONG, k)), teeter = k >= TEETER[0] && k < TEETER[1];
  return {
    dy: BACK / (10 * C45), dx: along / 10, lean: on(SWAY, k), arms: arms(k),
    blink: [10, 11, 116, 117, 134, 135, 136, 137, 138, 139, 160, 161].includes(k) || (k >= 30 && k < 33),
    // Every kind has its eyes at its own height, known only once it is built; `hop` is read after this.
    hold(s, p: Body): Dot[] {
      // Their feet are up on a slate floor behind a window: no shadow of theirs to draw.
      s.floor = [0, 0, 0, 0];
      const eye = p.eyeline ?? 1.2, list = s.list.slice();
      const front = Math.max(0, ...list.filter((q) => q.lo[2] <= eye && q.hi[2] >= eye).map((q) => -q.lo[1]));
      // How many rows above the feet the eyes are seen, and the rows the feet are lifted to bring them to the upper panes.
      const seen = Math.floor((eye - front) * 10 * C45), lift = 7 - BACK - seen - Math.round(on(DOWN, k));
      p.pose.hop = lift / (10 * C45);
      const own = draw((o) => { o.list = list; o.floor = [0, 0, 0, 0]; }, 44, 48, 38);
      const covers = (c: number, u: number) => u > -10 && u <= 37 && c >= -22 && c < 22 && own.data[((37 - u) * 44 + c + 22) * 4 + 3] === 255;
      /** Rows above the feet from which up they are in front of the window, once out. */
      const waist = on(OUT, k) >= .5 ? seen - 4 : Infinity;

      const sag = Math.round(on(SAG, k)), cells = new Map<string, [number, number, string, boolean]>();
      const give = (c: number) => Math.round(sag * Math.max(0, 1 - ((c + .5) / 7) ** 2));
      WINDOW.forEach((row, j) => [...row].forEach((v, i) => {
        const c = LEFT + i, r = WINDOW.length - 1 - j, d = r < 3 ? give(c) : 0;
        if (v === ".") return;
        cells.set(`${c},${r - d}`, [c, r - d, CHALKS[v], d !== 0]);
      }));
      // What the sagging sill has left bare.
      for (let c = LEFT; c < -LEFT; c++) for (let r = 0; r < 3; r++) {
        const key = `${c},${r}`;
        if (give(c) && !cells.has(key)) cells.set(key, [c, r, slate(c, r), true]);
      }
      // Black arms are lost against the slate: a line of chalk dust along their upper side, out past the body.
      const limbs = draw((o) => { o.list = list.filter((q) => q.kind === "ball" && q.r === ARM); o.floor = [0, 0, 0, 0]; }, 44, 48, 38);
      const limb = (c: number, u: number) => u > -10 && u <= 37 && c >= -22 && c < 22 && limbs.data[((37 - u) * 44 + c + 22) * 4 + 3] === 255;
      const rim: Dot[] = [];
      if (arms(k).length) for (let c = -15; c <= 15; c++) for (let u = -9; u <= 37; u++)
        if (!covers(c, u) && [[0, -1], [1, 0]].some(([i, j]) => limb(c + i, u + j))) rim.push(px(c, u, "#b0d3db"));
      const dots: Dot[] = [...rim];
      for (const [c, r, colour, moved] of cells.values()) {
        const x = c - along, u = r - BACK - lift, body = covers(x, u);
        // Out of the window, an arm is in front of all of it, however low.
        if (body ? u < waist && !(waist < Infinity && limb(x, u)) : moved) dots.push(px(x, u, colour));
      }
      // Mouth: round in fright, small and pursed to whistle.
      const at = seen - 2, open = teeter || (k >= WHISTLE[0] && k < WHISTLE[1]);
      if (open && p.face === 0) for (const c of [-1, 0]) for (const u of teeter ? [at, at - 1] : [at]) {
        const [wc, wr] = [c + along, u + BACK + lift];
        if (covers(c, u) && (u >= waist || !cells.has(`${wc},${wr}`))) dots.push(px(c, u, "#0d021e"));
      }
      // Notes stay where they are in the window, whoever is whistling.
      for (const [x, y, z, colour] of notes(k)) dots.push([x - along / 10, y, z - (BACK + lift) / (10 * C45), colour]);
      return dots;
    },
  };
}

export default {
  loop: 168,
  when: [],
  seats: [{ x: 0, y: 0, face: 0 }],
  least: 1,
  pose,
} satisfies Act;
