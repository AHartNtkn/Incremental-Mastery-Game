/** The shaving race. Two riders wave to each other from the little hatches, count three, two, one, and swoop down the
 *  two curls of shaving, bend for bend, on to their mats at the very same moment. Each is sure of having won. In they go
 *  at the big door, out again at the hatches, and this time the one on the right is off on two. The other is outraged,
 *  and goes after; the cheat stops to wave at the last bend and is beaten by a nose.
 *
 *  The curly worm of the right-hand hatch (curl-up@lowest.2.ts) is drawn here too, behind whoever stands there: it ducks
 *  as they come out, and comes right out on its landing to watch them go.
 *
 *  The middle of the act is the building's (x 0, y 0), at the height of the landings' own (z 6.79). Everyone is placed
 *  by where they are seen on the screen: H, their depth and height together, as building.py and slide-*.py give them. */
import { draw, type Dot, type Solids } from "../../../../../src/life/draw";
import type { Act, Arm, Face, Pose } from "../../../../../src/life/figure";
import { mod, span, swing } from "../../../../../src/life/motion";
import { C45, px } from "../../../../../src/life/pixels";
import { curlDepth, curlUp, X as CURL_X, type CurlPose } from "./curl-up@lowest.2";

const LOOP = 384;
const ease = (k: number, a: number, b: number) => swing(span(k, a, b));
const mix = (a: number, b: number, t: number) => a + (b - a) * t;
const within = (k: number, a: number, b: number) => k >= a && k < b;
const PIXEL = .1414, TOP = 6.79, PER = 10 * C45;

/** Seat 0 is at the left hatch, seat 1 at the right. */
const SIDE = [-1, 1];
const SEATS = [{ x: -3.3, y: 1.6, face: 0 as Face }, { x: 3.3, y: 1.6, face: 0 as Face }];

/** The middle of slide i's ribbon, f of the way down, as it is seen (slide-left.py, slide-right.py). */
function course(i: number, f: number): [x: number, H: number] {
  const t = Math.min(1, Math.max(0, f));
  return [SIDE[i] * (3.74 - .4 * Math.cos(3 * Math.PI * t)), 1.6 - 3 * t + .14 + (TOP - .14) * (1 - t) ** 1.2];
}
/** Where one stands on the landing, on the mat, and at the door. */
const HATCH = (i: number) => course(i, 0);
const MAT = (i: number): [number, number] => [SIDE[i] * 4.1, -1.5];
const DOOR: [number, number] = [0, 1 / (10 * C45)];

/** Someone seen at (x, H). Up on the building, where their shadow would hang in the air, or sitting with legs
 *  out ahead, which the cut that loses the shadow would take off: both are lifted clear of it and moved down as far. */
function at(i: number, [x, H]: [number, number], pose: Pose): Pose {
  const hop = pose.sit ? 1 : PIXEL, down = pose.sit || H > 1 ? PIXEL : 0, lift = down ? hop : 0;
  return { ...pose, dx: x - SEATS[i].x, dy: H - TOP - SEATS[i].y - (lift - down), hop: (pose.hop ?? 0) + lift, sunk: down };
}

// ---- the two races: how far down each slide its rider is
/** Race one: both the same, gathering speed, and a little slower round each bend. */
const GO = 62, DOWN_AT = 122;
function first(k: number) {
  const t = span(k, GO, DOWN_AT);
  return .5 * t + .5 * swing(t) - .022 * Math.sin(6 * Math.PI * t);
}
/** Race two, as [frame, how far down]: the cheat is off early and dawdles to wave; the other never stops. */
const CHEAT: [number, number][] = [[232, 0], [240, .07], [252, .34], [264, .58], [272, .67], [282, .72], [290, .8], [298, .93], [304, 1]];
const HONEST: [number, number][] = [[254, 0], [262, .09], [274, .38], [286, .72], [298, 1]];
function along(path: [number, number][], k: number) {
  if (k <= path[0][0]) return 0;
  for (let n = 1; n < path.length; n++) if (k < path[n][0]) return mix(path[n - 1][1], path[n][1], span(k, path[n - 1][0], path[n][0]));
  return 1;
}
/** How far down rider i is while sliding at frame k, or undefined when not. */
function riding(i: number, k: number): number | undefined {
  if (within(k, GO - 4, DOWN_AT + 10)) return Math.max(0, first(Math.min(k, DOWN_AT)));
  const [from, to] = i ? [232, 334] : [254, 334];
  if (within(k, from, to)) return along(i ? CHEAT : HONEST, k);
}

// ---- arms
const HANG: Arm[] = [[-1, .06, 0, -.32], [1, .06, 0, -.32]];
const OUT: Arm[] = [[-1, .34, .1, .02], [1, .34, .1, .02]];
const UP: Arm[] = [[-1, .2, .05, .5], [1, .2, .05, .5]];
/** One arm waving on the side q, the other down. */
const wave = (q: -1 | 1, k: number): Arm[] => [[q === 1 ? -1 : 1, .06, 0, -.32], [q, .34 + .1 * Math.sin(k * Math.PI / 4), .05, .3 - .06 * Math.sin(k * Math.PI / 4)]];
/** Toward the other one: seat 0 looks right, seat 1 left. */
const toward = (i: number): Face => (i ? 3 : 1);
const inward = (i: number): -1 | 1 => (i ? -1 : 1);

/** Sliding: sat in the trough, arms out, leaning into the way they are going. */
function slide(i: number, f: number, k: number, more: Partial<Pose> = {}): Pose {
  const lean = .13 * SIDE[i] * Math.sin(3 * Math.PI * f);
  return at(i, course(i, f), { sit: true, face: 0, lean, arms: f > .02 ? OUT : HANG, ...more });
}
/** A bump on the mat, t frames after landing. */
const bumped = (t: number) => (t >= 0 && t < 8 ? .25 * Math.sin(Math.PI * t / 8) : 0);

// ---- going in at the door and coming out at the hatches. In an opening they are only ever seen through it: their own
// picture is taken out of theirs and put back pixel by pixel where the opening shows it (as peekaboo@round.1.ts does)
/** [first column, past the last, first row, past the last], in the building's own pixels: the doorway of building.py's
 *  door and red-door.py's, and each hatch's dark (slide-left.py, slide-right.py). */
type Opening = [number, number, number, number];
const DOORWAY: Opening = [-6, 6, 0, 11];
const HATCHES: Opening[] = [[-34, -27, 63, 68], [27, 34, 63, 68]];
const DARK = [0x23, 0x08, 0x20], INK = "#2b2140";
/** Lifted this far, their own picture is out of theirs. */
const AWAY = 100;

/** Someone standing with their feet at pixel (col, row), seen only within `open`, `dim` 0 (their own colours) to 1 (all
 *  dark). With `eyesAt`, they are raised or lowered so that their eyes come at that row, whatever their height. */
function peek(open: Opening, col: number, row: number, i: number, face: Face, dim: number, eyesAt?: number, step?: number): Pose {
  return at(i, [col / 10, row / PER], {
    face, step,
    hold: (s: Solids, p) => {
      const list = s.list.slice(), eye = p.eyeline ?? 1.1;
      const front = Math.max(0, ...list.filter((q) => q.lo[2] <= eye && q.hi[2] >= eye).map((q) => -q.lo[1]));
      for (const q of list) q.colour = "#" + [1, 3, 5].map((c, n) => Math.round(mix(parseInt(q.colour.slice(c, c + 2), 16), DARK[n], dim)).toString(16).padStart(2, "0")).join("");
      const own = draw((o) => { o.list = list; }, 44, 48, 38);
      const eyes = Math.floor((eye - front) * PER), shift = eyesAt === undefined ? 0 : eyesAt - row - eyes;
      const dots: Dot[] = [];
      const put = (c: number, r: number, colour: string) => {
        const C = col + c, R = row + shift + r;
        if (C >= open[0] && C < open[1] && R >= open[2] && R < open[3]) dots.push([(c + .5) / 10, 0, (r + shift + .5) / PER - AWAY, colour]);
      };
      for (let j = 0; j < 38 + 6; j++) for (let x = 0; x < 44; x++) {
        const from = (j * 44 + x) * 4;
        if (own.data[from + 3] === 255) put(x - 22, 37 - j, "#" + [0, 1, 2].map((n) => own.data[from + n].toString(16).padStart(2, "0")).join(""));
      }
      if (face !== 2) for (const c of [-2, 1]) for (const up of [0, 1]) put(c, eyes + up, INK);
      s.list.length = 0;
      p.pose.hop = AWAY;
      return dots;
    },
  });
}
const GONE: Pose = { sunk: 9, dx: 0, dy: 0 };

/** From (a) to (b) on foot, t from 0 to 1. */
function walk(i: number, a: [number, number], b: [number, number], t: number, k: number): Pose {
  const u = swing(t), going = t > 0 && t < 1, dir = b[0] > a[0] ? 1 : 3;
  return at(i, [mix(a[0], b[0], u), mix(a[1], b[1], u)], { face: (going ? dir : 2) as Face, step: going ? Math.floor(k / 3) % 4 : undefined, arms: going ? undefined : HANG });
}
/** In at the door, from the mat: walks from `a`, on the threshold by `b`, then up into the doorway and its shadow. */
function goIn(i: number, k: number, a: number, b: number): Pose {
  if (k < b) return walk(i, MAT(i), DOOR, span(k, a, b), k);
  if (k >= b + 8) return GONE;
  const t = span(k, b, b + 8);
  return peek(DOORWAY, 0, 1 + Math.round(3 * t), i, 2, .1 + .65 * t, undefined, Math.floor(k / 3) % 4);
}
/** Out at the hatch, from frame a: eyes in its dark, then the whole face in the light of it, then out on the landing. */
function comeOut(i: number, k: number, a: number): Pose {
  if (k < a) return GONE;
  if (k < a + 8) return peek(HATCHES[i], i ? 30 : -31, 59, i, 0, .65 * (1 - ease(k, a + 1, a + 7)), 65);
  return at(i, HATCH(i), { face: 0, arms: HANG });
}

// ---- little marks
/** "I won!": a gold star twinkling over the head. */
const star = (n: number): Pose["hold"] => (_s, body) => {
  const r = Math.round(((body.eyeline ?? 1.1) + .75) * PER) + 2;
  return (n % 2 ? [".....", "..g..", ".gwg.", "..g..", "....."] : ["..g..", "..g..", "ggwgg", ".ggg.", ".g.g."]).flatMap((row, j) =>
    [...row].flatMap((ch, c): Dot[] => (ch === "." ? [] : [px(c - 3, r + 4 - j, ch === "w" ? "#faf3e0" : "#f9cc69")])));
};
/** A red burst of temper, beside and above the head. */
const cross = (q: -1 | 1, n: number): Pose["hold"] => (_s, body) => {
  const c = q * 7 - 2, r = Math.round(((body.eyeline ?? 1.1) + .25) * PER) + n;
  return ["rr.rr", ".....", "rr.rr", ".r.r."].flatMap((row, j) => [...row].flatMap((ch, i): Dot[] => (ch === "r" ? [px(c + i, r + 4 - j, "#c34a48")] : [])));
};

function pose(i: number, k: number): Pose {
  const home = HATCH(i), blink = (i ? [4, 5, 44, 45, 170, 171, 225, 226, 352, 353] : [14, 15, 52, 53, 158, 159, 214, 215, 340, 341]).includes(k);
  const stand = (more: Pose = {}): Pose => at(i, home, { face: 0, arms: HANG, blink, ...more });

  // Waves, and the count: a bob to each number.
  if (k < 6) return stand();
  if (k < 27) return stand({ arms: wave(inward(i), k), lean: .06 * inward(i), face: 0, blink: k >= 18 && k < 21 });
  if (k < 56) return stand({ hop: within(k % 10, 0, 4) && k >= 30 ? .14 : 0, arms: [[-1, .16, .2, -.16], [1, .16, .2, -.16]] });
  if (k < GO - 4) return stand();

  // Race one.
  if (k < DOWN_AT) return slide(i, Math.max(0, first(k)), k, { blink: false });
  if (k < 134) return slide(i, 1, k, { hop: bumped(k - DOWN_AT), arms: OUT, lean: 0 });
  // Each is sure of having won.
  if (k < 152) return at(i, MAT(i), { face: 0, arms: UP, blink: k >= 137, hold: star(Math.floor(k / 4)), hop: within(k, 135, 140) || within(k, 143, 148) ? .22 : 0 });
  // Looks round at the other. What? Shakes a head.
  if (k < 166) {
    const shake = k >= 159 ? .07 * Math.sin((k - 159) * Math.PI / 3) : 0;
    return at(i, MAT(i), { face: toward(i), arms: k < 156 ? UP : HANG, lean: shake, blink });
  }
  // In they go, one after the other.
  if (k < 204) return i ? goIn(1, k, 174, 190) : goIn(0, k, 165, 178);

  // Round two.
  if (k < 218) return comeOut(i, k, 204);
  // Three... two...
  const beat = (within(k, 220, 224) || within(k, 230, 234)) ? .14 : 0, ready: Arm[] = [[-1, .16, .2, -.16], [1, .16, .2, -.16]];
  if (i === 1) {
    if (k < 230) return stand({ hop: beat, arms: ready });
    if (k < 232) return slide(1, 0, k);
    if (k < 304) {
      const f = along(CHEAT, k), smug = within(k, 265, 286);
      return slide(1, f, k, smug ? { arms: wave(-1, k), blink: true, lean: -.08 } : { blink: k >= 298 });
    }
    if (k < 314) return slide(1, 1, k, { hop: bumped(k - 304), lean: 0, blink: k >= 308 });
    // Beaten: stands there, head on one side, and peeps at the winner.
    if (k < 344) return at(1, MAT(1), { face: k < 332 ? 0 : 3, arms: HANG, lean: k < 340 ? .11 * ease(k, 314, 320) : .11 * (1 - ease(k, 340, 344)), blink: within(k, 314, 330) });
    if (k < 372) return goIn(1, k, 347, 364);
  } else {
    if (k < 232) return stand({ hop: beat, arms: ready });
    // Off on two! Looks, looks again, and shakes both fists.
    if (k < 236) return stand({ face: 0 });
    if (k < 250) {
      const up = Math.floor((k - 236) / 3) % 2;
      return stand({ face: k < 239 ? 1 : 0, blink: false, hop: k >= 239 && up ? .18 : 0, lean: k >= 239 ? (up ? .07 : -.07) : 0, arms: k < 239 ? HANG : up ? [[-1, .3, .1, .44], [1, .3, .1, .2]] : [[-1, .3, .1, .2], [1, .3, .1, .44]], hold: k >= 239 ? cross(1, up) : undefined });
    }
    if (k < 254) return slide(0, 0, k);
    if (k < 298) return slide(0, along(HONEST, k), k, { arms: OUT, blink: false });
    if (k < 308) return slide(0, 1, k, { hop: bumped(k - 298), lean: 0 });
    // By a nose!
    if (k < 332) return at(0, MAT(0), { face: 0, arms: UP, blink: k >= 312, hold: star(Math.floor(k / 4)), hop: (within(k, 310, 316) || within(k, 320, 326)) ? .24 : 0, lean: k >= 326 ? .06 : 0 });
    if (k < 344) return at(0, MAT(0), { face: 1, arms: [[-1, .06, 0, -.32], [1, .4, .1, .18]], blink: within(k, 338, 341) });
    if (k < 372) return goIn(0, k, 342, 354);
  }
  if (k < 383) return comeOut(i, k, 371 + 3 * i);
  return stand();
}

// ---- the slide again, in front of whoever is in the trough: pixels copied from slide-left.png and slide-right.png, each
// row (from 8 pixels under the ground's line up to 56 above it) "first column, colours"
const INKS: Record<string, string> = { a: "#6f0f32", b: "#e16052", c: "#c34a48", d: "#7c2938", e: "#f9cc69", f: "#c39d63", g: "#724f40", h: "#9e3443", i: "#3a2532", j: "#4e0632", k: "#a57c5f", l: "#d57c47", m: "#4c3d48", n: "#8d7165", o: "#8b5846", p: "#b09078", q: "#5e3b32", r: "#a48976", s: "#4e2c2f" };
const RAILS = [
  "-49 abcdeeeeeeeefg,-48 bcbeeeeeeeeff,-48 bhdeeeeeeeefg,-48 abcdeeeeeeeefi,-47 bcheeeeeeeefg,-47 dcdheeeeeeeefi,-46 acheeeeeeeeffi,-45 bcheeeeeeeefi,-45 dabheeeeeeeefi,-43 jdeeeeeeeefg,-43 bcdeeeeeeeefi,-43 bbheeeeeeeeffi,-42 cbheeeeeeeefi,-42 acheeeeeeeefg,-42 abcdeeeeeeeefi,-41 bcbeeeeeeeefg,-41 abbeeeeeeeeeg,-41 acheeeeeeeeeg,-41 bbceeeeeeeeeg,-41 dbceeeeeeeeeg,-40 dbeeeeeeeeeg,-41 acdeeeeeeeeeg,-41 bbheeeeeeeekg,-42 abbheeeeeeeefg,-41 dbeeeeeeeeeg,-43 aahbeeeeeeeelg,-43 abcbeeeeeeeefg,-43 dbceeeeeeeelg,-43 abbeeeeeeeefg,-45 aadbeeeeeeeefg,-45 bbcbeeeeeeeeg,-45 dbceeeeeeeefg,-45 dcbeeeeeeeeg,-47 ajdbeeeeeeeelg,-47 bbhbeeeeeeeegm,-47 bbceeeeeeeelgm,-47 acbeeeeeeeefgm,-48 jdbeeeeeeeeeggi,-48 bcdeeeeeeeelgni,-49 dbbheeeeeeeefgn,-49 abcbeeeeeeeegnn,-48 jbeeeeeeeeegnn,-49 acheeeeeeeeegnn,-49 bbceeeeeeeeegnn,-49 ddcbeeeeeeeefig,-47 dbeeeeeeeefgn,-48 ahdeeeeeeeefgom,-48 bbheeeeeeeeegm,-48 bbcheeeeeeeefi,-47 abbeeeeeeeefg,-46 jdeeeeeeeeefi,-46 bcheeeeeeeefi,-46 bbheeeeeeeeefi,-45 abheeeeeeeefi,-44 dbeeeeeeeeefi,-44 ccdeeeeeeeefi,-44 bbheeeeeeeeefi,-43 bcheeeeeeeefi,-43 abbeeeeeeeefg,-43 pjhheeeeeeeefi,-42 bcheeeeeeeefg,-42 bbheeeeeeeeeg,-42 bbbheeeeeeeefi,-41 hbbeeeeeeeefg,-41 acdeeeeeeeeeg",
  "35 kfeeeeeeeecbba,35 ffeeeeeeeebbb,35 gfeeeeeeeehhb,34 qfeeeeeeeecbcj,34 gfeeeeeeeebbb,33 qfeeeeeeeebdba,32 gffeeeeeeeeccj,32 gfeeeeeeeecbb,31 gfeeeeeeeebbdd,31 gfeeeeeeeehj,30 qfeeeeeeeecbc,29 qffeeeeeeeebbb,29 qfeeeeeeeebbb,29 gfeeeeeeeeccj,28 qfeeeeeeeecbba,28 gfeeeeeeeebbb,28 geeeeeeeeebba,28 geeeeeeeeeccj,28 geeeeeeeeebbc,28 geeeeeeeeebba,28 geeeeeeeeebd,28 geeeeeeeeecca,28 ggeeeeeeeebbb,28 gfeeeeeeeebbbj,29 geeeeeeeeebd,29 goeeeeeeeebcaj,29 gfeeeeeeeebbba,30 goeeeeeeeebba,30 gfeeeeeeeebbj,31 goeeeeeeeebcaj,32 geeeeeeeebbbc,32 goeeeeeeeebba,33 geeeeeeeebcj,33 goeeeeeeeebhaj,33 mgeeeeeeeebbbc,33 mgoeeeeeeeebbb,33 mgfeeeeeeeebba,33 qngeeeeeeeeebhj,33 qrgoeeeeeeeecbc,34 rgfeeeeeeeebbba,34 rrgeeeeeeeebbbj,34 frgeeeeeeeeebj,34 frgeeeeeeeeeccj,34 frgeeeeeeeeebbc,34 ksfeeeeeeeebbda,34 fgfeeeeeeeebd,33 qkgfeeeeeeeeccj,34 qgeeeeeeeeebbc,34 qfeeeeeeeebbbb,34 gfeeeeeeeebba,33 qfeeeeeeeeehj,33 qfeeeeeeeecbc,32 gfeeeeeeeeebbb,32 gfeeeeeeeebbd,31 gfeeeeeeeeebd,31 gfeeeeeeeecch,30 qfeeeeeeeeebbc,30 qfeeeeeeeebbb,30 gfeeeeeeeebba,29 qfeeeeeeeebhjn,29 gfeeeeeeeebbc,29 geeeeeeeeebbb,28 qfeeeeeeeebbbb,28 gfeeeeeeeebbd,28 geeeeeeeeeccj",
];
const ROWS = RAILS.map((text) => text.split(",").map((row) => { const [c, q] = row.split(" "); return [Number(c), q ?? ""] as const; }));
const LOWEST = -8;
/** The near side of the trough about one sat there: the slide's own pixels drawn again up to a lip that dips in the middle
 *  and curves up to both rails, its edge in the shaving's shade. The legs are down inside it. */
function trough(i: number, f: number): Dot[] {
  const [x, H] = course(i, f), row = Math.floor(H * PER), mid = x * 10, dots: Dot[] = [];
  const lip = (c: number) => row - 1 + Math.round(2.6 * ((c + .5 - mid) / 6) ** 2);
  for (let r = row - 8; r <= row + 5; r++) {
    const found = ROWS[i][r - LOWEST];
    if (!found) continue;
    const [first, q] = found;
    for (let n = 0; n < q.length; n++) {
      const c = first + n;
      if (q[n] === "." || r > lip(c)) continue;
      dots.push(px(c, r, r === lip(c) && INKS[q[n]] === YELLOW ? SHADE : INKS[q[n]]));
    }
  }
  return dots;
}
const YELLOW = "#f9cc69", SHADE = "#c39d63";
/** The depth at which they are sorted: just before the one in them. A whole number of pixels, so they land exactly. */
function troughAt(i: number, f: number) {
  const sat = course(i, f)[1] - TOP - (1 - PIXEL);
  return Math.floor((sat - .02 + TOP) * PER) / PER - TOP;
}
/** A piece sorted at depth y, its dots given by where they are seen on the building. */
const piece = (y: (k: number) => number, dots: (k: number) => Dot[]) => ({
  x: 0, y, draw: (s: Solids, k: number): Dot[] => {
    s.floor = [99, 99, 99, 99];
    return dots(k).map(([x, d, z, c]): Dot => [x, 0, d + z - y(k) - TOP, c]);
  },
});

// ---- the count, on the great point in the middle, for both to see
const DIGITS = [["###", "..#", ".##", "..#", "###"], ["###", "..#", "###", "#..", "###"], [".#.", "##.", ".#.", ".#.", "###"]];
/** Which of three, two, one (0, 1, 2) is being called. */
function number(k: number) {
  if (within(k, 30, 58)) return Math.min(2, Math.floor((k - 30) / 10));
  if (within(k, 220, 229)) return 0;
  if (within(k, 230, 240)) return 1;
}
function count(k: number): Dot[] {
  const n = number(k);
  if (n === undefined) return [];
  const ink = new Set<string>();
  DIGITS[n].forEach((row, j) => [...row].forEach((q, i) => { if (q === "#") for (const a of [0, 1]) for (const b of [0, 1]) ink.add(`${i * 2 - 3 + a},${69 - j * 2 - b}`); }));
  const edge = new Set<string>();
  for (const key of ink) {
    const [c, r] = key.split(",").map(Number);
    for (const a of [-1, 0, 1]) for (const b of [-1, 0, 1]) if (!ink.has(`${c + a},${r + b}`)) edge.add(`${c + a},${r + b}`);
  }
  return [[edge, "#2b2140"], [ink, "#faf3e0"]].flatMap(([set, colour]) => [...(set as Set<string>)].map((key) => { const [c, r] = key.split(",").map(Number); return px(c, r, colour as string); }));
}

// ---- the door, open while they go in: its dark covers building.py's door and red-door.py's alike
function doorway(k: number): Dot[] {
  const open = within(k, 175, 201) ? Math.min(6, 2 * (k - 174), 2 * (201 - k)) : within(k, 351, 375) ? Math.min(6, 2 * (k - 350), 2 * (375 - k)) : 0;
  const dots: Dot[] = [];
  for (let c = -open; c < open; c++) for (let r = 0; r < 12; r++) dots.push(px(c, r, r === 11 || c === -open ? "#4e2c2f" : "#230820"));
  return dots;
}

// ---- the worm
/** It begins and ends as its own life does at frame 0: only its eyes, in the dark of the hatch. */
function worm(k: number): CurlPose {
  const blink = [30, 31, 110, 111, 190, 191, 320, 321, 376, 377].includes(k);
  // Out to watch the race go down: up with its eyes, out on the landing; and ducking as someone comes through.
  const watch = ease(k, 74, 90) - ease(k, 188, 200) + ease(k, 238, 250) - ease(k, 354, 364);
  const duck = (ease(k, 198, 203) - ease(k, 236, 242)) + (ease(k, 365, 370) - ease(k, 380, 383));
  const look: [number, number] = within(k, 8, 30) ? [-1, 0] : within(k, 30, 58) ? [-1, 1] : within(k, 58, 74) ? [0, -1] : within(k, 74, 134) ? [1, -1]
    : within(k, 134, 156) ? [-1, -1] : within(k, 156, 166) ? [1, -1] : within(k, 166, 196) ? [-1, -1] : within(k, 242, 254) ? [1, -1]
    : within(k, 254, 298) ? (Math.floor(k / 8) % 2 ? [-1, -1] : [1, -1]) : within(k, 298, 344) ? [-1, -1] : [0, 0];
  return {
    out: watch - duck, look, blink, turn: 0,
    glad: within(k, 308, 326), boing: within(k, 310, 322) ? .5 * Math.sin((k - 310) / 12 * 2 * Math.PI) : 0,
  };
}
/** Sorted behind whoever stands at the hatch, and drawn where it would be. */
const WORM_Y = 3.4;
const wormPiece = {
  x: 3.05 + CURL_X, y: WORM_Y,
  draw: (s: Solids, k: number): Dot[] => {
    const pose = worm(mod(k, LOOP)), shift = WORM_Y - (1.7 + curlDepth(pose));
    return curlUp(s, pose).map(([x, y, z, c]): Dot => [x, y, z - shift, c]);
  },
};

export default {
  loop: LOOP,
  when: ["recess", "clubs"],
  instead: "curl-up@lowest.2",
  seats: SEATS,
  least: 2,
  pose,
  stand: [
    wormPiece,
    piece(() => 3, count),
    piece(() => -4, doorway),
    ...[0, 1].map((i) => piece(
      (k) => { const f = riding(i, k); return f === undefined ? 3 : troughAt(i, f); },
      (k) => { const f = riding(i, k); return f === undefined || f <= .02 || f >= .97 ? [] : trough(i, f); },
    )),
  ],
} satisfies Act;
