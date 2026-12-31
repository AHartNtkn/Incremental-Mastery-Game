import type { Dot, Solids, V3 } from "../../../../../src/life/draw";
import type { Act, Arm, Body, Face, Pose } from "../../../../../src/life/figure";

// The giant sunflower on the flower shop's roof (buildings/along.1, sunflower.py). Somebody shows us a feather with a sly
// look and tickles the flower under its chin. Nothing. Again: a petal twitches. A face shows in its dark middle, lips
// pressed tight; once more, and it shakes with laughter and showers seeds. They run after them with a hat: one, two, and
// the third on the nose. Then the flower bends down and tickles them back with a leaf until they roll about, and stands
// there again, very innocent.
//
// The flower's head is pixels of sunflower.png, copied exactly: columns and rows are the layer's.

/** Frame and value, eased from one to the next. */
type Way = [number, number][];
const ease = (t: number) => t * t * (3 - 2 * t);
function on(way: Way, k: number) {
  const n = way.findIndex(([at]) => at > k);
  if (n < 1) return way[n ? way.length - 1 : 0][1];
  const [a, from] = way[n - 1], [b, to] = way[n];
  return from + (to - from) * ease((k - a) / (b - a));
}
const within = (k: number, a: number, b: number) => k >= a && k < b;

const LOOP = 336;
const TICKLES: [number, number][] = [[52, 82], [104, 126], [156, 180]];
const TWITCH = 120, FACE = 136, LAUGH = 176, CALM = 232, CATCH = [200, 218, 236], BEND = 254, LET = 304, GONE = 314;

// The seat is under the flower's chin; they stand to its left.
const DX: Way = [[8, 0], [20, -.7], [180, -.7], [196, -1.2], [204, -1.2], [216, -.3], [220, -.3], [232, -.8], [250, -.8], [260, -1.6], [312, -1.6], [328, 0]];
const WALKS: [number, number][] = [[8, 20], [183, 196], [204, 216], [221, 232], [250, 260], [314, 328]];

// The flower's head: the petals (c d f g h) and the dark middle (a b e i j k), from column X0 and row Y0 down.
const X0 = 143, Y0 = 26;
const HEAD = [
  "                          aabbaabb",
  "                        bacccdcccceb",
  "                      bacccccdcccddcbe",
  "                      accccccdcccdfccb",
  "                     bcccdcddfdddfgccde",
  "                     bcccdddfgddfgccdfh",
  "                    bcddddfibbeeiddddfde",
  "                    fccfffbaaabbejffgcde",
  "                     fccdbaaaaabeeiccdde",
  "                     ggdfbaaaabbeejgddfh",
  "                     ggggbaaabbbeejgfgh",
  "                      gggebbbbbeejjgffh",
  "                        giebbeeejjkggh",
  "                          eeeeejjkgg h",
  "                           ijjjjkgg",
  "                            kkkkgg",
];
const INKS: Record<string, string> = { a: "#8d7165", b: "#8b5846", c: "#f9cc69", d: "#e3b347", e: "#724f40", f: "#c39d63", g: "#a48976", h: "#4c3d48", i: "#3a2532", j: "#5e3b32", k: "#230820" };

/** A pixel of the building's picture (or, moved, near it) as a dot of a piece that stands `sy` behind the seat. */
const pixel = (px: number, py: number, colour: string, sy: number): Dot => [(px - 168.5) / 10, -sy, (54.5 - py) / Math.SQRT1_2 / 10, colour];

/** How far the head has moved from its place, in pixels right and down. */
function head(k: number): [number, number] {
  if (within(k, LAUGH, CALM)) return [[-1, 0, 1, 0][Math.floor((k - LAUGH) / 4) % 4], [0, -1, 0, 0][Math.floor((k - LAUGH) / 4) % 4]];
  const bent = on([[BEND - 8, 0], [BEND + 6, 1], [LET, 1], [LET + 10, 0]], k);
  return [-Math.round(3 * bent), Math.round(3 * bent) + (bent === 1 && k % 8 < 4 ? 1 : 0)];
}

function flower(k: number): Dot[] | void {
  const [mx, my] = head(k), twitch = within(k, TWITCH, TWITCH + 4) || within(k, TWITCH + 8, TWITCH + 12), face = within(k, FACE, GONE);
  if (!mx && !my && !twitch && !face) return [];
  const dots: Dot[] = [], put = (col: number, row: number, c: string) => dots.push(pixel(X0 + col, Y0 + row, c, .1));
  // Where it has left, only petals.
  if (mx || my) HEAD.forEach((line, row) => [...line].forEach((c, col) => c !== " " && put(col, row, "abeijk".includes(c) ? INKS.d : INKS[c])));
  // Shaking, all of it moves. Bending down, it stretches: new petals below, and the middle lowered among them.
  const bending = Math.abs(mx) > 1 || my > 1, has = (col: number, row: number) => (HEAD[row]?.[col] ?? " ") !== " ";
  HEAD.forEach((line, row) => [...line].forEach((c, col) => c !== " " && (!bending || "abeijk".includes(c) || !has(col + mx, row + my)) && put(col + mx, row + my, INKS[c])));
  // One petal, out and back, and again.
  if (twitch) HEAD.forEach((line, row) => [...line].forEach((c, col) => col >= 36 && row >= 2 && row <= 8 && c !== " " && put(col + 3, row - 1, row === 2 || col === line.length - 1 ? INKS.f : INKS.c)));
  if (!face) return dots;
  const at = (col: number, row: number, c: string) => put(col + mx, row + my, c), CREAM = "#faf3e0", DARK = "#230820";
  // The middle, made plain, so that the face reads.
  for (let row = 6; row <= 13; row++) for (let col = 26; col <= 36; col++) if (((col - 31) / 5.2) ** 2 + ((row - 9.6) / 4.6) ** 2 <= 1) at(col, row, "#5e3b32");
  // Two shut eyes.
  for (const x of [28, 34]) for (const [dx, dy] of [[-1, 1], [0, 0], [1, 1]]) at(x + dx, 7 + dy, CREAM);
  for (const x of [27, 35]) at(x, 10, "#eeada4"), at(x, 11, "#eeada4");
  if (within(k, LAUGH, CALM) || within(k, BEND, LET)) {
    // Laughing out loud.
    for (let x = 28; x <= 34; x++) at(x, 10, CREAM);
    for (let x = 29; x <= 33; x++) at(x, 11, DARK), at(x, 12, x > 29 && x < 33 ? "#e16052" : DARK);
    for (let x = 30; x <= 32; x++) at(x, 13, DARK);
  } else if (k >= LET) {
    for (const [x, y] of [[29, 11], [30, 12], [31, 12], [32, 12], [33, 11]]) at(x, y, CREAM);
  } else {
    // Lips pressed tight, wobbling.
    const w = within(k, TICKLES[2][0], LAUGH) && k % 6 < 3 ? 1 : 0;
    for (let x = 29; x <= 33; x++) at(x, 11 + (x % 2 ? 0 : w), CREAM);
    at(28, 10, CREAM), at(34, 10, CREAM);
  }
  return dots;
}

/** A seed, two wide and three high with its pale stripe, at column x and row y of the layer. */
const SEED: [number, number, string][] = [[0, 0, "#230820"], [1, 0, "#230820"], [0, 1, "#faf3e0"], [1, 1, "#3a2532"], [0, 2, "#230820"], [1, 2, "#230820"]];
const seed = (x: number, y: number, sy: number) => SEED.map(([a, b, c]) => pixel(Math.round(x) + a, Math.round(y) + b, c, sy));

/** One of the three that count, near enough to be seen on a nose. */
const BIG: [number, number, string][] = [[1, 0, "#230820"], [0, 1, "#230820"], [1, 1, "#faf3e0"], [2, 1, "#230820"], [0, 2, "#230820"], [1, 2, "#faf3e0"], [2, 2, "#230820"], [1, 3, "#230820"]];
/** The seeds it showers: when each leaves, and the column and row where it comes to rest on the roof. */
const SHOWER = [[178, 164, 62], [182, 170, 57], [186, 159, 68], [190, 167, 72], [195, 170, 65], [199, 161, 74], [205, 164, 55], [210, 169, 77], [216, 160, 60], [222, 166, 67]];
function shower(k: number): Dot[] {
  return SHOWER.flatMap(([from, x, y], i): Dot[] => {
    const t = (k - from) / 16;
    if (t < 0 || k >= 270 + i * 4) return [];
    const x0 = 171 + (i * 3) % 8, y0 = 39;
    if (t >= 1) return seed(x, y, -.3);
    return seed(x0 + (x - x0) * t, y0 + (y - y0) * t * t - 8 * t * (1 - t), -.3);
  });
}

/** The leaf it tickles them with, on its own long stalk. */
function leaf(k: number): Dot[] | void {
  const out = on([[BEND, 0], [BEND + 12, 1], [LET - 4, 1], [LET + 6, 0]], k);
  if (out <= 0) return [];
  const dots: Dot[] = [], put = (x: number, y: number, c: string) => dots.push(pixel(Math.round(x), Math.round(y), c, -.4));
  const wag = out === 1 ? [0, -1, -2, -1, 0, 1][Math.floor(k / 2) % 6] : 0, root = [172, 46], tip = [172 - 17 * out, 46 + 7 * out + wag];
  const mid = [(root[0] + tip[0]) / 2 + 2, root[1] - 3];
  const along = (t: number) => [0, 1].map((i) => (1 - t) ** 2 * root[i] + 2 * t * (1 - t) * mid[i] + t * t * tip[i]);
  for (let i = 0; i <= 24; i++) { const [x, y] = along(i / 30); put(x, y, "#568559"); put(x, y + 1, "#2d514a"); }
  // The blade, broad in its middle and pointed.
  const [bx, by] = along(.45), long = Math.hypot(tip[0] - bx, tip[1] - by);
  if (long < 2) return dots;
  const ux = (tip[0] - bx) / long, uy = (tip[1] - by) / long;
  for (let y = Math.floor(by) - 8; y <= by + 10; y++) for (let x = Math.floor(bx) - 12; x <= bx + 6; x++) {
    const a = ((x - bx) * ux + (y - by) * uy) / long, b = (x - bx) * -uy + (y - by) * ux, wide = 4 * Math.sin(Math.PI * Math.min(1, Math.max(0, a)));
    if (a < 0 || a > 1.05 || Math.abs(b) > wide + .4) continue;
    put(x, y, Math.abs(b) > wide - .7 ? "#1e3841" : Math.abs(b) < .6 ? "#437454" : b * ux > 0 ? "#98ca6c" : "#a5da74");
  }
  return dots;
}

/** A feather in the hand, its tip at column-and-height `tip`: pixels right of them and up from their feet. */
function feather(hand: V3, tip: [number, number]): Dot[] {
  const dots: Dot[] = [], a = [hand[0] * 10, (hand[1] + hand[2]) * Math.SQRT1_2 * 10];
  const dx = tip[0] - a[0], dy = tip[1] - a[1], long = Math.hypot(dx, dy) || 1, n = [-dy / long, dx / long];
  const put = (x: number, y: number, c: string) => dots.push([(Math.floor(x) + .5) / 10, -.6, (Math.floor(y) + .5) / Math.SQRT1_2 / 10 + .6, c]);
  const vane = Math.min(long, 10), from = 1 - vane / long;
  for (let i = 0; i <= long * 2; i++) {
    const t = i / (long * 2), x = a[0] + dx * t, y = a[1] + dy * t, v = (t - from) / (1 - from);
    if (v > 0) {
      const wide = 2.2 * Math.sin(Math.PI * (.12 + .88 * v));
      for (let w = -wide; w <= wide; w += .5) put(x + n[0] * w, y + n[1] * w, v > .82 ? "#faf3e0" : Math.abs(w) > wide - .8 ? "#3d6db5" : "#7bb4e0");
    }
    put(x, y, "#faf3e0");
  }
  return dots;
}

/** A straw hat held upside down, its mouth about `at`, with what has been caught sticking out of it. */
const HAT = ["  sssssssss  ", "sssdddddddsss", " SSsssssssSS ", "   rrrrrrr   ", "   sssssSS   ", "    sssSS    "];
const STRAW: Record<string, string> = { s: "#e9dabc", S: "#c39d63", d: "#5e3b32", r: "#c34a48" };
function hat(at: V3, seeds: number): Dot[] {
  const x0 = Math.round(at[0] * 10) - 6, y0 = Math.round((at[1] + at[2]) * Math.SQRT1_2 * 10) + 1;
  const dot = (x: number, y: number, c: string): Dot => [(x0 + x + .5) / 10, -.9, (y0 - y + .5) / Math.SQRT1_2 / 10 + .9, c];
  const dots = HAT.flatMap((line, y) => [...line].flatMap((c, x) => (c === " " ? [] : [dot(x, y, STRAW[c])])));
  for (let i = 0; i < seeds; i++) dots.push(...SEED.map(([a, b, c]) => dot(3 + i * 5 + a, b - 1, c)));
  return dots;
}

function pose(_seat: number, k: number): Pose {
  const dx = on(DX, k), dy = on([[250, 0], [260, -.6], [312, -.6], [326, 0]], k), walk = WALKS.find(([a, b]) => within(k, a, b));
  const face: Face = k < 8 ? 1 : k < 20 ? 3 : k < 46 ? 0 : k < 84 ? 1 : k < 100 ? 0 : k < 128 ? 1 : k < 150 ? (k < 138 ? 0 : 1) : k < 183 ? 1
    : k < 199 ? 3 : k < 204 ? 0 : k < 219 ? 1 : k < 221 ? 0 : k < 232 ? 3 : k < 250 ? 0 : k < 260 ? 3 : k < 268 ? 1
    : k < 298 ? ([1, 0, 3, 0] as const)[Math.floor((k - 268) / 6) % 4] : k < 314 ? 0 : 1;
  const p: Pose = { dx, dy, face, step: walk ? Math.floor((k - walk[0]) / 3) % 4 : undefined };
  p.blink = [4, 5, 92, 93, 146, 147, 310, 311, 318, 319].includes(k);
  const tickle = TICKLES.find(([a, b]) => within(k, a - 4, b));
  if (within(k, 22, 46)) {
    // The feather, up for us to see, and a sly look: aside at the flower, then a wink.
    p.arms = [[1, .32, .06, .22]];
    p.look = within(k, 28, 36) ? [1, 0] : undefined;
    p.wink = within(k, 38, 44) ? -1 : undefined;
    p.lean = on([[22, 0], [28, -.07], [44, -.07], [48, 0]], k) || undefined;
  } else if (tickle) {
    const going = k >= tickle[0] + 4;
    p.arms = [[1, -.1, .36, .24], [-1, .1, 0, -.35]];
    p.lean = .08;
    p.hop = going ? .12 : .06;
    p.look = [1, 1];
  } else if (within(k, 82, 104)) {
    // Nothing at all? They ask us.
    p.arms = [[1, .2, .1, -.15], [-1, .4, 0, .1]];
    p.look = within(k, 94, 100) ? [1, 1] : undefined;
  } else if (within(k, 126, 156)) {
    // They have seen something.
    p.arms = [[1, .06, .3, -.12]];
    p.lean = on([[126, 0], [130, -.1], [148, -.1], [156, 0]], k) || undefined;
    p.look = k < 138 ? [1, 0] : [1, 1];
  } else if (within(k, LAUGH + 4, 250)) {
    const nose = k >= CATCH[2];
    p.arms = k >= 232 ? [[1, .42, 0, -.22], [-1, .2, .05, -.3]] : face % 2 ? [[1, -.2, .38, .1], [-1, -.2, .38, .1]] : [[1, -.12, .34, -.02], [-1, -.12, .34, -.02]];
    p.look = nose ? (within(k, CATCH[2] + 3, 250) ? [0, -1] : undefined) : [face === 3 ? -1 : 1, 1];
    p.blink = within(k, CATCH[2], CATCH[2] + 3);
  } else if (within(k, 260, 268)) {
    p.arms = [[1, .3, .1, .2], [-1, .3, .1, .2]];
    p.lean = -.1;
    p.blink = k >= 264;
  } else if (within(k, 268, 298)) {
    // Down they go, kicking and giggling.
    const t = Math.floor((k - 268) / 4) % 2;
    p.sit = true;
    p.hop = [0, .1, .18, .1][Math.floor((k - 268) / 2) % 4];
    p.legs = t ? [[.2, .25, .55], [.15, .4, .05]] : [[.15, .4, .05], [.2, .25, .55]];
    p.arms = t ? [[1, .35, .1, .28], [-1, .4, .1, -.05]] : [[1, .4, .1, -.05], [-1, .35, .1, .28]];
    p.lean = [.13, .05, -.13, -.05][Math.floor((k - 268) / 3) % 4];
    p.dx = dx + [0, -.2, 0, .15][Math.floor((k - 268) / 6) % 4];
    p.blink = true;
  } else if (within(k, 298, 308)) {
    p.sit = true;
    p.look = [1, 1];
  }
  // The feather stays in their hand between one tickle and the next.
  if (within(k, 46, LAUGH + 4)) p.arms ??= [[1, -.02, .3, .1]];
  p.hold = (s, body, hands) => hold(s, body, hands, k, p.dx ?? 0);
  return p;
}

function hold(s: Solids, p: Body, hands: V3[], k: number, dx: number): Dot[] {
  // Where column x and row y of the building's picture are from their feet, in pixels right and up.
  const from = (px: number, py: number): [number, number] => [px - 168.5 - dx * 10, 54.5 - py];
  if (within(k, 22, 46)) return feather(hands[0], [hands[0][0] * 10 + 3, (hands[0][1] + hands[0][2]) * 7.07 + 12]);
  if (within(k, 46, LAUGH + 4)) {
    const tickle = TICKLES.find(([a, b]) => within(k, a, b)), [x, y] = from(173, 41);
    const wag = tickle ? [0, 1, 2, 1, 0, -1, -2, -1][Math.floor((k - tickle[0]) / 2) % 8] : 0;
    // Held back from the chin between one tickle and the next.
    if (within(k, 82, 100)) return feather(hands[0], [hands[0][0] * 10 + 2, (hands[0][1] + hands[0][2]) * 7.07 + 10]);
    if (!tickle) return feather(hands[0], [x - 4, y - 5]);
    return feather(hands[0], [x + wag, y + (Math.abs(wag) > 1 ? 1 : 0)]);
  }
  if (!within(k, LAUGH + 4, 250)) return [];
  // How high their eyes are, and how far forward their face is.
  const eye = p.eyeline ?? 1.2;
  const front = -Math.min(0, ...s.list.filter((q) => q.lo[0] <= 0 && q.hi[0] >= 0 && q.lo[2] <= eye - .2 && q.hi[2] >= eye - .2).map((q) => q.lo[1]));
  const caught = k >= CATCH[1] ? 2 : k >= CATCH[0] ? 1 : 0;
  const mid: V3 = hands.length > 1 ? [(hands[0][0] + hands[1][0]) / 2, (hands[0][1] + hands[1][1]) / 2, (hands[0][2] + hands[1][2]) / 2] : [0, -.5, .7];
  const rim: V3 = k >= 232 ? [1.15, -.3, .45] : [mid[0] + p.fx * .2, mid[1] + p.fy * .1, mid[2] + .12];
  const dots = hat(rim, caught);
  // The three that count, from the flower down to the hat, the hat, and the nose.
  CATCH.forEach((end, i) => {
    const t = (k - end + 16) / 16;
    if (t < 0 || (i < 2 && t >= 1)) return;
    const to: [number, number] = i < 2 ? [rim[0] * 10 - 1, (rim[1] + rim[2]) * 7.07 + 1] : [-1.5, (eye - front) * 7.07 - 3];
    const start = from(170 + i * 3, 38), u = Math.min(1, t);
    const x = Math.round(start[0] + (to[0] - start[0]) * u), y = Math.round(start[1] + (to[1] - start[1]) * u * u + 7 * u * (1 - u));
    dots.push(...BIG.map(([a, b, c]): Dot => [(x + a + .5) / 10, -.9, (y - b + .5) / Math.SQRT1_2 / 10 + .9, c]));
  });
  return dots;
}

const act: Act = {
  loop: LOOP,
  when: [],
  least: 1,
  seats: [{ x: 0, y: 0, face: 1 }],
  pose,
  stand: [
    { x: 0, y: .1, draw: (_s, k) => flower(k) },
    { x: 0, y: -.3, draw: (_s, k) => shower(k) },
    { x: 0, y: -.4, draw: (_s, k) => leaf(k) },
  ],
};
export default act;
