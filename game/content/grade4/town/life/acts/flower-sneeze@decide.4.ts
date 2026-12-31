/** A sniff at a window box of the toy station (buildings/decide.4, flower-boxes.py): long, longer, longer still, and the
 *  flowers' heads come stretching out to the nose while the sniffer swells like a balloon and floats up onto its toes. A
 *  held breath; the flowers lean right away; the sneeze shoots the sniffer backwards across the forecourt on its seat, and
 *  petals come down after. One lands on its nose, its eyes cross, ah... and a finger under the nose, just in time.
 *
 *  The flowers are those of the box at x .12, pixel for pixel from flower-boxes.png (columns 135 to 147, rows 104 to
 *  107). A head that moves leaves leaves behind, or the window above the leaves. While they come to the nose they are
 *  drawn with the sniffer, who alone knows where its nose is; else by the stand. */
import { MATERIALS, type Dot, type Solids } from "../../../../../src/life/draw";
import type { Act, Arm, Body, Face, Pose } from "../../../../../src/life/figure";
import { mod, span, swing } from "../../../../../src/life/motion";
import { line, px, round, type Spot } from "../../../../../src/life/pixels";

const LOOP = 264, ROW = 10 * Math.SQRT1_2;
/** The sneeze, the petal on the nose, the eyes crossed, the second "ah", the finger. */
const CHOO = 140, LAND = 188, CROSS = 192, AGAIN = 204, FINGER = 214, UP = 234;
/** Frame and value, eased from one to the next. */
type Way = [number, number][];
function on(way: Way, k: number) {
  const n = way.findIndex(([at]) => at > k);
  if (n < 1) return way[n ? way.length - 1 : 0][1];
  const [a, from] = way[n - 1], [b, to] = way[n];
  return from + (to - from) * swing(span(k, a, b));
}
const within = (k: number, a: number, b: number) => k >= a && k < b;

/** How full of air: three sniffs, each longer and fuller than the last. */
const SWELL: Way = [[28, 0], [44, .25], [50, .25], [56, .1], [58, .1], [80, .58], [86, .58], [92, .35], [94, .35], [124, 1], [CHOO, 1.05], [CHOO + 4, 0], [AGAIN, 0], [AGAIN + 10, .35], [FINGER + 4, .35], [FINGER + 14, 0]];
/** How far the flowers have come to the nose. */
const PULL: Way = [[28, 0], [44, .3], [50, .3], [56, .08], [58, .08], [80, .62], [86, .62], [92, .3], [94, .3], [122, 1], [126, 1], [132, 0]];
/** How far they lean away: held, then flattened by the blast, and springing back. */
const AWAY: Way = [[131, 0], [138, .8], [CHOO, .8], [CHOO + 3, 1.3], [CHOO + 14, 1], [CHOO + 24, -.35], [CHOO + 32, .2], [CHOO + 40, 0], [AGAIN, 0], [AGAIN + 9, -.25], [FINGER + 3, -.25], [FINGER + 12, 0]];
/** Where the sniffer is, in pixels right of its seat: a step back to sniff, the flight, the slide, and the walk home. */
const DX: Way = [[12, 0], [24, 8], [CHOO, 8], [CHOO + 16, 24], [CHOO + 26, 27], [UP + 6, 27], [LOOP - 4, 0]];

// ---- the flowers: each head's pixels, [column, row] of the building's layer and a colour
type Pixel = [number, number, string];
const INKS: Record<string, string> = { r: "#e16052", R: "#c34a48", d: "#7c2938", m: "#6f0f32", q: "#4e0632", e: "#9e3443", y: "#f9cc69", Y: "#e3b347", o: "#c39d63", t: "#a57c5f", p: "#eeada4", P: "#d89898", v: "#b47a8f" };
/** Heads as rows of letters from row 104 down, the first letter at a column. */
const head = (column: number, rows: string[]): Pixel[] => rows.flatMap((row, j) => [...row].flatMap((c, i): Pixel[] => (c === "." ? [] : [[column + i, 104 + j, INKS[c]]])));
/** Left to right, each with the place it is drawn to, from the nose: columns left of it and rows above. */
const HEADS: { pixels: Pixel[]; to: Spot; middle: Spot }[] = [
  { pixels: head(135, ["....", ".rR.", "mrr.", "mrRe"]), middle: [136, 106], to: [-7, -1] },
  { pixels: head(138, ["YyY", "yyyo", "yyYt"]), middle: [139, 105], to: [-5, 3] },
  { pixels: head(141, ["...", ".p", ".p", "pPv"]), middle: [142, 106], to: [-4, -3] },
  { pixels: head(143, [".rRd", "rrrq", "RrRe", ".ee."]), middle: [144, 105], to: [-3, 1] },
];
/** What shows where a head has gone: the leaves, and above them the window. */
const behind = (col: number, row: number) => (row > 104 ? ((col * 3 + row) % 4 ? "#437454" : "#54924f")
  : col === 138 ? "#7bb4e0" : col === 146 ? "#c8c1c8" : col < 138 ? "#54924f" : "#5596c4");
/** The four heads, each moved by `move` pixels (right, up), stems after them; `at` places a column and row of the layer. */
function flowers(move: (i: number) => Spot, at: (col: number, row: number, colour: string) => Dot): Dot[] {
  const moved = HEADS.map((_, i) => move(i)), gone = HEADS.filter((_, i) => moved[i][0] || moved[i][1]);
  const bare = gone.flatMap((h) => h.pixels.map(([c, r]) => at(c, r, behind(c, r))));
  const stems = HEADS.flatMap((h, i) => {
    const [dx, dy] = moved[i];
    if (Math.abs(dx) + Math.abs(dy) < 3) return [];
    const [c, r] = h.middle;
    return line([c, -r], [c + dx, -r + dy]).map(([a, b], n) => at(a, -b, n % 3 ? "#54924f" : "#437454"));
  });
  return [...bare, ...stems, ...HEADS.flatMap((h, i) => h.pixels.map(([c, r, colour]) => at(c + moved[i][0], r - moved[i][1], colour)))];
}

// ---- in the stand: its pixels are those of the building's layer
const STAND = .5;
const fixed = (col: number, row: number, colour: string) => px(col - 149, 111 - row, colour, 0);
const leaning = (k: number) => {
  const a = on(AWAY, k);
  return (i: number): Spot => [round(-4 * a + (a > .7 ? (i % 2) * -.6 : 0)), round(-1.6 * Math.abs(a) + (i === 1 ? .6 * a : 0))];
};
function lean(k: number): Dot[] {
  return within(k, 131, 260) && Math.abs(on(AWAY, k)) > .1 ? flowers(leaning(k), fixed) : [];
}

const PETALS = ["#e16052", "#f9cc69", "#eeada4"];
/** The petals the sneeze takes off: up, after the sniffer, and slowly down to the ground, where they lie a while. */
function petals(k: number): Dot[] {
  const t = k - CHOO;
  if (t < 2 || k >= 252) return [];
  return Array.from({ length: 11 }, (_, i): Dot[] => {
    const rise = swing(span(t, 2 + (i % 4), 18 + (i % 4))), fall = span(t, 16 + (i % 5), 56 + ((i * 7) % 26));
    const down = Math.min(1, Math.max(0, fall)), rock = down > 0 && down < 1 ? Math.sin(t / 6 + i * 2) * 2 : 0;
    const from: Spot = [138 + (i % 4) * 2, 105], far = 140 + i * 4 + ((i * 3) % 5), top = 87 + ((i * 5) % 13), ground = 116 + ((i * 3) % 5);
    const col = round(from[0] + (far - from[0]) * swing(span(t, 2, 34)) + rock), row = round(from[1] + (top - from[1]) * rise + (ground - top) * down);
    if (k >= 232 + ((i * 5) % 18)) return [];
    const colour = PETALS[i % 3], flat = down >= 1 || Math.floor((t + i * 3) / 7) % 2;
    return [fixed(col, row, colour), fixed(col + (flat ? 1 : 0), row + (flat ? 0 : 1), colour)];
  }).flat();
}

/** The little puffs where the seat bumps and skids. */
function dust(k: number): Dot[] {
  const t = k - (CHOO + 16);
  if (t < 0 || t >= 16) return [];
  const spread = round(t / 3);
  return [-1, 1].flatMap((q) => {
    const col = 176 + q * (5 + spread), row = 114 - round(t / 6);
    const puff: Spot[] = t < 6 ? [[0, 0], [1, 0], [-1, 0], [0, -1]] : t < 11 ? [[0, 0], [q, -1]] : [[q, -1]];
    return puff.map(([a, b]) => fixed(col + a, row + b, b < 0 ? "#faf3e0" : "#c8c1c8"));
  });
}

// ---- the sniffer
const BLACK = "#38343f";
/** Blows the body up like a balloon from its hips, all but arms and legs. */
function swell(s: Solids, by: number) {
  const f: [number, number, number] = [1 + .5 * by, 1 + .5 * by, 1 + .16 * by], c = [0, 0, .5];
  const out = (v: number, i: number) => c[i] + (v - c[i]) * f[i];
  for (const p of s.list) {
    if (p.colour === BLACK && (p.kind === "ball" || (p.kind === "cone" && p.r0 === p.r1))) continue;
    if (p.kind === "poly") p.planes = p.planes.map(([n, d]) => {
      const m: [number, number, number] = [n[0] / f[0], n[1] / f[1], n[2] / f[2]], l = Math.hypot(...m);
      const unit: [number, number, number] = [m[0] / l, m[1] / l, m[2] / l];
      return [unit, (d - n[0] * c[0] - n[1] * c[1] - n[2] * c[2]) / l + unit[0] * c[0] + unit[1] * c[1] + unit[2] * c[2]];
    });
    else {
      p.c = [out(p.c[0], 0), out(p.c[1], 1), out(p.c[2], 2)];
      if (p.kind === "ball") { p.r *= f[0]; p.tall *= f[2] / f[0]; } else { p.r0 *= f[0]; p.r1 *= f[0]; p.length *= p.axis === 2 ? f[2] : f[0]; }
    }
    p.lo = [out(p.lo[0], 0), out(p.lo[1], 1), out(p.lo[2], 2)];
    p.hi = [out(p.hi[0], 0), out(p.hi[1], 1), out(p.hi[2], 2)];
  }
}

/** How far the sniffer's front reaches at a height: toward us, or to the left. */
function front(s: Solids, z: number, axis: 0 | 1) {
  const at = s.list.filter((q) => q.colour !== BLACK && q.lo[2] <= z && q.hi[2] >= z);
  return Math.max(.15, ...at.map((q) => -q.lo[axis]));
}

const LIPS = "#4e0632", NOSE = "#eeada4";

function hold(k: number, face: Face, dx: number) {
  return (s: Solids, p: Body, hands: [number, number, number][]): Dot[] => {
    // One who draws its own eyes (scissors) has them in two white rings.
    const ring = s.list.find((q) => q.kind === "cone" && q.axis === 1 && q.colour === MATERIALS.white);
    const eye = p.eyeline ?? (ring?.kind === "cone" ? ring.c[2] + .1 : 1.45), by = on(SWELL, k), dots: Dot[] = [];
    if (by > 0) swell(s, by);
    const near = front(s, eye - .3, 1) + .02, eyes = Math.floor((eye - near) * ROW), side = face === 3;
    // Short ones float up on their toes until the nose is at the flowers.
    const floats = side && k < CHOO + 10 ? Math.min(11, Math.max(0, 15 - eyes)) : 0;
    // The air gone, they come down with the flight.
    const up = round(floats * (k < CHOO ? Math.min(1, by * 1.5) : 1 - swing(span(k, CHOO, CHOO + 10))));
    // A held breath trembles.
    if (floats) p.pose.hop = (p.pose.hop ?? 0) + (up + (within(k, 126, CHOO) && k % 6 < 3 ? 1 : 0)) / ROW;
    const nr = eyes - 2, nc = side ? Math.floor(-front(s, eye - .3, 0) * 10) : -1;
    const put = (c: number, r: number, colour: string, y = -near - .1) => dots.push(px(c, r, colour, y));

    if (side && k < CHOO) {
      // Held breath: a round red cheek.
      if (k >= 124) for (const [a, b] of [[1, 0], [2, 0], [1, -1], [2, -1]]) put(nc + a, nr + b, b || a > 1 ? "#e16052" : NOSE);
    }
    // The flowers, drawn to the nose. In the figure's picture, the layer's column 149 is its middle before it steps aside.
    if (within(k, 28, 132)) {
      const pull = on(PULL, k), rise = up;
      const at = (col: number, row: number, colour: string) => px(col - 149 - dx, 114 - row - rise, colour, -.9);
      dots.push(...flowers((i) => {
        const h = HEADS[i], col = nc + h.to[0] + dx + 149, row = 114 - (nr + rise + h.to[1]);
        const sway = pull > .9 ? round(Math.sin(k / 3 + i * 2) * .6) : 0;
        return [round((col - h.middle[0]) * pull), round((h.middle[1] - row) * pull) + sway];
      }, at));
      // The breath going in: little streaks of air on their way to the nose, while it draws.
      if (within(k, 28, 44) || within(k, 58, 80) || within(k, 94, 122)) for (let i = 0; i < 3; i++) {
        const t = mod(k / 16 + i / 3, 1), c = nc - 2 - round((1 - t) * 9), r = nr + round((i - 1) * 5 * (1 - t));
        put(c, r, "#faf3e0"); if (t < .7) put(c - 1, r + round((i - 1) * .6), "#b0d3db");
      }
    }
    if (side && k >= 24 && k < CHOO) { put(nc, nr, NOSE, -near - .2); put(nc - 1, nr, NOSE, -near - .2); put(nc, nr - 1, "#e16052", -near - .2); put(nc - 1, nr - 1, NOSE, -near - .2); }
    // The sneeze itself: a burst of spray ahead of the nose.
    if (within(k, CHOO, CHOO + 10)) {
      const t = k - CHOO;
      [[0, 0], [2, 2], [2, -2], [4, 3], [5, 0], [4, -3]].forEach(([far, rise], i) =>
        put(nc - 2 - far - round(t * .7), nr + rise + round(rise * t / 8), t > 6 && i % 2 ? "#b0d3db" : "#faf3e0"));
      for (const [a, b] of [[0, 0], [-1, 0], [0, -1], [-1, -1]]) if (t < 6) put(nc + a, nr - 1 + b, LIPS);
    }
    if (side || face !== 0) return dots;

    // Sitting, turned to us: a petal comes down onto the nose, and the eyes cross after it.
    if (within(k, CHOO + 26, UP)) {
      const t = span(k, CHOO + 28, LAND), u = Math.min(1, Math.max(0, t));
      const c = -1 + round(Math.sin(u * Math.PI * 3) * 5 * (1 - u)), r = nr + round(20 * (1 - u));
      if (k >= LAND) { put(-1, nr, NOSE); put(0, nr, NOSE); }
      if (k < FINGER + 14) {
        const lie = k >= LAND || Math.floor(k / 6) % 2;
        put(c, r + 1, "#e16052"); put(c + 1, r + (lie ? 1 : 2), "#e16052"); put(c, r, "#c34a48"); put(c + 1, r + (lie ? 0 : 1), "#c34a48");
      }
    }
    if (within(k, CROSS, FINGER + 6)) {
      // Two round whites, the dark of each right up against the nose's side of it.
      const row = eyes + 1;
      for (const q of [-1, 1]) {
        const inner = q < 0 ? -2 : 1;
        for (const [o, b] of [[1, -1], [1, 0], [1, 1], [2, -1], [2, 0], [2, 1], [0, 1]]) put(inner + q * o, row + b, "#faf3e0");
        put(inner, row, "#2b2140"); put(inner, row - 1, "#2b2140");
      }
    }
    // "ah..."
    if (within(k, AGAIN, FINGER + 4)) {
      const wide = k < AGAIN + 5 ? 1 : 2;
      for (let i = 0; i < wide; i++) { put(-1, nr - 2 - i, LIPS); put(0, nr - 2 - i, LIPS); }
    }
    // The finger, laid under the nose.
    if (within(k, FINGER, UP - 6) && hands.length) {
      const [hx, hy, hz] = hands[0], t = swing(span(k, FINGER, FINGER + 4));
      const to: Spot = [5, nr - 1], from: Spot = [Math.floor(hx * 10), Math.floor((hy + hz) * ROW)];
      const tip: Spot = [round(from[0] + (to[0] - from[0]) * t), round(from[1] + (to[1] - from[1]) * t)];
      for (const [c, r] of line(from, tip)) { put(c, r, BLACK); put(c + 1, r, BLACK); }
      if (t >= 1) { for (let c = -3; c <= 4; c++) put(c, nr - 1, BLACK); put(5, nr - 2, BLACK); }
    }
    return dots;
  };
}

function pose(_seat: number, k: number): Pose {
  const face: Face = k < 10 || k >= LOOP - 3 ? 2 : k < 24 ? 1 : k < CHOO + 30 ? 3 : k < UP + 6 ? 0 : 3;
  const dx = round(on(DX, k)), sit = within(k, CHOO + 14, UP);
  const flight = span(k, CHOO, CHOO + 16), air = flight > 0 && flight < 1 ? Math.sin(Math.PI * flight) : 0;
  const by = on(SWELL, k), bump = within(k, CHOO + 17, CHOO + 21);
  const arms: Arm[] = within(k, CHOO, CHOO + 16) ? [[1, .05, .35, .05]]
    : sit ? within(k, FINGER, UP - 6) ? [[1, .1, .25, -.15], [-1, .3, .05, -.35]] : [[1, .3, .05, -.35], [-1, .3, .05, -.35]]
      : [];
  return {
    face, dx: dx / 10, arms, sit,
    // Toward us a little as it goes, clear of the wall's flowers.
    dy: on([[CHOO, 0], [CHOO + 20, -.15], [UP + 6, -.15], [LOOP - 4, 0]], k),
    hop: air * .7 + (bump ? .14 : 0),
    step: within(k, 12, 24) || within(k, UP + 6, LOOP - 4) ? Math.floor(k / 4) % 4 : undefined,
    blink: within(k, 34, 48) || within(k, 64, 84) || within(k, 98, CHOO + 24) || [6, 7, 170, 171, 186, 187, FINGER + 8, FINGER + 9].includes(k)
      || within(k, UP - 10, UP - 4),
    hold: hold(k, face, dx),
  };
}

export default {
  loop: LOOP,
  when: [],
  seats: [{ x: 0, y: 0, face: 2 }],
  least: 1,
  pose,
  stand: [
    { x: 0, y: STAND, draw: (_, k) => lean(k) },
    { x: 1.2, y: -6 / ROW, draw: (_, k) => [...petals(k), ...dust(k)].map(([x, y, z, c]): Dot => [x - 1.2, y, z + 10 / ROW, c]) },
  ],
} satisfies Act;
