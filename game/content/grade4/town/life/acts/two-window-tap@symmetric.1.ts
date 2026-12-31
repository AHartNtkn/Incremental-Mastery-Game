/** Two-window tap at the butterfly house (buildings/symmetric.1, windows.py). Knock knock on the left round window; knock
 *  knock back from the right one. A trot across, a tiptoe, a peer in: nobody. Behind their back two eyes look out of the
 *  left one, and duck; knocks from there. Back again: nobody. So they stand in the middle and think, and both windows look
 *  out at once, and blink together, as far from the fold on one side as on the other.
 *
 *  The glass is windows.png's, rows 76 to 85 of its 280 by 136 canvas, columns 113 to 122 (left) and 157 to 166 (right);
 *  whatever the eyes do is drawn over it pixel by pixel, and it ends as the building has it. */
import type { Dot, Solids, V3 } from "../../../../../src/life/draw";
import type { Act, Arm, Body, Face, Hold, Pose } from "../../../../../src/life/figure";
import { smooth, span } from "../../../../../src/life/motion";
import { px, spot, stamp } from "../../../../../src/life/pixels";

const LOOP = 288;
/** Seat 0 is building.json's `at`, this far left of the fold; the right window's spot is as far right of it. */
const FOLD = 2.6, ACROSS = 2 * FOLD;
const within = (k: number, a: number, b: number) => k >= a && k < b;

/** The first of each pair of knocks. */
const KNOCK_LEFT = 16, KNOCK_BACK = 46, KNOCK_AGAIN = 130;
/** Frames between the two knocks of a pair, and how long one's marks stay. */
const BEAT = 9, SHOWS = 5;

// ---- The windows. Columns and rows below are windows.png's own. ----

/** The first and last column of glass in each row, from row 76 down. */
const GLASS: [number, number][][] = [
  [[118, 118], [115, 120], [114, 121], [113, 121], [113, 122], [113, 122], [113, 122], [113, 121], [114, 121], [115, 119]],
  [[161, 161], [159, 164], [158, 165], [158, 166], [157, 166], [157, 166], [157, 166], [158, 166], [158, 165], [160, 164]],
];
const TOP = 76, MIDDLE = [117.5, 162];
const FRAME = ["#e9dabc", "#c8c1c8"];
const DARK = "#3a2532", DEEP = "#230820", INK = "#0d021e", WHITE = "#faf3e0", LID = "#eeada4";

/** The frames at which a window's eyes come and go. */
type Look = { from: number; to: number; blinks: number[]; glance: (k: number) => number; down: number };
/** Watching them over there, on the right. */
const SPY: Look = { from: 92, to: 122, blinks: [110], glance: (k) => (k < 100 ? 0 : 1), down: 0 };
/** Both at once, looking down at the thinker between them. */
const BOTH: Look[] = [1, -1].map((q) => ({ from: 216, to: 256, blinks: [230, 242], glance: (k: number) => (k < 223 ? 0 : q), down: 1 }));
const LOOKS: Look[][] = [[SPY, BOTH[0]], [BOTH[1]]];

/** A pixel of the building's canvas, for a `stand` at the fold whose own point is in row `foot`. */
const at = (col: number, row: number, foot: number, colour: string) => px(col - 140, foot - row, colour);

/** What a window shows at frame k: its two halves slide apart, the eyes come up from the sill, and down again. */
function pane(window: 0 | 1, k: number, foot: number): Dot[] {
  const look = LOOKS[window].find((l) => within(k, l.from, l.to));
  if (!look) return [];
  const open = Math.min(smooth(span(k, look.from - 1, look.from + 4)), smooth(span(k, look.to, look.to - 5)));
  // Rows short of all the way up.
  const low = Math.round(7 * (1 - Math.min(smooth(span(k, look.from + 2, look.from + 9)), smooth(span(k, look.to - 3, look.to - 9)))));
  const shut = look.blinks.some((b) => within(k, b, b + 3)), side = look.glance(k), mid = MIDDLE[window];
  const marks = new Map<string, string>();
  for (const q of [-1, 1]) {
    // Three columns to an eye, a pixel of dark between them.
    const first = Math.round(mid + q * 2.25 - 1.5 + (window ? -.25 : .25));
    for (let i = 0; i < 3; i++) {
      if (shut) marks.set(`${first + i},81`, LID);
      else for (let row = 79; row < 83; row++) marks.set(`${first + i},${row}`, i === 1 + side && (row === 80 + look.down || row === 81 + look.down) ? INK : WHITE);
    }
  }
  return GLASS[window].flatMap(([first, last], j) => {
    const row = TOP + j, dots: Dot[] = [], half = (last - first + 1) / 2;
    for (let col = first; col <= last; col++) {
      if (Math.abs(col - (first + last) / 2) >= open * half) continue;
      // The top row is one pixel of glass peeping into the frame: filled with the frame, the rest reads as a round window.
      dots.push(at(col, row, foot, j === 0 ? FRAME[window] : marks.get(`${col},${row - low}`) ?? (j === 1 ? DEEP : DARK)));
    }
    return dots;
  });
}

/** Three little strokes flying off a knocked window, on its outer side. */
const TAP = ["kk.....",
             ".kk....",
             "..kk...",
             ".......",
             ".......",
             "kkkkk..",
             ".......",
             ".......",
             "..kk...",
             ".kk....",
             "kk....."];
const flip = (rows: string[]) => rows.map((r) => [...r].reverse().join(""));
const TAPS = { k: "#2b2140" };

function knocks(k: number, foot: number): Dot[] {
  const hit = (first: number) => [first, first + BEAT].some((f) => within(k, f, f + SHOWS));
  return [
    ...(hit(KNOCK_LEFT) || hit(KNOCK_AGAIN) ? stamp(TAP, TAPS, 103 - 140, foot - 75) : []),
    ...(hit(KNOCK_BACK) ? stamp(flip(TAP), TAPS, 168 - 140, foot - 75) : []),
  ];
}

// ---- Whoever is knocking. ----

/** Where they are, in units right of their seat: trotting, then the last step on tiptoe. */
const WAY: [number, number][] = [
  [0, 0], [62, 0], [84, ACROSS - .8], [88, ACROSS - .8], [100, ACROSS],
  [146, ACROSS], [168, .8], [172, .8], [184, 0],
  [198, 0], [212, FOLD], [260, FOLD], [278, 0], [LOOP, 0],
];
function where(k: number) {
  const n = WAY.findIndex(([f]) => f > k), [a, from] = WAY[n - 1], [b, to] = WAY[n];
  // The trots keep their pace; only the tiptoed steps are eased.
  const t = Math.abs(to - from) < 1 ? smooth(span(k, a, b)) : span(k, a, b);
  return from + (to - from) * t;
}
/** Which way they face from each frame on. */
const FACES: [number, Face][] = [
  [0, 2], [52, 1], [100, 2], [120, 0], [137, 3], [184, 2], [196, 0], [198, 1], [212, 0],
  // thinking: one window, the other, and us again
  [262, 3], [278, 2],
];

const mix = (a: number, b: number, t: number) => a + (b - a) * t;
function limb(s: Solids, a: V3, b: V3) {
  for (let i = 0; i < 7; i++) s.ball("black", mix(a[0], b[0], i / 6), mix(a[1], b[1], i / 6), mix(a[2], b[2], i / 6), .075);
}
/** A question beside their head. */
const ASK = [".kkk.",
             "kyyyk",
             "kk.yk",
             "..yk.",
             "..kk.",
             "..yk.",
             "..kk."];
/** A hand on the chin, pale to show against the dark of the door. */
const chin: Hold = (s, p: Body, hands) => {
  const front = -Math.min(...s.list.filter((q) => q.hi[2] > .5).map((q) => q.lo[1]));
  const wide = Math.max(...s.list.filter((q) => q.hi[2] > .5).map((q) => q.hi[0]));
  const [x, y, z] = hands[0], eyes = p.eyeline ?? z + .4;
  const elbow: V3 = [x - .08, y - .25, Math.min(z, eyes - .4) - .2], hand: V3 = [-.08, -front - .04, eyes - .3];
  limb(s, [x, y, z], elbow);
  limb(s, elbow, hand);
  s.ball("#e6e3e3", ...hand, .13);
  return stamp(ASK, { k: "#461c7a", y: "#ffeea2" }, Math.ceil(wide * 10) + 1, spot([0, 0, eyes])[1] + 6, -.4);
};

function knocker(k: number): Pose {
  const x = where(k), moving = Math.abs(where((k + 1) % LOOP) - x) > .01, tiptoe = within(k, 88, 100) || within(k, 172, 184);
  const face = FACES.filter(([f]) => f <= k).pop()![1];
  const pose: Pose = {
    face, dx: x,
    // In front of the door while they think.
    dy: -.6 * Math.min(smooth(span(k, 198, 212)), smooth(span(k, 278, 260))),
    blink: [34, 35, 126, 127, 192, 193, 226, 227, 250, 251].includes(k),
  };
  if (moving) pose.step = Math.floor(k / (tiptoe ? 6 : 3)) % 4;
  let hop = tiptoe ? .18 : 0;
  // Knocking: up to the window twice, a fist leading.
  for (const f of [KNOCK_LEFT, KNOCK_LEFT + BEAT]) if (within(k, f - 4, f + 5)) {
    const up = Math.sin(((k - f + 4) / 9) * Math.PI);
    hop = up;
    pose.arms = [[-1, .22, .05, .46 * Math.min(1, up * 1.5)]];
  }
  if (within(k, 36, 46)) pose.lean = -.08;
  // Startled.
  for (const f of [52, 137]) if (within(k, f, f + 10)) {
    hop = Math.sin(Math.min(1, (k - f) / 7) * Math.PI) * .35;
    if (k < f + 7) pose.arms = [[-1, .38, 0, .2], [1, .38, 0, .2]];
  }
  // Peering in, stretched up as far as they go, and leaning to see round the frame.
  for (const [a, b] of [[101, 120], [185, 196]]) if (within(k, a, b)) {
    const up = Math.min(smooth(span(k, a, a + 5)), smooth(span(k, b, b - 4)));
    hop = .6 * up;
    pose.lean = a > 150 ? .08 * up : -.08 * up;
    pose.arms = [[-1, .3, .1, .2 * up], [1, .3, .1, .2 * up]];
  }
  // Nobody.
  if (within(k, 121, 130)) pose.arms = [[-1, .34, 0, .06], [1, .34, 0, .06]];
  if (within(k, 214, 258)) {
    pose.arms = [[-1, 0, 0, 0], [1, .1, 0, -.32]];
    pose.hold = chin;
    // the head on one side, and then on the other
    pose.lean = .09 * (smooth(span(k, 228, 234)) * 2 - 1) * Math.min(smooth(span(k, 214, 220)), smooth(span(k, 258, 252)));
  }
  if (hop) pose.hop = hop;
  return pose;
}

export default {
  loop: LOOP,
  when: [],
  seats: [{ x: 0, y: 0, face: 2 }],
  least: 1,
  pose: (_seat, k) => knocker(k),
  stand: [
    // The windows, behind whoever is there; and the knocks' marks, before them.
    { x: FOLD, y: 2, draw: (_s, k) => [...pane(0, k, 94), ...pane(1, k, 94)] },
    { x: FOLD, y: -.7, draw: (_s, k) => knocks(k, 113) },
  ],
} satisfies Act;
