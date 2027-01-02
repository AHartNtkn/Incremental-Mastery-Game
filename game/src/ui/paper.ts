// A pop-up book page worked out as real paper: flat, stiff pieces that only turn on their creases. Nothing is ever
// scaled or stretched. It is modelled in three dimensions, looked at from the front and a little above, and drawn at the
// art's own pixels with a few flat shades, so it is pixel art wherever the building is.
//
// How it stands up: the page has two leaves. The front one lies on the ground and the back one opens away from us, by an
// angle from 0 (shut) to 180 degrees. The building's wall is glued to the front leaf along its foot, and paper struts
// join it to a post in the fold and on to the back leaf. The struts keep post, wall and the strut's far foot parallel, so
// the wall always stands at half the angle of the page: shut, it lies flat inside; open, it is upright. The rest of the
// building is folded over the wall and is drawn open by the last of the page's turn: first the roof, lifted over from
// in front, then its top half, then the wall's two sides.
//
// Lengths are the art's pixels. x runs right, y away from us, z up.

export type Pixels = { width: number; height: number; data: Uint8ClampedArray };
type V = [number, number, number];
const RAD = Math.PI / 180;
/** How far above the ground's level we look down from: the town's art is drawn from there. */
export const LOOK = 45 * RAD;
export const [COS, SIN] = [Math.cos(LOOK), Math.sin(LOOK)];
/** How far back the finished roof leans. */
const LEAN = 40;

const add = (a: V, b: V, k = 1): V => [a[0] + k * b[0], a[1] + k * b[1], a[2] + k * b[2]];
const dot = (a: V, b: V) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
const cross = (a: V, b: V): V => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
const unit = (a: V): V => { const n = Math.sqrt(dot(a, a)); return [a[0] / n, a[1] / n, a[2] / n]; };
/** The direction at `deg` from lying on the ground toward us (0), through upright (90), to lying away from us (180). */
const at = (deg: number): V => [0, -Math.cos(deg * RAD), Math.sin(deg * RAD)];
/** How long a line at `deg` must be for us to see it one pixel long. */
const seen = (deg: number) => 1 / Math.sin(deg * RAD - LOOK);
/** Where the town's sun stands. */
const LIGHT = unit([-0.62, -0.5, 0.85]);

/** Where a building's picture is creased, in its own pixels (rows down from the top; right and bottom are past the end). */
export type Creases = { left: number; right: number; top: number; bottom: number; eave: number; crest: number; wallL: number; wallR: number };

/** Finds the creases in a picture: the eave under its widest rows, half the roof, and the wall's quarters. A picture as
 *  wide at the foot as anywhere has no eave to find, so its upper part is taken for the roof. */
export function creasesOf(p: Pixels): Creases | undefined {
  const rows: [number, number][] = [];
  let left = p.width, right = 0, top = -1, bottom = 0;
  for (let y = 0; y < p.height; y++) {
    let a = p.width, b = 0;
    for (let x = 0; x < p.width; x++) if (p.data[4 * (y * p.width + x) + 3] > 127) { a = Math.min(a, x); b = x + 1; }
    rows.push([a, b]);
    if (b <= a) continue;
    if (top < 0) top = y;
    bottom = y + 1; left = Math.min(left, a); right = Math.max(right, b);
  }
  if (top < 0) return undefined;
  const tall = bottom - top, most = right - left;
  let eave = 0;
  for (let y = top; y < bottom; y++) if (rows[y][1] - rows[y][0] >= most * 0.97) eave = y + 1;
  if (eave > bottom - tall * 0.25 || eave < top + tall * 0.15) eave = Math.round(top + tall * 0.45);
  const [a, b] = rows[Math.min(bottom - 1, Math.round((eave + bottom) / 2))];
  const w = b - a;
  return { left, right, top, bottom, eave, crest: Math.round((top + eave) / 2), wallL: Math.round(a + w / 4), wallR: Math.round(b - w / 4) };
}

/** One flat piece: a corner, and the steps in space for one pixel right and one pixel up in its picture. */
export type Piece = {
  name: string; o: V; u: V; v: V; w: number; h: number;
  /** The colour at a pixel (from the left, up from the foot), or undefined where it is cut away; `back` is its other side. */
  face: (x: number, y: number, back: boolean) => number | undefined;
  /** The face's outward direction when all is open, whose light the picture is already painted in. */
  rest: V;
};

const rgb = (r: number, g: number, b: number) => (r << 16) | (g << 8) | b;
/** The cut edge of the paper. */
const RIM = rgb(138, 116, 140);
const CREAM = rgb(246, 239, 220), PULP = rgb(233, 223, 198), LAWN = rgb(190, 214, 156), LAWN2 = rgb(176, 203, 141);
/** A cover's binding: its cloth, lighter and darker, and what the house is stamped on it in. */
export type Cloth = { cloth: number; light: number; dark: number; stamp: number };
const GOLD = rgb(242, 193, 78), GOLD2 = rgb(205, 145, 60);
export function clothOf(hex: string): Cloth {
  const n = parseInt(hex.slice(1), 16), c = [n >> 16, (n >> 8) & 255, n & 255];
  const to = (k: number, t: number[]) => { const [a, b, d] = c.map((v, i) => Math.round(v + (t[i] - v) * k)); return rgb(a, b, d); };
  // gold, except on cloth so near gold that it wouldn't show
  const plain = Math.hypot(c[0] - 242, c[1] - 193, c[2] - 78) > 90;
  return { cloth: n, stamp: plain ? GOLD : to(0.75, [58, 40, 100]), light: to(0.22, [255, 236, 200]), dark: to(0.42, [58, 40, 100]) };
}
/** What is stamped on every cover: a house, since that is what is inside. */
const STAMP = [
  ".........#.........",
  "........###..##....",
  ".......#####.##....",
  "......#########....",
  ".....##########....",
  "....###########....",
  "...#############...",
  "..###############..",
  ".#################.",
  "...#############...",
  "...##..#####..##...",
  "...##..#####..##...",
  "...#####...#####...",
  "...#####...#####...",
  "...#####...#####...",
];
const scatter = (x: number, y: number) => { const s = Math.sin(x * 127.1 + y * 311.7) * 43758.5453; return s - Math.floor(s); };

/** A turn from `a` to `b` while the page goes from `from` to `to` degrees, slow at both ends. */
const during = (page: number, from: number, to: number, a: number, b: number) => {
  const t = Math.min(1, Math.max(0, (page - from) / (to - from)));
  return a + (b - a) * (t * t * (3 - 2 * t));
};

/** The ground around a plot, and the pixel in it where the middle of the page's fold will lie. */
export type Ground = Pixels & { x: number; y: number };
export type Sheet = { half: number; deep: number; foot: number; px: number };
/** How thick each of the book's two halves is, seen from the front, and in space. */
const THICK = 3;
export const thick = (s: Sheet) => THICK * s.px;
/** The page a building needs: wide enough for it, and deep enough that shut, nothing sticks out. */
export function sheetOf(c: Creases, px: number): Sheet {
  const middle = (c.wallL + c.wallR) / 2;
  const foot = (4 * px) / SIN; // a whole number of pixels as we see it
  return { half: Math.ceil(Math.max(middle - c.left, c.right - middle) + 7 * px), deep: Math.ceil(foot + Math.max(c.bottom - c.eave, c.eave - c.crest) / COS + 6 * px), foot, px };
}

/** Every piece of paper with the page open by `page` degrees; `sway` leans the loose parts a little, in degrees. */
export function pieces(pic: Pixels, c: Creases, s: Sheet, page: number, sway = 0, ground?: Ground, binding: Cloth = clothOf("#d9655c")): Piece[] {
  const { half, deep, foot, px } = s, out: Piece[] = [];
  const middle = (c.wallL + c.wallR) / 2, X: V = [1, 0, 0];
  const paint = (x0: number, foot0: number) => (x: number, y: number, back: boolean) => {
    const i = 4 * ((foot0 - 1 - y) * pic.width + x0 + x);
    if (pic.data[i + 3] < 128) return undefined;
    return back ? CREAM : rgb(pic.data[i], pic.data[i + 1], pic.data[i + 2]);
  };
  const card = () => PULP;
  // the two leaves, lawn inside and a notebook's cover outside
  // or, inside, the very ground the page will lie on
  const inside = (x: number, y: number, side: 1 | -1) => {
    const edge = 2 * px;
    if (x < px || x >= 2 * half - px || y >= deep - px / SIN) return RIM;
    if (ground) {
      const rim = 3 * px;
      if (x < rim || x >= 2 * half - rim || y >= deep - rim / SIN) return CREAM;
      const gx = Math.floor(ground.x - half + x + 0.5), gy = Math.floor(ground.y - side * (y + 0.5) * SIN);
      if (gx >= 0 && gy >= 0 && gx < ground.width && gy < ground.height) { const i = 4 * (gy * ground.width + gx); return rgb(ground.data[i], ground.data[i + 1], ground.data[i + 2]); }
    }
    if (x < edge || x >= 2 * half - edge || y >= deep - edge) return CREAM;
    const g = scatter(Math.floor(x / (2 * px)), Math.floor(y / (2 * px)));
    return g > 0.86 ? LAWN2 : LAWN;
  };
  const across = Math.floor((2 * half) / px), down = Math.floor((deep * SIN) / px), { cloth, light, dark, stamp } = binding;
  const cover = (x: number, y: number) => {
    const a = Math.floor(x / px), b = Math.min(down - 1, Math.floor((y * SIN) / px)), ea = Math.min(a, across - 1 - a), eb = Math.min(b, down - 1 - b);
    if (ea + eb < 5) return ea + eb === 4 ? GOLD2 : GOLD;
    if (b === 0 || ea === 0) return light;
    if ((ea === 3 && eb >= 3) || (eb === 3 && ea >= 3)) return dark;
    const sx = a - Math.floor((across - STAMP[0].length) / 2), sy = b - Math.floor((down - STAMP.length) / 2);
    if (STAMP[sy]?.[sx] === "#") return stamp;
    return STAMP[sy - 1]?.[sx] === "#" || STAMP[sy]?.[sx - 1] === "#" ? dark : cloth;
  };
  // the edge of a half of the book: its leaves, and the board they are bound in on the outside, a little proud of them
  const edge = (outside: boolean) => (x: number, z: number) => {
    const a = Math.min(x, 2 * half - x) / px, row = Math.floor((z * COS) / px);
    if (!outside && Math.abs(x - half * 1.62) < 1.5 * px) return x > half * 1.62 + 0.5 * px ? GOLD2 : GOLD; // the ribbon that keeps its place
    if (outside ? row >= THICK - 1 : row === 0) return dark;
    return a < 1.5 ? undefined : row % 2 ? CREAM : PULP;
  };
  const leaf = at(page), wall = page / 2;
  const up: V = [0, 0, 1];
  out.push({ name: "front leaf", o: [-half, 0, 0], u: X, v: at(0), w: 2 * half, h: deep, rest: up, face: (x, y) => inside(x, y, -1) });
  out.push({ name: "back leaf", o: [-half, 0, 2 * px * (1 - page / 180)], u: X, v: leaf, w: 2 * half, h: deep, rest: up, face: (x, y) => inside(x, y, 1) });
  // the book's own thickness, under the front leaf and outside the back one
  const high = (THICK * px) / COS, off = at(page + 90), hinge: V = [-half, 0, 2 * px * (1 - page / 180)];
  out.push({ name: "front edge", o: [-half, -deep, -high], u: X, v: up, w: 2 * half, h: high, rest: at(0), face: edge(false) });
  out.push({ name: "back edge", o: add(hinge, leaf, deep), u: X, v: off, w: 2 * half, h: high, rest: at(0), face: edge(true) });
  out.push({ name: "spine", o: hinge, u: X, v: off, w: 2 * half, h: high, rest: at(180), face: () => dark });
  out.push({ name: "cover", o: add(hinge, off, high), u: X, v: leaf, w: 2 * half, h: deep, rest: up, face: cover });
  // the wall and its struts: post in the fold, foot on the front leaf, foot on the back leaf, and the strips across
  const stand = at(wall), out1 = at(wall - 90);
  const strut = Math.round((c.bottom - c.eave) * 0.55 / COS), wide = Math.round((c.wallR - c.wallL) * 0.3), up1 = add([0, 0, 0], stand, strut);
  for (const side of [-1, 1]) {
    const x0 = side < 0 ? -wide - 3 * px : 3 * px, shift = (o: V): V => [o[0] + x0, o[1], o[2]];
    out.push({ name: "post", o: shift([0, 0, 0]), u: X, v: stand, w: wide, h: strut, rest: at(0), face: card });
    out.push({ name: "strip", o: shift(up1), u: X, v: at(0), w: wide, h: foot - px, rest: up, face: card });
    out.push({ name: "strip", o: shift(up1), u: X, v: leaf, w: wide, h: foot, rest: up, face: card });
    out.push({ name: "far foot", o: shift(add([0, 0, 0], leaf, foot)), u: X, v: stand, w: wide, h: strut, rest: at(0), face: card });
  }
  const tall = c.bottom - c.eave, V1 = (deg: number, final: number): V => { const d = at(deg), k = seen(final); return [0, d[1] * k, d[2] * k]; };
  const piece = (name: string, o: V, u: V, v: V, x0: number, w: number, foot0: number, h: number, rest: V) => { if (w > 0 && h > 0) out.push({ name, o, u, v, w, h, rest, face: paint(x0, foot0) }); };
  const stood = V1(wall, 90), O = add([0, 0, 0.05], at(0), foot), front: V = at(0);
  piece("wall", add(O, X, c.wallL - middle), X, stood, c.wallL, c.wallR - c.wallL, c.bottom, tall, front);
  // the sides of the wall, folded in over its middle and opening like shutters
  const side = during(page, 118, 180, 180, 0) + (page < 180 ? 0 : 2.2 * Math.abs(sway));
  const [cs, sn] = [Math.cos(side * RAD), Math.sin(side * RAD)];
  const swung = (dir: 1 | -1): V => [dir * cs, sn * out1[1], sn * out1[2]];
  const lift = (k: number, fold: number) => add([0, 0, 0], out1, k * px * 0.5 * (fold / 180));
  const r = swung(1), l = swung(-1);
  piece("right side", add(add(O, X, c.wallR - middle), lift(1, side)), r, stood, c.wallR, c.right - c.wallR, c.bottom, tall, front);
  // the left side's pixels run toward its crease, so its corner is the far edge
  const wl = c.wallL - c.left;
  piece("left side", add(add(add(O, X, c.wallL - middle), lift(1.6, side)), l, wl), [-l[0], -l[1], -l[2]], stood, c.left, wl, c.bottom, tall, front);
  // the roof, folded down in front of the wall, and its top half folded back up over it
  const roof = during(page, 62, 158, 180, -LEAN) - (page < 180 ? 0 : 1.6 * sway), top = during(page, 112, 176, 180, 0) + (page < 180 ? 0 : 3 * sway);
  const rooftop = wall - roof, eave = add(add(O, stood, tall), lift(2.4, Math.max(0, roof)));
  const slope = V1(rooftop, 90 + LEAN), low = c.eave - c.crest, rest = at(LEAN);
  piece("roof", add(eave, X, c.left - middle), X, slope, c.left, c.right - c.left, c.eave, low, rest);
  const lifted = add([0, 0, 0], at(rooftop - 90), px * 0.5 * (top / 180));
  piece("roof top", add(add(add(eave, X, c.left - middle), slope, low), lifted), X, V1(rooftop - top, 90 + LEAN), c.left, c.right - c.left, c.crest, c.crest - c.top, rest);
  return out;
}

/** Where the shut book lies, in the pixels of its building's picture, as draw() shows it lying on the ground. */
export function shutBook(c: Creases, s: Sheet): { left: number; right: number; top: number; bottom: number } {
  const middle = (c.wallL + c.wallR) / 2, fold = c.bottom - Math.round(s.foot * SIN), high = thick(s);
  // the cover lies the book's thickness, and the gap its pages are kept apart by, above the ground
  return { left: middle - s.half, right: middle + s.half, top: fold - 2 * high - 2 * s.px * COS, bottom: fold + s.deep * SIN };
}

/** The picture being drawn: colours, how far away each pixel is, and which piece it is. `fold` is the pixel where the
 *  middle of the fold is. */
export type Scene = { width: number; height: number; rgba: Uint8ClampedArray<ArrayBuffer>; far: Float32Array; id: Int16Array; fold: { x: number; y: number } };
export function scene(width: number, height: number, fold: { x: number; y: number }): Scene {
  return { width, height, rgba: new Uint8ClampedArray(width * height * 4), far: new Float32Array(width * height), id: new Int16Array(width * height), fold };
}

/** The few shades a painter would use: the darker, the more violet, as the town's shadows are. */
const SHADES = [0.6, 0.74, 0.87, 1, 1.08];
const VIOLET = (tone: number, c: number) => (tone >= 1 ? tone : 1 - (1 - tone) * [1.06, 1.12, 0.62][c]);
const shade = (x: number) => SHADES.reduce((a, b) => (Math.abs(b - x) < Math.abs(a - x) ? b : a));
/** An even scatter of thresholds, for things that come and go pixel by pixel. */
const BAYER = [0, 8, 2, 10, 12, 4, 14, 6, 3, 11, 1, 9, 15, 7, 13, 5].map((x) => (x + 0.5) / 16);
export const speck = (x: number, y: number) => BAYER[(y & 3) * 4 + (x & 3)];

const isPage = (p: Piece) => p.name.endsWith("leaf");
const BOUND = ["cover", "spine", "front edge", "back edge"], STRUTS = ["post", "strip", "far foot"];
const isBook = (p: Piece) => isPage(p) || BOUND.includes(p.name);
/** The town's shadow on the ground. */
const DUSK = [74, 58, 134, 97];

/** Draws the pieces, nearest in front, each in one flat shade, with the shadow they cast on the page, and the book's on
 *  the ground. `lift` is how far the page is above the ground; `gone` (0 to 1) is how much of the page and its struts has dissolved. */
export function draw(s: Scene, ps: Piece[], lift: number, gone: number, cell: number) {
  const { width: W, height: H, rgba, far, id, fold } = s;
  rgba.fill(0); far.fill(Infinity); id.fill(-1);
  const flat = ps.map((p) => {
    const n = unit(cross(p.u, p.v));
    const ux = p.u[0], uy = -(p.u[2] * COS + p.u[1] * SIN), vx = p.v[0], vy = -(p.v[2] * COS + p.v[1] * SIN), det = ux * vy - uy * vx;
    return { p, n, ux, uy, vx, vy, det, nn: dot(cross(p.u, p.v), cross(p.u, p.v)) };
  });
  /** Whether something stands between this point and the light. */
  const shaded = (q: V) => flat.some(({ p, nn }) => {
    if (p.name === "front leaf") return false;
    const n = cross(p.u, p.v), d = dot(n, LIGHT);
    if (Math.abs(d) < 1e-6) return false;
    const t = dot(n, add(p.o, q, -1)) / d;
    if (t < 1.5) return false;
    const h = add(add(q, LIGHT, t), p.o, -1), a = Math.floor(dot(cross(h, p.v), n) / nn), b = Math.floor(dot(cross(p.u, h), n) / nn);
    return a >= 0 && b >= 0 && a < p.w && b < p.h && p.face(a, b, false) !== undefined;
  });
  flat.forEach(({ p, n, ux, uy, vx, vy, det }, k) => {
    if (Math.abs(det) < 0.02) return; // edge on
    const passing = gone > 0 && (isBook(p) || STRUTS.includes(p.name));
    const cx = fold.x + p.o[0], cy = fold.y - lift - (p.o[2] * COS + p.o[1] * SIN);
    const xs = [0, p.w * ux, p.h * vx, p.w * ux + p.h * vx], ys = [0, p.w * uy, p.h * vy, p.w * uy + p.h * vy];
    const x0 = Math.max(0, Math.floor(cx + Math.min(...xs))), x1 = Math.min(W, Math.ceil(cx + Math.max(...xs)));
    const y0 = Math.max(0, Math.floor(cy + Math.min(...ys))), y1 = Math.min(H, Math.ceil(cy + Math.max(...ys)));
    const back = det > 0, facing: V = back ? [-n[0], -n[1], -n[2]] : n;
    // the paint has its own light in it, so a printed face is shaded only by how far it has yet to turn
    const lit = back && !isBook(p) ? 0.72 + 0.34 * dot(facing, LIGHT) : 1 + 0.6 * (Math.max(-0.2, dot(facing, LIGHT)) - dot(p.rest, LIGHT));
    const tone = shade(lit), dusk = shade(lit * 0.84);
    for (let y = y0; y < y1; y++) for (let x = x0; x < x1; x++) {
      const dx = x + 0.5 - cx, dy = y + 0.5 - cy;
      const a = Math.floor((dx * vy - dy * vx) / det + 1e-4), b = Math.floor((ux * dy - uy * dx) / det + 1e-4);
      if (a < 0 || b < 0 || a >= p.w || b >= p.h) continue;
      if (passing && speck(Math.floor(x / cell), Math.floor(y / cell)) < gone) continue;
      const i = y * W + x, q: V = [p.o[0] + (a + 0.5) * p.u[0] + (b + 0.5) * p.v[0], p.o[1] + (a + 0.5) * p.u[1] + (b + 0.5) * p.v[1], p.o[2] + (a + 0.5) * p.u[2] + (b + 0.5) * p.v[2]];
      const d = q[1] * COS - q[2] * SIN;
      if (d >= far[i]) continue;
      const c = p.face(a, b, back);
      if (c === undefined) continue;
      const m = isPage(p) && shaded(q) ? dusk : tone;
      far[i] = d; id[i] = k;
      rgba[4 * i] = ((c >> 16) & 255) * VIOLET(m, 0); rgba[4 * i + 1] = ((c >> 8) & 255) * VIOLET(m, 1); rgba[4 * i + 2] = (c & 255) * VIOLET(m, 2); rgba[4 * i + 3] = 255;
    }
  });
  // a darker line where a piece passes behind the edge of a nearer one, so each sheet of paper reads as its own
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
    const i = y * W + x;
    if (id[i] < 0) continue;
    const near = (j: number, ok: boolean) => ok && id[j] >= 0 && id[j] !== id[i] && far[i] - far[j] > 1.2 * cell;
    if (near(i - 1, x > 0) || near(i + 1, x < W - 1) || near(i - W, y > 0) || near(i + W, y < H - 1))
      for (let c = 0; c < 3; c++) rgba[4 * i + c] *= VIOLET(0.66, c);
  }
  // the book's shadow on the ground around it, kept short so that it never climbs a neighbour's wall
  const casts = flat.filter(({ p }) => p.name === "front leaf" || p.name === "cover").map((f) => ({ ...f, n: cross(f.p.u, f.p.v) }));
  const reach = Math.min(W, Math.ceil(fold.x + casts[0].p.w / 2 + 6 * cell));
  for (let y = 0; y < H; y++) for (let x = 0; x < reach; x++) {
    const i = y * W + x;
    if (id[i] >= 0 || (gone > 0 && speck(Math.floor(x / cell), Math.floor(y / cell)) < gone)) continue;
    const q: V = [x + 0.5 - fold.x, (fold.y - y - 0.5) / SIN, -lift / COS];
    if (casts.some(({ p, n, nn }) => {
      const t = dot(n, add(p.o, q, -1)) / dot(n, LIGHT);
      if (!(t > 0)) return false;
      const h = add(add(q, LIGHT, t), p.o, -1), a = dot(cross(h, p.v), n) / nn, b = dot(cross(p.u, h), n) / nn;
      return a >= 0 && b >= 0 && a < p.w && b < p.h;
    })) rgba.set(DUSK, 4 * i);
  }
}

/** Chalk dust puffed out from under paper that has just come down: small round puffs in two flat tones, in loose
 *  clumps along the sides and `edge` of a leaf, that drift outward and shrink to nothing. It never covers the building.
 *  `leaf` is 1 for the back leaf and -1 for the front one. */
export function dust(s: Scene, ps: Piece[], sheet: Sheet, leaf: 1 | -1, t: number, share: number) {
  if (t <= 0 || t >= 1) return;
  const { half, deep, px } = sheet, out = 1 - (1 - t) ** 3, tall = deep * SIN;
  for (let k = 0; k < 14; k++) {
    const side = k % 2 ? 1 : -1, r1 = scatter(k, 3), r2 = scatter(k, 7), r3 = scatter(k, 11);
    const x = s.fold.x + side * (half * (0.92 + 0.08 * r1) + (3 + 8 * r2) * px * out);
    const y = s.fold.y - leaf * tall * (0.25 + 0.75 * r3 ** 0.6) - (1 + 3 * r1) * px * out;
    const r = (1.6 + 2.6 * r2) * px * share * Math.min(1, t * 6) * (1 - t) ** 0.7;
    for (let j = Math.floor(y - r); j <= y + r; j++) for (let i = Math.floor(x - r); i <= x + r; i++) {
      if (Math.hypot(i + 0.5 - x, j + 0.5 - y) > r || i < 0 || j < 0 || i >= s.width || j >= s.height) continue;
      const at = j * s.width + i, over = s.id[at];
      if (over >= 0 && !isPage(ps[over])) continue;
      s.rgba.set(j + 0.5 > y + r * 0.25 ? [226, 222, 205, 255] : [250, 248, 238, 255], 4 * at);
    }
  }
}

/** Pixel art is often saved with each of its pixels as a block of several: this gives it back at one each. */
export function atItsOwnPixels(p: Pixels): Pixels {
  for (let k = 12; k > 1; k--) {
    if (p.width % k || p.height % k) continue;
    const from = (x: number, y: number) => 4 * ((y - (y % k)) * p.width + x - (x % k));
    let even = true;
    for (let y = 0; y < p.height && even; y++) for (let x = 0; x < p.width && even; x++) {
      const i = 4 * (y * p.width + x), j = from(x, y);
      even = p.data[i + 3] === p.data[j + 3] && (p.data[i + 3] === 0 || (p.data[i] === p.data[j] && p.data[i + 1] === p.data[j + 1] && p.data[i + 2] === p.data[j + 2]));
    }
    if (!even) continue;
    const width = p.width / k, height = p.height / k, data = new Uint8ClampedArray(width * height * 4);
    for (let y = 0; y < height; y++) for (let x = 0; x < width; x++) { const j = from(x * k, y * k); data.set(p.data.subarray(j, j + 4), 4 * (y * width + x)); }
    return { width, height, data };
  }
  return p;
}
