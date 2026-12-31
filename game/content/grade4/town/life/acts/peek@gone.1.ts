import { draw, type Dot, type Solids } from "../../../../../src/life/draw";
import type { Act, Body, Pose } from "../../../../../src/life/figure";
import { px } from "../../../../../src/life/pixels";

// The lookout in the Peek-a-Porthole (buildings/gone.1, porthole.py): somebody comes up in the little round window, puts
// their fingers round their eyes for spectacles as big as an owl's, peers slowly one way and the other like a spy, spots
// something below, cranes down at it, pushes the spectacles up to be sure with their own two small eyes, and ducks.
//
// Whoever is inside is only ever seen in the glass, so nothing of theirs is drawn as usual (as peekaboo@round.1.ts does it):
// their own body is drawn aside, and the part the window shows is put back pixel by pixel. The glass is porthole.png's,
// columns 127 to 134 and rows 59 to 65, round; the two halves of its crossed bars slide apart while someone is there.
// Columns here count from the glass's left, rows upward from its bottom.

/** Each row of the round glass, from the bottom: its first and last column. */
const GLASS: [number, number][] = [[1, 6], [0, 7], [0, 7], [0, 7], [0, 7], [1, 6], [3, 4]];
const WIDE = 8, HIGH = GLASS.length;
/** The glass's first column, from where the seat is drawn. */
const LEFT = -4;
/** Lifted this far, the body's own picture is out of its own. */
const GONE = 100;
const DARK = "#3a2532", DEEP = "#230820", INK = "#0d021e", WHITE = "#faf3e0", HAND = "#38343f";

/** Frame and value, eased from one to the next. */
type Way = [number, number][];
const ease = (t: number) => t * t * (3 - 2 * t);
function on(way: Way, k: number) {
  const n = way.findIndex(([at]) => at > k);
  if (n < 1) return way[n ? way.length - 1 : 0][1];
  const [a, from] = way[n - 1], [b, to] = way[n];
  return from + (to - from) * ease((k - a) / (b - a));
}
const lerp = (way: Way, k: number) => Math.round(on(way, k));

const OPEN: Way = [[10, 0], [16, 1], [166, 1], [173, 0]];
/** Rows short of all the way up: 7 is out of sight. The top of the head first, then all of it; and down in a flash. */
const RISE: Way = [[16, 7], [26, 4], [34, 4], [43, 0], [154, 0], [158, 7]];
/** The hands, rows short of the eyes: up over the sill, then round the eyes. */
const HANDS: Way = [[43, 6], [48, 2], [55, 2], [58, 0]];
/** When the spectacles are pushed up out of the way, onto the forehead. */
const PUSHED = 140;
/** How many rows they all dip, craning at what is below. */
const DIP: Way = [[123, 0], [127, 1], [136, 1], [139, 0]];
/** Which way the whole of them turns. */
const TURN: Way = [[66, 0], [72, -1], [88, -1], [100, 1], [114, 1], [120, 0]];

/** Where the pupils are: [to the side, down]. */
function look(k: number): [number, number] {
  if (k >= 70 && k < 93) return [-1, 0];
  if (k >= 93 && k < 118) return [1, 0];
  return [0, k >= 123 && k < 139 ? 1 : 0];
}
const blinks = (k: number) => (k >= 60 && k < 62) || (k >= 119 && k < 121);

type Marks = Map<string, string>;
const put = (m: Marks, c: number, r: number, colour: string) => m.set(`${c},${r}`, colour);

/** Their own face, small: seen until the spectacles are over it, and again when they are lifted. */
function face(k: number): Marks {
  const m: Marks = new Map();
  if (k >= PUSHED) {
    // Bare again, and no bigger than that: two small eyes.
    for (const c of [2, 5]) for (const r of [0, 1]) put(m, c, r, k >= 149 && k < 151 ? HAND : INK);
  } else for (const c of [2, 5]) for (const r of [2, 3]) if (r === 2 || !(k >= 37 && k < 39)) put(m, c, r, INK);
  return m;
}

/** Two hands, each thumb and finger closed in a ring, another finger cocked above; `up` rows from the eyes. */
function spectacles(k: number): Marks {
  const m: Marks = new Map();
  const pushed = k >= PUSHED, [side, down] = look(k);
  // Pushed up, they are three rows higher, and go when the head goes.
  const up = pushed ? 3 - lerp(RISE, k) : -lerp(HANDS, k) - lerp(DIP, k);
  // Curled but open on the way up, and a moment more for all to see that they are hands.
  const closed = k >= 56;
  for (const [left, q] of [[0, -1], [4, 1]]) {
    const at = (c: number, r: number, colour: string) => put(m, left + (q < 0 ? c : 3 - c), r + up, colour);
    // The wrist, down out of the window.
    for (let r = pushed ? 1 : 0; r > -6; r--) at(0, r, HAND);
    if (pushed) {
      // Seen from a little below, a ring is flatter, and all of it fits under the top of the glass.
      for (const [c, r] of [[1, 0], [2, 0], [0, 1], [3, 1], [1, 2], [2, 2]]) at(c, r, HAND);
      continue;
    }
    if (!closed) {
      for (const [c, r] of [[1, 4], [0, 3], [0, 2], [1, 1], [1, 5]]) at(c, r, HAND);
      continue;
    }
    for (const [c, r] of [[1, 4], [2, 4], [0, 3], [3, 3], [0, 2], [3, 2], [1, 1], [2, 1]]) at(c, r, HAND);
    at(1, 5, HAND);
    // Inside the ring, an owl's eye.
    for (const c of [1, 2]) for (const r of [2, 3]) {
      const x = left + c, pupil = c === (side < 0 ? 1 : side > 0 ? 2 : q < 0 ? 2 : 1);
      // Lifted, the rings are empty, and whatever is behind shows through them.
      put(m, x, r + up, blinks(k) ? (r === 2 ? HAND : WHITE) : pupil && (!down || r === 2) ? INK : WHITE);
    }
  }
  return m;
}

/** Their own body from the front as the window frames it, its eyes in the middle of the glass. */
function body(s: Solids, p: Body): (c: number, r: number) => string | undefined {
  const list = s.list.slice(), eye = p.eyeline ?? 1.3;
  const front = Math.max(0, ...list.filter((q) => q.lo[2] <= eye && q.hi[2] >= eye).map((q) => -q.lo[1]));
  const own = draw((o) => { o.list = list; }, 44, 48, 38), shift = 2 - Math.floor((eye - front) * 10 * Math.SQRT1_2);
  return (c, r) => {
    const j = 37 - (r - shift), at = (j * 44 + 22 + c + LEFT) * 4;
    if (j < 0 || j >= 48 || own.data[at + 3] < 255) return;
    return "#" + [0, 1, 2].map((i) => own.data[at + i].toString(16).padStart(2, "0")).join("");
  };
}

/** The window while it is open. */
function inside(s: Solids, p: Body, k: number): Dot[] {
  const gap = Math.round((on(OPEN, k) * WIDE) / 2);
  if (!gap) return [];
  const at = body(s, p), eyes = face(k), hands = spectacles(k), low = lerp(RISE, k) + lerp(DIP, k), turn = lerp(TURN, k);
  const dots: Dot[] = [];
  for (let r = 0; r < HIGH; r++) for (let c = GLASS[r][0]; c <= GLASS[r][1]; c++) {
    if (c < WIDE / 2 - gap || c >= WIDE / 2 + gap) continue;
    const behind = r + low < 0 ? undefined : eyes.get(`${c - turn},${r + low}`) ?? at(c - turn, r + low);
    const colour = hands.get(`${c - turn},${r}`) ?? behind ?? (r >= HIGH - 2 ? DEEP : DARK);
    dots.push(px(LEFT + c, r, colour));
  }
  return dots;
}

function peeker(k: number): Pose {
  return {
    // Every kind is built differently, and known only once it is: then all of it goes, and the window's picture comes instead.
    hold(s, p) {
      const seen = inside(s, p, k);
      s.list.length = 0;
      p.pose.hop = GONE;
      return seen.map(([x, y, z, colour]): Dot => [x, y, z - GONE, colour]);
    },
  };
}

export default {
  loop: 192,
  when: [],
  seats: [{ x: 0, y: 0, face: 0 }],
  least: 1,
  pose: (_, k) => peeker(k),
} satisfies Act;
