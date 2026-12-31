import type { Dot } from "../../../../../src/life/draw";
import type { Act, Arm, Body, Face, Pose } from "../../../../../src/life/figure";

// Peekaboo behind the battlements of the flowerpot castle (buildings/perimeter.1): up over a tooth until the eyes clear it,
// down, round its side with one eye, down, and up in the gap beside it with a wave. `at` is the top edge of the tooth.

/** The foot line is the top of the low wall between the teeth, this far from `at`; the teeth are drawn again in front, so
 *  that they hide whoever is behind them to the pixel. */
const WALL = -.47;
/** The low wall to the tooth's top, the same seen on screen. */
const TOOTH = .7;
/** Always sunk this much, so that the line cuts them; how high they are is made up with `hop`. */
const SUNK = .9;
/** From the seat to the middle of the gap. */
const GAP = .77;

/** How high the eyes are above the wall, for someone whose own are `own` above their feet. A face stands out in front, so
 *  its eyes are seen some .35 lower than this. */
type Height = number | ((own: number) => number);
const HIDDEN = -2.2;
/** Just the eyes over the tooth. */
const OVER = 1.22;
/** Round the side, the eyes lower than the tooth's top, so it is the tooth they look round. */
const ROUND = TOOTH + .22;
/** In the gap: as much of them as can be, their feet still well behind the wall. */
const UP = (own: number) => Math.min(own - .2, 1.3);

/** Frame, eyes' height, sideways. They move sideways only as far as the story wants them seen. */
const WAY: [number, Height, number][] = [
  [0, HIDDEN, 0], [8, HIDDEN, 0],
  // the top of the head first, ever so slowly, then the eyes
  [22, ROUND, 0], [28, ROUND, 0], [40, OVER, 0], [60, OVER, 0], [66, HIDDEN, 0],
  // round the side
  [70, HIDDEN, 0], [80, ROUND, 0], [90, ROUND, -.5], [104, ROUND, -.5], [110, ROUND, 0], [116, HIDDEN, 0],
  // along behind the wall, and up
  [122, HIDDEN, GAP], [130, (own) => UP(own) + .14, GAP], [134, UP, GAP], [156, UP, GAP], [164, HIDDEN, GAP], [168, HIDDEN, GAP],
];

const ease = (t: number) => t * t * (3 - 2 * t);

function pose(_seat: number, k: number): Pose {
  const n = WAY.findIndex(([at]) => at > k), [a, high0, x0] = WAY[n - 1], [b, high1, x1] = WAY[n], t = ease((k - a) / (b - a));
  const height = (h: Height, own: number) => (typeof h === "number" ? h : h(own));
  const side = x0 + (x1 - x0) * t, leaning = k >= 70 && k < 116 ? side : 0;
  // Over the tooth they look to one side and then the other, to see whether anyone has seen.
  const face: Face = k >= 46 && k < 50 ? 3 : k >= 53 && k < 57 ? 1 : 0;
  const waving = k >= 134 && k < 158, up = .36 + .08 * Math.sin(((k - 134) / 12) * 2 * Math.PI);
  const arms: Arm[] = waving ? [[1, .28, 0, up]] : [];
  return {
    dy: WALL, dx: side, sunk: SUNK, face, arms,
    lean: leaning * .2 + (waving ? .04 : 0),
    blink: [43, 44, 96, 97, 148, 149].includes(k),
    // Every kind has its eyes at its own height, known only once it is built; `hop` is read after this.
    hold(_s, p: Body): Dot[] {
      const own = p.eyeline ?? 1.3;
      p.pose.hop = height(high0, own) * (1 - t) + height(high1, own) * t + SUNK - own;
      return [];
    },
  };
}

/** The two teeth as battlements.png has them, a letter a pixel. */
const EDGE = "#a48976", LIT = "#ffeea2", STONE = "#e4bd83";
/** The stand's place, a little nearer than whoever peeks. */
const NEAR = -.5;
/** Their left columns in its picture, and their widths. */
const TEETH = [[46, 8], [62, 7]];
/** Their top row in its picture. */
const TOP = 55;

function teeth(): Dot[] {
  return TEETH.flatMap(([left, wide]) => Array.from({ length: wide * 5 }, (_, n): Dot => {
    const i = n % wide, j = Math.floor(n / wide), colour = j === 0 || (j === 1 && (i === 0 || i === wide - 1)) ? EDGE : j === 1 ? LIT : STONE;
    return [(left + i + .5 - 50) / 10, 0, (60 - (TOP + j) - .5) / (10 * Math.SQRT1_2), colour];
  }));
}

export default {
  loop: 168,
  when: [],
  seats: [{ x: 0, y: 0, face: 0 }],
  least: 1,
  pose,
  stand: [{ x: 0, y: NEAR, draw: teeth }],
} satisfies Act;
