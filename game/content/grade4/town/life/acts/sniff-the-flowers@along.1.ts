/** A perfume tasting at the flower shop's Climbing Flower Wall, with very fine manners and a little finger out. The lowest
 *  bloom bends to the nose: so-so. The middle one: a hand on the heart. The highest is out of reach on tiptoe and at a
 *  jump, so up goes a stack of flowerpots, and on one toe... a huge rainbow of scent. Stiff with bliss, they float up,
 *  turn, drift down like a leaf onto their seat, dust themselves off and bow to the wall, which bows back.
 *
 *  The blooms are pixels of buildings/along.1/trellis.png. Places below are pixels from where the sniffer's feet stand at
 *  its seat: a column right of its column 181, a row up from its row 113. Bees of the wall are left their own room. */
import { MATERIALS, type Dot, type Solids, type V3 } from "../../../../../src/life/draw";
import type { Act, Arm, Body, Face, Pose } from "../../../../../src/life/figure";
import { span, swing } from "../../../../../src/life/motion";
import { line, px, round, stamp, type Spot } from "../../../../../src/life/pixels";

const LOOP = 312, ROW = 10 * Math.SQRT1_2;
const within = (k: number, a: number, b: number) => k >= a && k < b;
/** Frame and value, eased from one to the next. */
type Way = [number, number][];
function on(way: Way, k: number) {
  const n = way.findIndex(([at]) => at > k);
  if (n < 1) return way[n ? way.length - 1 : 0][1];
  const [a, from] = way[n - 1], [b, to] = way[n];
  return from + (to - from) * swing(span(k, a, b));
}
/** Up and down again between two frames: 0, 1, 0. */
const arc = (k: number, a: number, b: number) => (within(k, a, b) ? Math.sin(Math.PI * span(k, a, b)) : 0);

/** The pots: how tall each is on screen, where the stack stands, and when each is set down and taken back. */
const POT = 7, STACK = -9, SET = [118, 127, 136], BACK = [292, 286, 280], TOP = 3 * POT;
/** Climbing, the rainbow, floating, drifting down, landed. */
const CLIMB = 146, GOT = 170, FLOAT = 190, DRIFT = 218, DOWN = 240;

/** Columns right of the seat. */
const DX: Way = [[0, 0], [12, -15], [54, -15], [62, -10], [112, -10], [118, -19], [CLIMB, -19], [CLIMB + 14, STACK],
  [DRIFT, STACK], [DOWN, -20], [276, -20], [280, -18], [298, -18], [310, 0]];
/** Rows up, on the pots and in the air. */
function height(k: number): number {
  if (k < CLIMB) return 0;
  if (k < CLIMB + 7) return on([[CLIMB, 0], [CLIMB + 7, POT + 4]], k);
  if (k < CLIMB + 14) return on([[CLIMB + 7, POT + 4], [CLIMB + 14, TOP]], k) + 4 * arc(k, CLIMB + 7, CLIMB + 14);
  return on([[FLOAT, TOP], [FLOAT + 14, TOP + 6], [DRIFT, TOP + 6], [DOWN, 0]], k);
}
/** Off its feet: tiptoe and jumps, in rows. */
const lift = (k: number) => on([[64, 0], [68, 3], [82, 3], [86, 0], [96, 0], [101, 3], [105, 3], [106, 0], [CLIMB + 14, 0], [GOT - 4, 0], [GOT, 3], [FLOAT - 4, 3], [FLOAT, 0]], k)
  + 5 * arc(k, 106, 113);

// ---- the blooms: their pixels, and the leaves behind a bloom that has moved
type Bloom = { mid: Spot; pixels: [number, number, string][] };
const bloom = (mid: Spot, col: number, row: number, rows: string[]): Bloom => ({
  mid, pixels: rows.flatMap((r, j) => [...r].flatMap((c, i): [number, number, string][] => (c === "." ? [] : [[col + i, row + j, INKS[c]]]))),
});
const INKS: Record<string, string> = { a: "#eeada4", b: "#d89898", c: "#b47a8f", d: "#83364f", e: "#4d2b73", w: "#faf3e0", x: "#e6e3e3", y: "#f9cc69", z: "#e3b347", t: "#724f40" };
const LOW = bloom([176, 107], 174, 105, [".bbb.", "baabc", "baabc", ".dbbe"]);
const MIDDLE = bloom([177, 98], 175, 96, [".xx.", "xwww", "xwwx", ".wxx"]);
const HIGH = bloom([180, 79], 177, 78, [".aab.", "baaac", "daabc", "dbbbe"]);
const BLOOMS = [LOW, MIDDLE, HIGH,
  bloom([177, 88], 175, 87, ["yyyz", "yyyz", "yyzz", "ttt."]),
  bloom([184, 83], 182, 83, [".wwx", "wwwx", ".xx."]),
  bloom([184, 93], 182, 92, [".aabc", "baaac", "daabc"]),
  bloom([185, 103], 183, 102, [".yyz", "yyyz", "yyzz"]),
];
const leaf = (col: number, row: number) => ((col + row * 2) % 3 ? "#72a759" : "#568559");
/** A bloom moved right and down by so many pixels, its stem after it; `at` places a column and row of the layer. */
function moved(b: Bloom, right: number, down: number, at: (col: number, row: number, colour: string) => Dot): Dot[] {
  if (!right && !down) return [];
  const [c, r] = b.mid, far = Math.abs(right) + Math.abs(down) > 2;
  return [
    ...b.pixels.map(([x, y]) => at(x, y, leaf(x, y))),
    ...(far ? line([c, r], [c + right, r + down]).map(([x, y]) => at(x, y, "#437454")) : []),
    ...b.pixels.map(([x, y, colour]) => at(x + right, y + down, colour)),
  ];
}

/** The wall bows back: every bloom a pixel down and toward the bower. */
const BOWED = 2;
const wall = (k: number): Dot[] => (within(k, 270, 284) ? BLOOMS.flatMap((b) => moved(b, -1, 1, (col, row, colour) => px(col - 181, 113 - row - BOWED, colour, 0))) : []);

// ---- the pots
/** Drawn from far behind the sniffer, so that they are on top of the pots, and as far down again. */
const BEHIND = 24;
/** A flowerpot upside down, its rim at its foot: top row first. */
const PUT = ["..kkkkk..", ".kllllok.", ".klooodk.", ".klooodk.", "kkkkkkkkk", "klllooodk", "kkkkkkkkk"];
const CLAY = { k: "#7c2938", l: "#f4964c", o: "#d57c47", d: "#c34a48" };
function pots(k: number): Dot[] {
  return SET.flatMap((set, i): Dot[] => {
    if (k < set || k >= BACK[i] + 6) return [];
    // Out from behind their back, and back there again.
    const t = k < BACK[i] ? swing(span(k, set, set + 8)) : 1 - swing(span(k, BACK[i], BACK[i] + 6));
    const from = on(DX, k), col = round(from + (STACK - from) * t), up = round(2 + (i * POT - 2) * t + 6 * Math.sin(Math.PI * t));
    return stamp(PUT, CLAY, col - 4, up + POT - 1 - BEHIND);
  });
}

// ---- the sniffer
const BLACK = "#38343f", NOSE = "#eeada4";
const RAINBOW = ["#e16052", "#f4964c", "#f9cc69", "#a5da74", "#7bb4e0", "#ac98c4"];
const HEART = [".r.r.", "rrrrr", ".rrr.", "..r.."];

/** How far the sniffer's front reaches to the right at a height, in units. */
function front(s: Solids, z: number) {
  const at = s.list.filter((q) => q.colour !== BLACK && q.lo[2] <= z && q.hi[2] >= z);
  return Math.max(.15, ...at.map((q) => q.hi[0]));
}

function hold(k: number, face: Face, dx: number, up: number) {
  return (s: Solids, p: Body, hands: V3[]): Dot[] => {
    // One who draws its own eyes (scissors) has them in two white rings.
    const ring = s.list.find((q) => q.kind === "cone" && q.axis === 1 && q.colour === MATERIALS.white);
    const eye = p.eyeline ?? (ring?.kind === "cone" ? ring.c[2] + .1 : 1.45), dots: Dot[] = [];
    const reach = front(s, eye - .3), nc = Math.floor(reach * 10), nr = Math.floor((eye - reach) * ROW) - 2;
    // Dots are lifted with a hop, so these are placed from the feet.
    const hop = lift(k);
    const put = (c: number, r: number, colour: string) => dots.push(px(c, r, colour, -reach - .1));
    /** A column and row of the layer, as the sniffer's picture has it. */
    const at = (col: number, row: number, colour: string) => put(col - 181 - dx, 113 - row - up - hop, colour);
    const seen = (b: Bloom, down = 0): Spot => [b.mid[0] - 181 - dx, 113 - b.mid[1] - down - up - hop];

    /** Scent winding from a bloom into the nose, as t goes 0 to 1. */
    const swirl = (from: Spot, t: number, colours: string[], count: number, wide: number, big: boolean) => {
      for (let i = 0; i < count; i++) {
        const u = t * 1.7 - (i / count) * .7;
        if (u <= 0 || u >= 1) continue;
        const r = wide * Math.sin(Math.PI * u) + .6, a = u * Math.PI * 4 + i * (count > 12 ? 1.05 : 0);
        const c = round(from[0] + (nc + 1 - from[0]) * u + r * Math.cos(a)), w = round(from[1] + (nr - from[1]) * u + r * Math.sin(a));
        const colour = colours[i % colours.length];
        put(c, w, colour);
        if (big) { put(c + 1, w, colour); put(c, w + 1, colour); }
      }
    };

    // The low bloom comes to the nose, over itself.
    if (within(k, 14, 50)) {
      const t = on([[14, 0], [22, 1], [40, 1], [50, 0]], k), [c, r] = [LOW.mid[0] - 181 - dx, 113 - LOW.mid[1] - up - hop];
      dots.length = 0;
      moved(LOW, round((nc + 4 - c) * t), round((r - nr) * t), (col, row, colour) => px(col - 181 - dx, 113 - row - up - hop, colour, -.9)).forEach((d) => dots.push(d));
    }
    // A nose to sniff with, seen from the side.
    if (face === 1) { put(nc, nr, NOSE); put(nc, nr - 1, "#e16052"); }
    if (face === 3) { put(-nc - 1, nr, NOSE); put(-nc - 1, nr - 1, "#e16052"); }

    // A white glove on the near hand, the little finger cocked straight out of it.
    if (hands.length && (within(k, 14, 46) || within(k, 62, 92))) {
      const [hx, hy, hz] = hands[0], c = Math.floor(hx * 10), r = Math.floor((hy + hz) * ROW);
      for (const [a, b] of [[0, 0], [1, 0], [0, -1], [1, -1], [1, 1], [2, 2], [2, 3]]) dots.push(px(c + a, r + b, b < 0 ? "#c8c1c8" : "#faf3e0", -.9));
    }

    if (within(k, 24, 40)) swirl([nc + 7, nr + 6], span(k, 24, 40), ["#eeada4", "#faf3e0"], 6, 2.5, true);
    if (within(k, 68, 82)) swirl(seen(MIDDLE), span(k, 68, 82), ["#faf3e0", "#b0d3db"], 7, 3, true);
    if (within(k, GOT, FLOAT)) {
      swirl(seen(HIGH), span(k, GOT, FLOAT), RAINBOW, 60, 11, true);
    }
    // Eyes shut in bliss: pink cheeks.
    if (face !== 2 && (within(k, FLOAT - 6, DOWN + 6) || within(k, 84, 98))) {
      const cheek = face === 0 ? [-4, 3] : face === 1 ? [nc - 3] : [-nc + 2];
      for (const c of cheek) { put(c, nr, "#e16052"); if (face) put(c + 1, nr, "#e16052"); }
    }
    // Hearts: one from the middle bloom's pleasure, many from the highest's.
    const heart = (from: number, side: number, high: number) => {
      const t = k - from;
      if (t < 0 || t >= 22) return;
      const c = side + round(Math.sin(t / 4) * 1.2) - 2, r = high + round(t * .4);
      dots.push(...(t < 18 ? stamp(HEART, { r: "#e16052" }, c, r, -1) : stamp(["r.r", ".r."], { r: "#eeada4" }, c + 1, r, -1)));
    };
    const crown = Math.floor(eye * ROW) + 2;
    heart(86, 7, crown - 2);
    heart(FLOAT, -10, crown - 6); heart(FLOAT + 8, 9, crown - 4); heart(FLOAT + 17, -8, crown - 2); heart(FLOAT + 25, 8, crown - 6);
    // Dust, patted off.
    if (within(k, 250, 264)) for (const [from, side] of [[250, -1], [254, 1], [258, -1]]) {
      const t = k - from;
      if (t < 0 || t >= 8) continue;
      const c = side * (6 + round(t / 3)), r = 4 + round(t / 3);
      for (const [a, b] of t < 5 ? [[0, 0], [1, 0], [0, 1], [-1, 0]] : [[0, 0], [side, 1]]) dots.push(px(c + a, r + b, b > 0 ? "#faf3e0" : "#c8c1c8", -1));
    }
    return dots;
  };
}

const DAINTY: Arm = [-1, .2, .34, -.14];

function pose(_seat: number, k: number): Pose {
  const walking = within(k, 0, 12) || within(k, 54, 62) || within(k, 112, 118) || within(k, 276, 280) || within(k, 298, 310);
  const face: Face = k < 1 || k >= 310 ? 2
    : k < 12 ? 3
      : within(k, 40, 54) || within(k, 84, 96) ? 0
        : within(k, 112, 118) ? 3
          : within(k, FLOAT, DRIFT) ? ([1, 0, 3, 2] as const)[Math.floor((k - FLOAT) / 7)]
            : within(k, DRIFT, 264) ? 0
              : within(k, 264, 276) ? 0 : 1;
  const dx = round(on(DX, k) + (within(k, CLIMB + 14, GOT - 4) ? Math.sin((k - CLIMB) / 1.6) * 1.2 : 0)
    + (within(k, DRIFT, DOWN) ? Math.sin(span(k, DRIFT, DOWN) * Math.PI * 4) * 4 * (1 - span(k, DRIFT, DOWN)) : 0));
  // Aloft, they are lowered a pixel to lose their shadow, and raised one to make up for it.
  const up = round(height(k)), aloft = up > 1, sit = within(k, DOWN - 2, 249);

  let arms: Arm[] = [], lean = 0, legs: Pose["legs"];
  if (within(k, 14, 40)) arms = [DAINTY];
  else if (within(k, 40, 54)) {
    // So-so: the head this way and that, the hand with it.
    const t = Math.sin((k - 40) / 14 * Math.PI * 4);
    lean = t * .09; arms = [[-1, .34, .05, -.08 + t * .1]];
  } else if (within(k, 62, 84)) arms = [DAINTY];
  else if (within(k, 84, 96)) arms = [[-1, -.28, .12, -.08]];
  else if (within(k, 98, 106)) arms = [[-1, .05, .25, .3], [1, .05, .25, .2]];
  else if (within(k, 106, 113)) arms = [[-1, .05, .2, .42], [1, .1, .2, .3]];
  else if (SET.some((set) => within(k, set, set + 7)) || BACK.some((back) => within(k, back, back + 6))) arms = [[-1, .05, .4, .02], [1, .05, .4, .02]];
  else if (within(k, CLIMB + 14, GOT - 4)) {
    const t = Math.sin((k - CLIMB) / 1.6);
    arms = [[-1, .1, -.36, .05 + .15 * t], [1, .1, .3, .02 - .15 * t]];
    legs = [[0, -.38, .28], [0, 0, 0]];
  } else if (within(k, GOT - 4, FLOAT - 4)) { arms = [[-1, .1, -.3, -.02], [1, .1, -.3, -.02]]; legs = [[0, -.38, .28], [0, 0, 0]]; }
  else if (within(k, FLOAT - 4, DRIFT)) arms = [[-1, .08, 0, -.42], [1, .08, 0, -.42]];
  else if (within(k, DRIFT, DOWN - 2)) {
    const t = Math.sin(span(k, DRIFT, DOWN) * Math.PI * 4) * .12;
    arms = [[-1, .42, 0, .02 + t], [1, .42, 0, .02 - t]];
  } else if (sit) arms = [[-1, .3, .05, -.3], [1, .3, .05, -.3]];
  else if (within(k, 250, 262)) {
    const a = Math.floor((k - 250) / 3) % 2;
    arms = [[-1, a ? .28 : .05, .1, -.35], [1, a ? .05 : .28, .1, -.35]];
  } else if (within(k, 264, 278)) {
    // A sweeping bow toward the wall.
    lean = on([[264, 0], [269, .15], [273, .15], [278, 0]], k);
    arms = [[-1, -.22, .14, -.12], [1, .42, 0, .04]];
  }

  return {
    face, sit, arms, lean, legs,
    dx: dx / 10,
    dy: (up + (aloft ? 1 : 0)) / ROW,
    // A dip goes with the bow.
    sunk: aloft ? 1 / ROW : within(k, 267, 276) ? 2 / ROW : 0,
    hop: lift(k) / ROW,
    step: walking ? Math.floor(k / 3) % 4 : undefined,
    look: within(k, 96, 106) || within(k, 150, GOT) ? [face === 1 ? 1 : 0, 1] : undefined,
    blink: within(k, 30, 40) || within(k, 74, 98) || within(k, GOT + 8, DOWN + 8) || within(k, 266, 276) || [8, 9, 122, 123, 252, 253].includes(k),
    hold: hold(k, face, dx, up),
  };
}

export default {
  loop: LOOP,
  when: [],
  seats: [{ x: 0, y: 0, face: 2 }],
  least: 1,
  pose,
  stand: [
    { x: 0, y: BOWED / ROW, draw: (_, k) => wall(k) },
    { x: 0, y: BEHIND / ROW, draw: (_, k) => pots(k) },
  ],
} satisfies Act;
