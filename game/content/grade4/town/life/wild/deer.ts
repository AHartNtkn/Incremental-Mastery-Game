import type { Animal } from "../../../../../src/life/wild";
import { px } from "../../../../../src/life/pixels";

/** A roe deer in its red summer coat, and now and then a spotted fawn: it grazes, looks about, and strolls a few steps. */

// h lit back, m coat, d shaded coat, c cream, i inner ear, k eye and nose.
const COAT: Record<string, string> = { h: "#d57c47", m: "#a57c5f", d: "#8b5846", c: "#e9dabc", i: "#eeada4", k: "#230820", w: "#faf3e0" };
const EDGE: Record<string, string> = { [COAT.h]: "#8b5846", [COAT.m]: "#5e3b32", [COAT.d]: "#4e2c2f", [COAT.c]: "#a48976" };

type Build = {
  body: string[]; legs: number; /** columns of the far and near legs, hind then fore */ at: [number, number, number, number];
  neck: [number, number]; thick: number; heads: [number, number][];
  up: string[]; down: string[]; mid: number; tail: number;
};
const DOE: Build = {
  body: [
    "..hhhhhhhhh....",
    ".chhhhhhhhhhhh.",
    "wcmmmmmmmmmmmm.",
    "wcmmmmmmmmmmmm.",
    ".cdmmmmmmmmmmm.",
    "..ddddddddddd..",
  ],
  legs: 6, at: [4, 2, 13, 11], neck: [11.5, 10], thick: 4,
  // Where the head's picture hangs: its column and top row, from held high to in the grass.
  heads: [[12, 20], [14, 18], [15, 14], [15, 10], [15, 6]],
  up: [
    "d...d...",
    "di.di...",
    ".mimm...",
    ".hhhhh..",
    ".mmkmmc.",
    ".mmmmcck",
    "..mmccc.",
  ],
  down: [
    "d.d....",
    "dddi...",
    ".mhhh..",
    ".mmkmm.",
    "..mmmmc",
    "...mmcc",
    "....cck",
  ],
  mid: 7, tail: 11,
};
const FAWN: Build = {
  body: [
    ".hhhhhhh..",
    "chwhhwhhhh",
    "wmmmwmmwmm",
    ".cmmmmmmm.",
    "..ddddddd.",
  ],
  legs: 5, at: [3, 1, 9, 7], neck: [7.5, 8], thick: 3,
  heads: [[7, 16], [8, 14], [9, 12], [9, 8], [9, 6]],
  up: [
    "d..d...",
    "dimi...",
    ".mhhh..",
    ".mmkmc.",
    ".mmmcck",
    "..mcc..",
  ],
  down: [
    "d.d...",
    "ddhh..",
    ".mkmm.",
    "..mmmc",
    "...mck",
  ],
  mid: 5, tail: 9,
};

type Pose = { left: boolean; fawn: boolean; neck: number; ear: boolean; tail: boolean; walk: number; chew: boolean };
const key = (p: Pose) => [p.left, p.fawn, p.neck, p.ear, p.tail, p.walk, p.chew].map(Number).join(",");
const pose = (k: string): Pose => {
  const [left, fawn, neck, ear, tail, walk, chew] = k.split(",").map(Number);
  return { left: !!left, fawn: !!fawn, neck, ear: !!ear, tail: !!tail, walk, chew: !!chew };
};

function paint(p: Pose) {
  const b = p.fawn ? FAWN : DOE, grid = new Map<string, [number, number, string]>();
  const set = (c: number, r: number, colour: string) => grid.set(`${c},${r}`, [c, r, colour]);
  const rows = (art: string[], c: number, r: number) => art.forEach((row, j) => [...row].forEach((q, i) => q in COAT && set(c + i, r - j, COAT[q])));
  const top = b.legs + b.body.length - 1;

  // Legs: a diagonal pair steps together, a foot going forward lifting a pixel off the grass.
  const gait = [[1, 0], [0, 1], [-1, 0], [0, 0]];
  b.at.forEach((c, i) => {
    const near = i % 2 === 1, hind = i < 2;
    const [swing, lift] = p.walk ? gait[(p.walk - 1 + (near === hind ? 0 : 2)) % 4] : [0, 0];
    const coat = near ? COAT.m : COAT.d;
    for (let r = lift; r <= b.legs; r++) {
      const x = c + (r < 3 ? swing : 0);
      set(x, r, r === lift ? "#3a2532" : coat);
      if (r >= b.legs - 1) set(x + (hind ? 1 : -1), r, coat);
    }
  });
  rows(b.body, 0, top);
  // The white tail: down against the rump, or flicked up.
  if (p.tail) { set(-1, b.tail, COAT.w); set(-1, b.tail + 1, COAT.w); set(0, b.tail, COAT.w); }
  else set(-1, b.tail - 2, COAT.c);

  // The neck, from the shoulders to the back of the head.
  const head = p.neck < 3 ? b.up : b.down, [hc, hr] = b.heads[p.neck], bob = p.chew ? 1 : 0;
  const from = b.neck, to: [number, number] = [hc + 2, hr - (p.neck < 3 ? 4 : 3) - bob];
  for (let n = 0; n <= 24; n++) {
    const t = n / 24, x = from[0] + (to[0] - from[0]) * t, y = from[1] + (to[1] - from[1]) * t, half = (b.thick * (1 - .4 * t)) / 2;
    for (let c = Math.floor(x - half); c <= x + half; c++)
      for (let r = Math.floor(y - half); r <= y + half; r++)
        if (Math.hypot(c - x, r - y) <= half) set(c, r, c > x + .4 && p.neck < 2 && t > .4 ? COAT.c : r > y ? COAT.h : COAT.m);
  }
  // A flicked ear swings back.
  const art = p.ear ? [head[0].replace(/^d(\.+)d/, ".$1d"), ...head.slice(1)] : head;
  rows(art, hc, hr - bob);
  if (p.ear) { set(hc - 1, hr - 1 - bob, COAT.d); set(hc, hr - 2 - bob, COAT.d); }

  // As on everything in town, only the edge away from the sun is darker. Legs are a pixel wide and keep their colour.
  const body = [...grid.values()].map(([c, r, colour]): [number, number, string] => {
    const edge = r >= b.legs && (!grid.has(`${c},${r - 1}`) || !grid.has(`${c + 1},${r}`)) && !(c >= hc && r > hr - 3 - bob);
    return [c, r, edge ? (EDGE[colour] ?? colour) : colour];
  });
  // Its shadow on the meadow, back and to the right.
  const shade: [number, number, string][] = [];
  const [a, z] = [b.at[1], b.at[2]];
  for (const [r, l, e] of [[1, a + 1, z + 2], [0, a, z + 3], [-1, a + 2, z + 1]])
    for (let c = l; c <= e; c++) if (!grid.has(`${c},${r}`)) shade.push([c, r, "#629265"]);
  return [...shade, ...body];
}

const FPS = 12, LOOP = 48 * FPS, FAR = 14;

export default {
  size: { w: 44, h: 30, foot: 26 },
  loop: LOOP,
  reach: { x: 24, y: 8 },
  step(k, n) {
    const t = ((k + n * 173) % LOOP) / FPS, fawn = n % 3 === 2, first = n % 2 === 1;
    const within = (from: number, to: number) => t >= from && t < to;
    // Head: 0 held high, 4 in the grass; down and up take a second.
    let neck = 0;
    for (const [down, up] of [[5, 15], [26, 35]])
      if (within(down, up + 1)) neck = t < down + 1 ? 1 + Math.floor((t - down) * 4) : t < up ? 4 : 3 - Math.floor((t - up) * 4);
    let x = 0, walk = 0, left = first;
    const stroll = (from: number) => Math.round(((t - from) / 4) * FAR);
    if (within(20, 24)) x = stroll(20);
    else if (within(24, 40)) x = FAR;
    else if (within(40, 44)) x = FAR - stroll(40);
    if (within(20, 24) || within(40, 44)) walk = 1 + (Math.floor(t * 4) % 4);
    if (within(38.5, 45.5)) left = !first;
    const ear = [2.5, 2.9, 17.5, 23, 31, 37, 46].some((s) => within(s, s + .2));
    const tail = [4, 10, 10.5, 19, 30, 45].some((s) => within(s, s + .25));
    const chew = neck === 4 && Math.floor(t * 2) % 3 === 0;
    return { key: key({ left, fawn, neck, ear, tail, walk, chew }), x: (first ? -1 : 1) * x };
  },
  draw(_, k) {
    const p = pose(k), mid = (p.fawn ? FAWN : DOE).mid;
    return paint(p).map(([c, r, colour]) => px(p.left ? mid - c : c - mid, r, colour));
  },
} satisfies Animal;
