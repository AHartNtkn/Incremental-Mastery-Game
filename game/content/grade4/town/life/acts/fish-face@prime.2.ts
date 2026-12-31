import { draw, rgbOf, type Dot, type Solids, type V3 } from "../../../../../src/life/draw";
import type { Act, Arm, Body, Face, Pose } from "../../../../../src/life/figure";
import { px, stamp } from "../../../../../src/life/pixels";

// Fish lips at King Eleven's left bubble window (buildings/prime.2, bubble-windows.py): they press their nose to the glass,
// step aside to show off their best fish, and a real one comes up in the window, swells the bubble right out and does it far
// better. They try once more, bow to the champion, stagger off, and come back.
//
// The glass is bubble-windows.png's, columns 123 to 128 and rows 96 to 101 of the left window. The fish is drawn about the
// point between its four middle pixels, and nothing of it leaves the round of the glass, or of the bubble the glass swells to.

/** The glass's middle, in rows above the ground, and its radius at rest and swollen, in pixels. */
const MIDDLE = 9, FLAT = 3, FULL = 6;

const WATER = "#3e609d", RIM = "#9fd6e6", SHINE = "#faf3e0", INK = "#0d021e", WHITE = "#faf3e0";
const ORANGE = "#f39a3d", FIN = "#d9602f", LIP = "#ee6f7c", GAPE = "#6f0f32", LIMB = "#2b2140";

/** Frame and value, eased from one to the next. */
type Way = [number, number][];
const ease = (t: number) => t * t * (3 - 2 * t);
function on(way: Way, k: number) {
  const n = way.findIndex(([at]) => at > k);
  if (n < 1) return way[n ? way.length - 1 : 0][1];
  const [a, from] = way[n - 1], [b, to] = way[n];
  return from + (to - from) * ease((k - a) / (b - a));
}
const within = (k: number, ...spans: [number, number][]) => spans.some(([a, b]) => k >= a && k < b);

// The fish, small as the glass is and big as the bubble gets; its lips pursed wide open or nearly shut.
const SMALL = [
  " OOOO ",
  "WWOOWW",
  "WKOOKW",
  "OOLLOO",
  "FLGGLF",
  " OLLO ",
];
const BIG = [
  "    OOOO    ",
  "  OOOOOOOO  ",
  " WWWOOOOWWW ",
  "WWWWWOOWWWWW",
  "WWKKWOOWKKWW",
  "WWKKWOOWKKWW",
  "OWWWOOOOWWWO",
  "OOOOLLLLOOOO",
  "FOOLLGGLLOOF",
  "FFOLLGGLLOFF",
  " FOOLLLLOOF ",
  "    OOOO    ",
];

/** How far the fish has come up into the window, in rows short of all the way. */
const SUNK: Way = [[54, 7], [66, 0], [190, 0], [202, 7]];
/** The radius of the glass as it swells. */
const SWELL: Way = [[96, FLAT], [110, FULL], [116, FULL - .4], [122, FULL], [184, FULL], [196, FLAT]];

function fish(k: number): Dot[] | void {
  if (k < 55 || k >= 201) return;
  const r = on(SWELL, k), big = r > 4.4, art = big ? BIG : SMALL, half = art.length / 2;
  const sunk = Math.round(on(SUNK, k)), bob = big && within(k, [156, 162], [168, 174]) ? -1 : 0;
  // Fish lips: a slow gulp now and then, and much quicker to nobody's surprise when it is showing off.
  const shut = within(k, [72, 76], [88, 92], [112, 116], [126, 130], [138, 142]);
  const blink = within(k, [78, 80], [101, 103], [146, 148]), smug = within(k, [152, 182]);
  const marks = new Map<string, string>();
  art.forEach((row, j) => [...row].forEach((q, i) => {
    let colour = { O: ORANGE, F: FIN, W: WHITE, K: INK, L: LIP, G: GAPE }[q];
    // Lids come down over the eyes; pleased, they are two happy arcs.
    if ((blink || smug) && (q === "W" || q === "K")) colour = ORANGE;
    if (shut && q === "G") colour = LIP;
    if (colour) marks.set(`${i - half},${half - 1 - j + bob - sunk}`, colour);
  }));
  if (blink || smug) for (const side of [-1, 1]) {
    const arc = big ? (smug ? [[1, 1], [2, 2], [3, 2], [4, 1]] : [[1, 1], [2, 1], [3, 1], [4, 1]]) : [[1, 0], [2, 0]];
    for (const [c, up] of arc) marks.set(`${side < 0 ? -c - 1 : c},${up + bob}`, INK);
  }
  // Bubbles from the lips, up the side of the glass.
  if (within(k, [68, 190])) for (const [start, c] of [[0, -1], [13, 1], [27, 0]]) {
    const t = ((k + start) % 40) / 40, up = Math.floor(-2 + t * (r + 3));
    const x = Math.round(c * (r - 1.5) + Math.sin(t * 7)) - (c < 0 ? 0 : 1);
    marks.set(`${x},${up}`, SHINE);
    if (big && t > .5) { marks.set(`${x + 1},${up}`, RIM); marks.set(`${x},${up + 1}`, RIM); }
  }
  const dots: Dot[] = [], n = Math.ceil(r) + 1, swollen = r > FLAT + .2;
  for (let c = -n; c < n; c++) for (let q = -n; q < n; q++) {
    const d = Math.hypot(c + .5, q + .5), mark = marks.get(`${c},${q}`);
    // At rest the building's own glass shows, with its light, wherever there is nothing of the fish.
    if (d <= r) { if (mark || swollen) dots.push(px(c, MIDDLE + q, mark ?? WATER)); }
    // The bubble's own skin, with the light on it.
    else if (swollen && d <= r + 1) dots.push(px(c, MIDDLE + q, c < 0 && q >= 0 ? SHINE : RIM));
  }
  return dots;
}

/** Their own face's fish: a small pink pucker, cheeks sucked in either side of it, and fins at their hands. */
function pucker(open: boolean) {
  return (s: Solids, p: Body, hands: V3[]): Dot[] => {
    // A kind that draws its own eyes has no eyeline: they are a little under the top of its head.
    const eye = p.eyeline ?? Math.max(...s.list.map((q) => q.hi[2])) - .3;
    // Those with their eyes low down wear their lips closer under them.
    const under = eye < 1.1 ? 1 : 2;
    const front = Math.max(0, ...s.list.filter((q) => q.lo[2] <= eye && q.hi[2] >= eye).map((q) => -q.lo[1])) + .02;
    const own = draw((o) => { o.list = s.list.slice(); }, 44, 48, 38);
    const dot = (c: number, row: number, colour: string): Dot => [(c + .5) / 10, -front, eye - row * .1414, colour];
    // The hollows are their own colour, darker.
    const hollow = (c: number, row: number): Dot[] => {
      const j = 37 - Math.floor((eye - row * .1414 - front) * 10 * Math.SQRT1_2), at = (j * 44 + 22 + c) * 4;
      if (j < 0 || j >= 48 || own.data[at + 3] < 255) return [];
      const dark = [0, 1, 2].map((i) => Math.round(own.data[at + i] * [.62, .5, .66][i]).toString(16).padStart(2, "0"));
      return [dot(c, row, "#" + dark.join(""))];
    };
    // With eyes very low there is only room for a shallower pair.
    const low = eye < .9, shape = open ? [" LL ", "LGGL", " LL "].slice(low ? 1 : 0) : low ? ["LL", "GG"] : ["LL", "GG", "LL"];
    const lips = stamp(shape, { L: LIP, G: GAPE }, open ? -2 : -1, 0);
    // Stamped letters give the column and row; they go on the face's own front.
    const mouth = lips.map(([x, , z, colour]) => dot(Math.floor(x * 10), under - Math.round(z * 10 * Math.SQRT1_2 - .5), colour));
    const cheeks = [[-4, -1], [-3, 0], [-3, 1], [-4, 2], [3, -1], [2, 0], [2, 1], [3, 2]].flatMap(([c, row]) => hollow(c, under + row));
    const fins = hands.flatMap(([x, y, z]): Dot[] => {
      const q = Math.sign(x);
      return ([[1, 1], [1, 0], [1, -1], [2, 2], [2, 0], [2, -2]] as const).map(([out, up]): Dot => [x + q * out * .1, y - .05, z + up * .1414, up && out === 2 ? FIN : ORANGE]);
    });
    return [...cheeks, ...mouth, ...fins];
  };
}

/** Where they are, sideways from the window. */
const WAY: Way = [[18, 0], [34, -1.3], [106, -1.3], [110, -1.55], [118, -1.55], [124, -1.3], [180, -1.3], [198, -2.2], [208, -2.2], [228, 0]];

function outside(k: number): Pose {
  const dx = on(WAY, k), walking = within(k, [18, 34], [180, 198], [208, 228]);
  // At the window we see their back; then where they are going, and to us for the fish.
  const face: Face = k < 18 ? 2 : k < 34 ? 3 : k < 82 ? 0 : k < 120 ? 1 : k < 180 ? 0 : k < 196 ? 3 : k < 208 ? 0 : k < 226 ? 1 : 2;
  const showing = within(k, [40, 82], [122, 146]);
  const arms: Arm[] = [];
  if (showing) {
    // Fins: slow little paddles, harder the second time.
    const flap = Math.sin((k / (k < 100 ? 16 : 10)) * 2 * Math.PI) * (k < 100 ? .08 : .12);
    arms.push([-1, .24, .06, .04 + flap], [1, .24, .06, .04 + flap]);
  }
  // The bow: one hand across the middle, the other swept out wide.
  const bow = on([[150, 0], [158, 1], [164, 1], [169, .3], [173, 1], [178, 0]], k);
  if (bow) arms.push([1, -.2 * bow, .2 * bow, -.3 + .2 * bow], [-1, .1 + .35 * bow, 0, -.3 + .35 * bow]);
  // Reeling, and then getting their balance back.
  const reel = on([[180, 0], [186, 1], [200, 1], [208, 0]], k);
  if (reel) arms.push([-1, .3 * reel, 0, -.1 + .15 * Math.sin(k / 3) * reel], [1, .3 * reel, 0, -.1 - .15 * Math.sin(k / 3) * reel]);
  return {
    dx, face, arms,
    // Nose to the glass.
    dy: k < 18 ? on([[2, 0], [7, .14], [14, .14], [18, 0]], k) : 0,
    step: walking ? Math.floor(k / 3) % 4 : undefined,
    lean: bow ? .15 * bow : reel ? .13 * Math.sin((k / 13) * 2 * Math.PI) * reel : 0,
    sunk: .22 * bow,
    hop: within(k, [106, 112]) ? Math.sin(((k - 106) / 6) * Math.PI) * .2 : 0,
    blink: bow > .5 || within(k, [50, 52], [94, 96], [144, 150], [202, 204], [205, 207]),
    hold: showing ? pucker(Math.floor(k / (k < 100 ? 10 : 6)) % 2 === 0) : undefined,
  };
}

export default {
  loop: 228,
  when: [],
  seats: [{ x: 0, y: 0, face: 2 }],
  least: 1,
  pose: (_, k) => outside(k),
  // On the window's own place, a little behind where they stand.
  stand: [{ x: 0, y: .4, draw: (_, k) => fish(k) }],
} satisfies Act;
