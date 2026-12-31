import { draw, type Dot, type Solids } from "../../../../../src/life/draw";
import type { Act, Arm, Body, Face, Pose } from "../../../../../src/life/figure";
import { px } from "../../../../../src/life/pixels";

// Peekaboo at the Peek-Out Windows of the halfway station (buildings/round.1, windows.py): a shy peek in the left one, faces
// in the right one, and down as soon as the friend outside waves back.
//
// Whoever is inside is only ever seen in the glass, so nothing of theirs is drawn as usual: their own body is drawn aside,
// and the part of it that the window shows is put back pixel by pixel, with a face big enough to read. The glass is windows.png's,
// columns 119 to 127 (left) and 152 to 161 (right) and rows 97 to 104, its crossed bars sliding away while someone is there.

/** From the left window to the right one. */
const ACROSS = 3.4;
/** Each window's glass, its first and last column from where whoever is inside stands, and its top row above their feet. */
const GLASS: [number, number][] = [[-4, 4], [-5, 4]];
const TOP = 7;
/** Lifted this far, the body's own picture and its eyes are out of theirs. */
const GONE = 100;

const DARK = "#3a2532", DEEP = "#230820", INK = "#0d021e", WHITE = "#faf3e0", TONGUE = "#e16052", MOUTH = "#6f0f32", HAND = "#eeada4";

type Mood = "look" | "left" | "right" | "blink" | "cross" | "tongue" | "oh";
/** A face in the glass, as pixels: [column from its middle, row above the sill, colour]. */
type Mark = [number, number, string];

const block = (c: number, r: number, w: number, h: number, colour: string): Mark[] => Array.from({ length: w * h }, (_, i): Mark => [c + (i % w), r + Math.floor(i / w), colour]);
/** Two eyes, white and round, the pupil `look` to the side. */
const eyes = (look: number, mirrored = false): Mark[] => [-1, 1].flatMap((q): Mark[] => [
  ...block(q * 2 - 1, 3, 3, 3, WHITE),
  ...block(q * 2 + (mirrored ? -q * look : look), 3, 1, 2, INK),
]);

function face(mood: Mood, wag: number): Mark[] {
  switch (mood) {
    case "look": return [...eyes(0), ...block(-1, 1, 3, 1, INK)];
    case "left": return [...eyes(-1), ...block(-1, 1, 3, 1, INK)];
    case "right": return [...eyes(1), ...block(-1, 1, 3, 1, INK)];
    case "blink": return [[-3, 4, INK], [-2, 4, INK], [-1, 4, INK], [1, 4, INK], [2, 4, INK], [3, 4, INK], ...block(-1, 1, 3, 1, INK)];
    // Huge eyes crossed at the nose, over two buck teeth.
    case "cross": return [
      ...[-1, 1].flatMap((q): Mark[] => [...block(q * 2 - 1, 3, 3, 4, WHITE), ...block(q, 3, 1, 2, INK)]),
      ...block(-2, 1, 5, 1, INK), ...block(-1, 0, 1, 1, WHITE), ...block(1, 0, 1, 1, WHITE), [-2, 0, INK], [0, 0, INK], [2, 0, INK],
    ];
    // Eyes screwed up, the longest tongue there is, and hands flapping at the ears.
    case "tongue": return [
      ...([[-3, 6], [-2, 5], [-3, 4]] as const).flatMap(([c, r]): Mark[] => [[c, r, INK], [-c, r, INK]]),
      ...block(-3, 2, 7, 1, MOUTH), ...block(-1, 0, 3, 2, TONGUE), [0, 1, MOUTH],
      ...[-1, 1].flatMap((q): Mark[] => {
        const up = q * wag > 0 ? 2 : 0;
        // the right window reaches one column less that way
        const c = q < 0 ? -4 : 3;
        return [...block(c, 1 + up, 1, 2, HAND), [c + q, 1 + up, HAND], [c + q, 3 + up, HAND]];
      }),
    ];
    case "oh": return [...[-1, 1].flatMap((q): Mark[] => [...block(q * 2 - 1, 3, 3, 4, WHITE), [q * 2, 4, INK]]), ...block(-1, 0, 3, 2, MOUTH)];
  }
}

/** Their own body from the front as the window frames it, its eyes' height at the middle of the face. */
function body(s: Solids, p: Body): (c: number, r: number) => string | undefined {
  const list = s.list.slice(), eye = p.eyeline ?? 1.3;
  const front = Math.max(0, ...list.filter((q) => q.lo[2] <= eye && q.hi[2] >= eye).map((q) => -q.lo[1]));
  const own = draw((o) => { o.list = list; }, 44, 48, 38), shift = 4 - Math.floor((eye - front) * 10 * Math.SQRT1_2);
  return (c, r) => {
    const j = 37 - (r - shift), at = (j * 44 + 22 + c) * 4;
    if (j < 0 || j >= 48 || own.data[at + 3] < 255) return;
    return "#" + [0, 1, 2].map((i) => own.data[at + i].toString(16).padStart(2, "0")).join("");
  };
}

/** What a window shows: `open` 0 (shut, as the building has it) to 1, and whoever is in it `rise` rows short of all the way up. */
function inside(s: Solids, p: Body, window: number, open: number, rise: number, mood: Mood, wag: number): Dot[] {
  const [first, last] = GLASS[window], wide = last - first + 1, gap = Math.round((open * wide) / 2), low = Math.round(rise);
  const at = body(s, p), marks = new Map(face(mood, wag).map(([c, r, colour]) => [`${c},${r}`, colour]));
  const dots: Dot[] = [];
  for (let c = first; c <= last; c++) {
    // The two halves of the window slide apart from the middle.
    if (c - first < wide / 2 - gap || c - first >= wide / 2 + gap) continue;
    for (let r = 0; r <= TOP; r++) {
      const colour = marks.get(`${c},${r + low}`) ?? at(c, r + low) ?? (r === TOP ? DEEP : DARK);
      dots.push(px(c, r, r + low < 0 ? DARK : colour));
    }
  }
  return dots;
}

/** Frame and value, eased from one to the next. */
type Way = [number, number][];
const ease = (t: number) => t * t * (3 - 2 * t);
function on(way: Way, k: number) {
  const n = way.findIndex(([at]) => at > k);
  if (n < 1) return way[n ? way.length - 1 : 0][1];
  const [a, from] = way[n - 1], [b, to] = way[n];
  return from + (to - from) * ease((k - a) / (b - a));
}

/** The frame from which they are behind the right window. */
const MOVED = 64;
const OPEN: Way = [[8, 0], [13, 1], [50, 1], [55, 0], [70, 0], [74, 1], [133, 1], [138, 0]];
/** Rows short of all the way up: 8 is out of sight. */
const RISE: Way = [
  // the top of the head, ever so slowly, then the eyes; and gone
  [13, 8], [21, 5], [26, 5], [32, 0], [46, 0], [50, 8],
  // up with a bounce in the other window, and down faster than that
  [74, 8], [80, -1], [83, 0], [128, 0], [132, 8],
];
/** What their face does from each frame on. */
const MOODS: [number, Mood][] = [[0, "look"], [35, "left"], [39, "right"], [43, "look"], [44, "blink"], [46, "look"], [84, "cross"], [99, "tongue"], [119, "oh"]];

function peeker(k: number): Pose {
  const there = k < MOVED ? 0 : 1, open = on(OPEN, k);
  const mood = MOODS.filter(([at]) => at <= k).pop()![1];
  return {
    dx: there * ACROSS,
    // Every kind is built differently, and known only once it is: then all of it goes, and the window's picture comes instead.
    hold(s, p) {
      const seen = open ? inside(s, p, there, open, on(RISE, k), mood, Math.floor(k / 4) % 2 ? 1 : -1) : [];
      s.list.length = 0;
      p.pose.hop = GONE;
      return seen.map(([x, y, z, colour]): Dot => [x, y, z - GONE, colour]);
    },
  };
}

/** Outside, below the right window: sees the faces, waves back, and is left with nobody to wave to. */
function friend(k: number): Pose {
  // They turn to the first peek, and after the last one to us.
  const faces: Face = k >= 150 && k < 176 ? 0 : 2;
  const arms: Arm[] = [];
  const wave = on([[107, 0], [113, 1], [136, 1], [146, 0]], k);
  // A big wave from side to side, which slows to a stop when there is nobody left.
  if (wave) {
    const swing = .5 + .4 * Math.sin(((k - 113) / 12) * 2 * Math.PI) * on([[128, 1], [138, 0]], k);
    arms.push([-1, .1 + wave * (.54 * Math.sin(swing) - .1), 0, wave * (.54 * Math.cos(swing) + .1) - .1]);
  }
  const shrug = on([[152, 0], [157, 1], [166, 1], [172, 0]], k);
  if (shrug) arms.push([-1, .1 + shrug * .22, 0, shrug * .1 - .1], [1, .1 + shrug * .22, 0, shrug * .1 - .1]);
  return {
    face: faces, arms,
    hop: k >= 34 && k < 40 ? Math.sin(((k - 34) / 6) * Math.PI) * .12 : k >= 113 && k < 125 ? Math.sin(((k - 113) / 12) * Math.PI) * .15 : 0,
    lean: on([[138, 0], [144, -.07], [148, -.07], [154, .06], [164, .06], [172, 0]], k),
    blink: [28, 29, 92, 93, 161, 162].includes(k),
  };
}

export default {
  loop: 180,
  when: [],
  seats: [{ x: 0, y: 0, face: 0 }, { x: 4.5, y: -3, face: 2 }],
  least: 2,
  pose: (seat, k) => (seat ? friend(k) : peeker(k)),
} satisfies Act;
