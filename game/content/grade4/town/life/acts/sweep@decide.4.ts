// Sweeping the chequered forecourt: one hops only on yellow squares and sweeps only those, a friend only the white ones,
// each square shining when done. They meet over one square in the middle, pull each other's broom off it, go nose to nose,
// sweep each other's feet until both are tickled, laugh back to back and hop home on their own colour.
import type { Dot, Solids } from "../../../../../src/life/draw";
import type { Act, Arm, Face, Hold, Pose } from "../../../../../src/life/figure";

const LOOP = 480;
// The building's squares (forecourt.py), from the middle of the disputed one: `col` columns right of it, `row` 0 near, 1 far.
const W = .75, D = .92, TOP = .12;
const square = (col: number, row: number): [number, number] => [col * W, row * D];
// Where the building.json puts seat 0, from that same middle.
const SEATS = [{ x: 2.005, y: .24, face: 3 as Face }, { x: -2.25, y: D, face: 1 as Face }];
const HOME = [[square(3, 0), square(2, 1), square(1, 0)], [square(-3, 1), square(-2, 0), square(-1, 1)]];

const ease = (t: number) => { const u = Math.max(0, Math.min(1, t)); return u * u * (3 - 2 * u); };
const span = (k: number, a: number, b: number) => (k - a) / (b - a);
const within = (k: number, a: number, b: number) => k >= a && k < b;
type Key = number[]; // frame, then values
const track = (keys: Key[], k: number): number[] => {
  let i = 0;
  while (i < keys.length - 2 && k >= keys[i + 1][0]) i++;
  const a = keys[i], b = keys[i + 1], t = ease(span(k, a[0], b[0]));
  return a.slice(1).map((v, n) => v + (b[n + 1] - v) * t);
};

// ---- where each stands, and the hops
const MEET = 1.02, NOSE = .57, APART = 1, BACK = .55;
const where = [0, 1].map((i): Key[] => {
  const s = i ? -1 : 1, [a, b, c] = HOME[i], d = i * 4;
  // The right-hand one a shade nearer us, so that the other's shadow goes under it and not over it.
  const near = i ? 0 : -.08;
  return [
    [0, ...a], [44 + d, ...a], [58 + d, ...b], [96 + d, ...b], [110 + d, ...c],
    // In to the disputed square from either side, not so near that they hide it.
    [146, ...c], [162, s * MEET, i ? .2 : 0], [244, s * MEET, i ? .2 : 0], [258, s * NOSE, near], [286, s * NOSE, near], [298, s * APART, near],
    [384, s * APART, near], [396, s * BACK, near], [426, s * BACK, near],
    [440, ...c], [444, ...c], [458, ...b], [460, ...b], [474, ...a], [LOOP, ...a],
  ];
});
const HOPS = [0, 1].map((i): [number, number, number][] => {
  const d = i * 4;
  return [[44 + d, 58 + d, .55], [96 + d, 110 + d, .55], [146, 162, .25], [244, 258, .2], [426, 440, .55], [444, 458, .55], [460, 474, .55]];
});
/** When each one's feet are being swept: it hops on the spot. */
const TICKLED = [[[326, 340], [342, 356], [358, 370], [372, 384]], [[298, 312], [312, 326], [350, 364], [366, 378]]];
const hopAt = (i: number, k: number) => {
  for (const [a, b, h] of HOPS[i]) if (within(k, a, b)) return h * Math.sin(Math.PI * span(k, a, b));
  for (const [a, b] of TICKLED[i]) if (within(k, a, b)) return .3 * Math.sin(Math.PI * span(k, a, b));
  return 0;
};

// ---- the broom's head, from its owner's feet: [right, away]
const SWEPT = [[[12, 40], [62, 92], [114, 144]], [[14, 40], [66, 94], [118, 146]]];
/** Before company comes to the middle, side to side just before the feet, inside the square. Yellow takes two long slow
 *  strokes, white three little dabs. */
const stroke = (i: number, k: number): [number, number] | undefined => {
  for (const [a, b] of SWEPT[i]) if (within(k, a, b)) {
    const t = span(k, a, b), n = i ? 3 : 2, edge = Math.min(1, t * 6, (1 - t) * 6);
    return [(i ? .16 : .24) * Math.sin(t * n * Math.PI * 2) * edge, -.4];
  }
};
const broomAt = (i: number, k: number): number[] => {
  const s = i ? -1 : 1, [x, y] = track(where[i], k);
  // On the disputed square (a spot in the act), and pulled off it back toward its owner's side.
  const at = i ? .2 : 0, on = (f: number): Key => [f, s * .16 - s * MEET, (i ? .05 : -.14) - at, 0];
  const off = (f: number): Key => [f, s * .72 - s * MEET, (i ? .55 : -.3) - at, .45];
  const rest: Key = [0, 0, -.4, 0];
  const behind = (f: number): Key => [f, s * .12, -.5, 0];
  // At the other's feet, wherever the two stand, swishing.
  const other = track(where[1 - i], k), atFeet = (swish: number): [number, number, number] => [other[0] - x + s * .36 + swish, other[1] - y - .22, 0];
  const mine = within(k, 298, 326) && i === 0 || within(k, 326, 350) && i === 1 || within(k, 356, 382);
  const move = [
    rest, [146, 0, -.4, 0], on(164),
    // Yellow's turn to pull white's off, then white's to pull yellow's, then both at once.
    ...(i ? [on(176), off(186), off(196), on(204), on(232), off(240)] : [on(202), off(212), off(218), on(226), on(232), off(240)]),
    behind(256), behind(290),
  ];
  if (k < 146) { const p = stroke(i, k); return p ? [...p, 0] : [0, -.4, 0]; }
  if (k < 290) return track(move, k);
  const wait: [number, number, number] = [s * .3, -.45, 0];
  if (k < 384) {
    const from = i ? 326 : 298;
    const at = mine ? atFeet(.2 * Math.sin((k - from) / 12 * Math.PI * 2)) : wait;
    // Eased from one to the other at each change.
    const change = [290, 298, 326, 350, 356, 382].filter((f) => f <= k).pop()!;
    if (k - change < 8 && change > 290) return track([[change, ...broomAt(i, change - 1)], [change + 8, ...at]], k);
    return change === 290 ? track([[290, ...behind(0).slice(1)], [298, ...at]], k) : at;
  }
  // Held upright-ish before them while they laugh, then carried home.
  return track([[384, ...wait], [398, s * .62, -.28, 0], [428, s * .62, -.28, 0], [440, -s * .3, -.4, .1], [460, -s * .3, -.4, .1], [476, 0, -.4, 0], [LOOP, 0, -.4, 0]], k);
};

const STICK = "#724f40";
// The head, row by row from the ground: o its edge, b bristles, l their light side, t the binding.
const HEAD = ["obobo", "olbbo", "olbbo", ".ttt."];
const INKS = [
  { o: "#7c2938", b: "#d57c47", l: "#f4964c", t: "#4e0632" },   // for the yellow squares
  { o: "#233461", b: "#b0d3db", l: "#f6f3ea", t: "#2f4f98" },   // for the white ones
];
const broom = (i: number, k: number): Hold => (_s: Solids, p, hands) => {
  const [bx, by, bz] = broomAt(i, k), low = bz - (p.pose.hop ?? 0), dots: Dot[] = [];
  const [hx, hy, hz] = hands.length > 1 ? [(hands[0][0] + hands[1][0]) / 2, (hands[0][1] + hands[1][1]) / 2, (hands[0][2] + hands[1][2]) / 2] : hands[0];
  const top = low + .5, dx = hx - bx, dy = hy - by, dz = hz - top, l = Math.hypot(dx, dy, dz) || 1, over = 1 + .12 / l;
  for (let n = 0; n <= 24; n++) {
    const t = n / 24 * over;
    dots.push([bx + dx * t, by + dy * t, top + dz * t, STICK]);
  }
  const ink = INKS[i] as Record<string, string>;
  HEAD.forEach((row, j) => [...row].forEach((q, c) => { if (q !== ".") dots.push([bx + (c - 2) * .1 + .001, by, low + .07 + j * .1414, ink[q]]); }));
  // A laugh bursting off beside the head.
  if (within(k, 396, 428) && (k + i * 6) % 14 < 8) {
    const q = i ? -1 : 1, z = (p.eyeline ?? 1.2) + .2, x = q * .66;
    for (const [a, b] of [[0, 0], [q * .1, .14], [q * .2, .28], [q * .2, -.14], [q * .3, -.14], [-q * .1, .28], [-q * .1, .42]]) dots.push([x + a, -.3, z + b, "#faf3e0"]);
  }
  return dots;
};

// ---- the two of them
function pose(i: number, k: number): Pose {
  const s = i ? -1 : 1, seat = SEATS[i], [x, y] = track(where[i], k), d = i * 4;
  const inward: Face = i ? 1 : 3, outward: Face = i ? 3 : 1;
  const sweeping = SWEPT[i].some(([a, b]) => within(k, a - 4, b + 2));
  const face: Face = sweeping ? 0 : within(k, 396, 428) || within(k, 428, 476) ? outward : inward;
  const [bx, by] = broomAt(i, k);
  let arms: Arm[];
  if (face === 0) arms = [[-1, -.14 + .5 * bx, .2, -.2], [1, -.14 - .5 * bx, .2, -.1]];
  else {
    // Hands toward the broom: forward, or back when it is behind them.
    const f = (face === 1 ? 1 : -1) * bx, fwd = Math.max(.08, Math.min(.36, .26 + .14 * f));
    const near = face === 1 ? -1 : 1;
    arms = [[near, .02, fwd + .05, -.24], [-near as -1 | 1, -.04, fwd - .03, -.08]];
  }
  // Reaching across to take the other's broom off.
  const grab = i ? within(k, 204, 218) : within(k, 174, 190);
  if (grab || within(k, 230, 242)) arms = [[i ? -1 : 1, 0, .5, .02], arms[i ? 1 : 0]];
  const tickled = TICKLED[i].some(([a, b]) => within(k, a, b)), laugh = within(k, 396, 428);
  const smug = i ? .08 * Math.max(0, Math.sin(Math.PI * span(k, 210, 224))) : .08 * Math.max(0, Math.sin(Math.PI * span(k, 188, 202)));
  return {
    face: face === seat.face ? undefined : face,
    // Nose to nose they push in twice; laughing, their shoulders shake.
    dx: Math.round((x - seat.x - s * (within(k, 258, 286) ? .08 * Math.sin(Math.PI * span(k, 258, 286) * 2) ** 2 : 0) + (laugh && (k + d) % 8 < 4 ? .06 : 0)) * 1000) / 1000,
    dy: Math.round((y - seat.y) * 1000) / 1000,
    hop: hopAt(i, k) + (smug > 0 ? smug : 0) + (laugh ? .07 * Math.abs(Math.sin((k + d * 2) / 10 * Math.PI)) : 0),
    arms,
    hold: broom(i, k),
    blink: tickled || (laugh && (k + i * 9) % 32 < 26) || [24 + d, 25 + d, 76 + 2 * d, 77 + 2 * d, 158, 159, 236 + d, 237 + d, 468 + d, 469 + d].includes(k),
  };
}

// ---- the shine on a finished square: a flash across it, then a little star that stays until they go home
type Shine = [at: number, col: number, row: number, until: number];
const SHINES: Shine[] = [
  [40, 3, 0, 448], [92, 2, 1, 452], [144, 1, 0, 456],
  [40, -3, 1, 450], [94, -2, 0, 454], [146, -1, 1, 458],
  [390, 0, 0, 462],
];
const shines = (k: number): Dot[] => SHINES.flatMap(([at, col, row, until]): Dot[] => {
  if (!within(k, at, until)) return [];
  const [cx, cy] = square(col, row), yellow = (((col + row) % 2) + 2) % 2 === 1;
  const tip = yellow ? "#ffeea2" : "#7bb4e0", core = yellow ? "#faf3e0" : "#5596c4";
  // In pixels from the square's middle.
  const dot = (a: number, b: number, c: string): Dot => [cx + a * .1 + .001, cy + b * .1414, TOP, c];
  const age = k - at, out: Dot[] = [];
  if (age < 12) {
    // The glint runs over the whole square, corner to corner, inside its edges.
    const run = -4 + Math.floor(age * .9);
    for (let b = -2; b <= 2; b++) for (const a of [run + b, run + b + 1]) if (a >= -3 && a <= 2) out.push(dot(a, b, "#ffffff"));
  }
  // The star sits in a far corner, clear of the feet; it dims just before it goes.
  // (the near side of a far square: the window boxes reach over its back)
  const a = 2, b = row ? -1 : 1, twinkle = age < 20 || (k + col * 13) % 48 < 8;
  if (until - k < 6) return [...out, dot(a, b, tip)];
  out.push(dot(a, b, "#ffffff"), dot(a - 1, b, core), dot(a + 1, b, core), dot(a, b - 1, core), dot(a, b + 1, core));
  if (twinkle) out.push(dot(a - 2, b, tip), dot(a, b - 2, tip), dot(a, b + 2, tip), dot(-2, -2, "#ffffff"));
  return out;
});

export default {
  loop: LOOP,
  when: ["morning", "lunch"],
  seats: SEATS,
  least: 2,
  pose: (i, k) => pose(i, ((k % LOOP) + LOOP) % LOOP),
  flat: [(_s, k) => shines(k)],
} satisfies Act;
