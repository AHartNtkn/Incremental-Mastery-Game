/** A small moment in the right-hand mug of cocoa baths: bubbles, then someone bobs slowly up wearing an enormous cream
 *  moustache and beard. They find it, stroke it, twirl its ends and are at once a very old and very important professor:
 *  a finger raised in a lecture, a grave nod, and a bow so deep that the face goes into the cocoa. Up they come, perfectly
 *  clean, and feel about for the beard that has gone, then slip under again. */
import type { Dot, Solids } from "../../../../../src/life/draw";
import type { Act, Hold, Pose } from "../../../../../src/life/figure";
import { span, swing } from "../../../../../src/life/motion";

const LOOP = 264;
/** A path through [frame, value] points, easing from each to the next. */
const path = (k: number, points: [number, number][]) => {
  let v = points[0][1];
  for (let i = 1; i < points.length; i++) if (k > points[i - 1][0]) v += (points[i][1] - v) * swing(span(k, points[i - 1][0], points[i][0]));
  return v;
};
const PER = 10 * Math.SQRT1_2;
/** How high the eyes are over the cocoa, in pixels, and how much of a figure the cocoa can hide, in units. */
const EYES = 9, SUNK = 2, DOWN = Math.round(SUNK * PER);
/** The middle of the mug from the seat: the seat itself is on the marshmallow. */
const MUG = -.8;

/** How many pixels the head is below where it floats. */
const dive = (k: number) => path(k, [
  [26, 24], [62, 0],                                        // up, slowly
  [146, 0], [154, -1],                                      // drawing themselves up to lecture
  [170, -1], [176, 2], [181, -1], [185, -1], [190, 1], [195, 0],   // two grave nods, the second smaller
  [198, 0], [211, EYES + 2], [217, EYES + 2], [228, 0],     // the bow, face and all
  [252, 0], [263, 40],
]);
/** Bowing toward us. */
const near = (k: number) => path(k, [[198, 0], [211, -.35], [217, -.35], [228, 0]]);
const bearded = (k: number) => k < 213;
const shut = (k: number) => k < 56 || [66, 67, 80, 81, 238, 239].includes(k) || (k >= 102 && k < 114) || (k >= 172 && k < 196) || (k >= 204 && k < 230);

// ---- Drawn in pixels about the eyes: column 0 is just right of the middle and -1 just left, row 0 the eyes' lower pixel. ----

const CREAM = "#faf3e0", SHADE = "#e9dabc", FOLD = "#c8c1c8", EDGE = "#8d7165", HAND = "#38343f";
/** The right half of the moustache and of the beard, from row 1 down; the left is its mirror. */
const MOUSTACHE = [".WWW....", "WWWWWW..", "sWWWWWW.", "..ssss.."];
const BEARD = ["WWWWWW", "WWsWW", "WsWWW", "WWWs", "WsW", "WW", "W"];
/** Its ends, for the right side: resting, and three turns of a twirl. */
const TIPS: [number, number][][] = [
  [[6, 2], [7, 2], [7, 1], [7, 0], [6, 0]],
  [[6, 2], [7, 2], [8, 1], [8, 0], [8, -1], [7, -1]],
  [[6, 2], [7, 2], [8, 2], [9, 2], [9, 1]],
  [[6, 3], [7, 3], [8, 3], [8, 4], [7, 4]],
];

const face = (k: number): Hold => (s, p) => {
  const eyes = p.eyeline ?? Math.max(...s.list.map((q) => q.hi[2])) - .5;
  const mid = p.at(eyes)[0];
  const front = Math.max(.1, ...s.list.filter((q) => q.lo[2] <= eyes && q.hi[2] >= eyes && q.lo[0] <= mid && q.hi[0] >= mid).map((q) => -q.lo[1]));
  // Legs are under the cocoa.
  s.list = s.list.filter((q) => q.hi[2] > .75 || q.colour !== "#38343f");
  // The beard hides what is between a short one's body and the cocoa; without it they float as deep as their body goes.
  const foot = Math.min(...s.list.map((q) => q.lo[2]));
  const float = bearded(k) ? EYES : Math.min(EYES, Math.max(3, Math.round((eyes - foot) * PER) + 1));
  p.pose.hop = (float - dive(k) * (float + 2) / (EYES + 2) + DOWN) / PER - eyes + front;
  const dots: Dot[] = [];
  const px = (c: number, r: number, colour: string) => dots.push([mid + (c + .5) / 10, -front, eyes - r / PER, colour]);

  if (bearded(k)) {
    const cells = new Map<string, [number, number, string]>();
    const put = (c: number, r: number, colour: string) => { for (const x of [c, -1 - c]) cells.set(`${x},${r}`, [x, r, colour]); };
    // The beard sways a little as they stroke it, and drips as they bow.
    BEARD.forEach((row, j) => [...row].forEach((ch, c) => put(c, j + 4, ch === "s" ? SHADE : CREAM)));
    MOUSTACHE.forEach((row, j) => [...row].forEach((ch, c) => ch !== "." && put(c, j + 1, ch === "s" ? FOLD : CREAM)));
    const twirl = k >= 122 && k < 144 ? 1 + Math.floor((k - 122) / 4) % 3 : 0;
    for (const [c, r] of TIPS[twirl]) put(c, r, CREAM);
    // Bushy old eyebrows.
    for (const c of [1, 2, 3]) put(c, c === 3 ? -2 : -3, CREAM);
    // An edge under and beside it, so that it stands out on the palest of them.
    for (const [c, r] of [...cells.values()]) for (const [dc, dr] of [[1, 0], [-1, 0], [0, 1]]) {
      const x = c + dc, y = r + dr;
      if (y >= 1 && !cells.has(`${x},${y}`)) px(x, y, EDGE);
    }
    for (const [c, r, colour] of cells.values()) px(c, r, colour);
  }

  // The arms, drawn over the beard: from the shoulder to a hand at a column and row.
  const side = Math.round(s.list.reduce((m, q) => Math.max(m, q.lo[2] <= eyes && q.hi[2] >= eyes ? q.hi[0] : 0), .3) * 10) - 1;
  const shoulder = Math.min(float - 1, Math.max(2, Math.round((eyes - foot - .3) * PER)));
  const arm = (q: -1 | 1, c: number, r: number, finger = 0) => {
    const col = (x: number) => (q > 0 ? x : -1 - x), from = side, n = Math.max(Math.abs(c - from), Math.abs(r - shoulder), 1);
    for (let i = 0; i <= n; i++) px(col(Math.round(from + (c - from) * i / n)), Math.round(shoulder + (r - shoulder) * i / n), HAND);
    for (const [dc, dr] of [[0, 0], [1, 0], [0, 1], [1, 1]]) px(col(c + dc), r + dr, HAND);
    for (let i = 1; i <= finger; i++) px(col(c), r - i, HAND);
  };
  const step = (a: number, b: number) => Math.round(swing(span(k, a, b)) * 100) / 100;
  if (k >= 76 && k < 94) {
    // What is this? Both hands come up to it.
    const t = step(76, 86);
    for (const q of [-1, 1] as const) arm(q, Math.round(side + 3 - (side + 3 - 4) * t), Math.round(shoulder - (shoulder - 3) * t));
  } else if (k >= 94 && k < 120) {
    // Two long strokes down the beard, one hand after the other.
    for (const q of [-1, 1] as const) {
      const u = ((k - 94 + (q > 0 ? 0 : 13)) % 26) / 26;
      arm(q, q > 0 ? 3 : 2, Math.round(3 + 5 * swing(Math.min(1, u * 1.5))));
    }
  } else if (k >= 120 && k < 145) {
    // Round and round the ends.
    const a = (k - 120) / 2;
    for (const q of [-1, 1] as const) arm(q, 8 + Math.round(Math.cos(a)), 2 + Math.round(Math.sin(a)));
  } else if (k >= 145 && k < 197) {
    // One hand holds the beard, one finger says something of great weight.
    const t = step(145, 154), wag = k >= 156 && k < 170 ? Math.round(Math.sin((k - 156) / 2.2)) : 0;
    arm(-1, 2, 7);
    arm(1, Math.round(5 + 5 * t) + wag, Math.round(4 - 5 * t), 3);
  } else if (k >= 197 && k < 216) {
    // Bowing: one hand on the middle, one flung wide.
    arm(-1, 0, 6);
    arm(1, 11, 5);
  } else if (k >= 228 && k < 252) {
    // Where has it gone? Pat, pat, and then out wide.
    if (k < 243) for (const q of [-1, 1] as const) arm(q, 2 + (q > 0 ? 1 : 0), Math.min(float - 2, 4) + (Math.floor((k + (q > 0 ? 4 : 0)) / 4) % 2) * Math.min(2, float - 2));
    else for (const q of [-1, 1] as const) arm(q, 9, Math.min(float - 2, 3));
  }
  return dots;
};

function pose(_i: number, k: number): Pose {
  const lean = path(k, [[64, 0], [69, -.07], [74, .07], [78, 0], [231, 0], [235, -.08], [240, .08], [244, 0]]);
  return { dx: MUG, dy: near(k), lean, sunk: SUNK, blink: shut(k), hold: face(k) };
}

/** Bubbles where someone is under, and the cocoa lapping about whoever is up. */
function cocoa(_s: Solids, k: number): Dot[] {
  const dots: Dot[] = [], dot = (c: number, r: number, colour: string) => dots.push([(c + .5) / 10, 0, (r - .5) / PER, colour]);
  const bubble = (c: number, r: number, t: number) => {
    if (t < 0 || t >= 1) return;
    if (t < .25) dot(c, r, "#d7ae76");
    else if (t < .8) { for (const [a, b] of [[0, 1], [-1, 0], [1, 0], [0, -1]]) dot(c + a, r + b, "#d7ae76"); dot(c - 1, r + 1, CREAM); }
    else for (const [a, b] of [[-2, 1], [2, 1], [0, 2]]) dot(c + a, r + b, "#e4bd83");
  };
  for (const [at, c, r] of [[4, -2, 1], [10, 3, 2], [15, -5, 0], [20, 1, 0], [24, 5, 1], [28, -3, 2], [33, 2, 1]]) bubble(c, r, (k - at) / 14);
  for (const [at, c, r] of [[209, -5, 0], [212, 4, 1], [215, -1, 0], [248, 2, 1], [251, -3, 0]]) bubble(c, r, (k - at) / 12);
  const up = EYES - dive(k);   // near enough for those without a beard too
  if (up > 0) {
    const w = 6 + (Math.floor(k / 9) % 2);
    for (let c = -w; c < w; c++) dot(c, 0, c < -w + 2 || c >= w - 2 ? "#d7ae76" : "#a57c5f");
  }
  return dots;
}

/** The mug's near rim, its pixels copied from slide-mug.png: for each column from 168, the row it starts at and down. */
const RIM = [
  [101, "faf3e0 faf3e0 faf3e0 e6e3e3 e6e3e3 e6e3e3"], [102, "faf3e0 faf3e0 e6e3e3 e6e3e3 e6e3e3 e6e3e3"],
  [103, "faf3e0 faf3e0 e6e3e3 e6e3e3 e6e3e3 e6e3e3"], [104, "faf3e0 faf3e0 e6e3e3 e6e3e3 e6e3e3 e6e3e3"],
  [104, "faf3e0 faf3e0 e6e3e3 e6e3e3 e6e3e3 e6e3e3"], [105, "faf3e0 e6e3e3 e6e3e3 e6e3e3 e6e3e3 e6e3e3"],
  [105, "faf3e0 faf3e0 e6e3e3 e6e3e3 e6e3e3 e6e3e3"], [105, "faf3e0 faf3e0 e6e3e3 e6e3e3 e6e3e3 e6e3e3"],
  [106, "faf3e0 e6e3e3 e6e3e3 e6e3e3 e6e3e3 3d6db5"], [106, "faf3e0 e6e3e3 e6e3e3 e6e3e3 e6e3e3 5b86c2"],
  [106, "faf3e0 c8c1c8 c8c1c8 c8c1c8 c8c1c8 3d6db5"], [106, "faf3e0 c8c1c8 c8c1c8 c8c1c8 c8c1c8 3d6db5"],
  [106, "faf3e0 c8c1c8 c8c1c8 c8c1c8 c8c1c8 3d6db5"], [105, "faf3e0 faf3e0 c8c1c8 c8c1c8 c8c1c8 c8c1c8"],
  [105, "faf3e0 faf3e0 c8c1c8 c8c1c8 c8c1c8 c8c1c8"], [105, "faf3e0 c8c1c8 c8c1c8 c8c1c8 c8c1c8 c8c1c8"],
  [105, "faf3e0 c8c1c8 c8c1c8 c8c1c8 c8c1c8 c8c1c8"], [104, "faf3e0 faf3e0 c8c1c8 c8c1c8 c8c1c8 c8c1c8"],
] as const;
/** Where the rim is drawn from: in front of them however far they bow. */
const RIM_Y = -1;
const rim = (): Dot[] => RIM.flatMap(([top, colours], i) => colours.split(" ").map((c, j): Dot => [(168 + i + .5 - 183) / 10, 0, (106.5 - top - j) / PER, `#${c}`]));

export default {
  loop: LOOP,
  when: [],
  seats: [{ x: 0, y: 0, face: 0 }],
  least: 1,
  pose,
  stand: [
    { x: MUG, y: (k: number) => near(k) - .02, draw: cocoa },
    { x: 0, y: RIM_Y, draw: rim },
  ],
} satisfies Act;
