import { draw, type Dot, type Solids } from "../../../../../src/life/draw";
import type { Act, Body, Pose } from "../../../../../src/life/figure";
import { px } from "../../../../../src/life/pixels";

// Pop through at the Five Bull's-Eyes of the toss house (buildings/over.1, targets.py): a face squeezes out of hole 2 and
// grins; then one pops out of hole 4, surprised, and looks along to hole 2 as if that had been somebody else; then 1 and 5,
// quicker, each looking for the other one; and last the middle hole, arms and all, which is stuck, wriggles, and pops back.
//
// Nothing of them is drawn as usual: their own body is drawn aside, its colours round the eyes are squeezed into a round
// face, and that is put over the hole pixel by pixel. They stand on the building's ground line (dy takes back the height in
// building.json), so a column and a row here are the building's own: a hole's middle is 15 columns from the next, and lies
// between columns -1 and 0 and rows 5 and 6. The face stays between the awning's scallops (rows 9 up, columns 7 to 9 out).

/** The height building.json puts them at, and the holes, in units from the house's middle. */
const AT = { x: -1.5, z: .67 };
const HOLES = [-3, -1.5, 0, 1.5, 3];
/** Lifted this far, the body's own picture and its eyes are out of theirs. */
const GONE = 100;

const INK = "#0d021e", LIMB = "#10142b", WHITE = "#faf3e0", MOUTH = "#6f0f32", TONGUE = "#e16052";

type Mood = "ahead" | "grin" | "oh" | "left" | "right" | "blink" | "stuck" | "strain";
type Mark = [number, number, string];

const block = (c: number, r: number, w: number, h: number, colour: string): Mark[] => Array.from({ length: w * h }, (_, i): Mark => [c + (i % w), r + Math.floor(i / w), colour]);
/** Two big eyes, the pupils `look` to the side. */
const eyes = (look: number, tall = 3): Mark[] => [-4, 1].flatMap((c): Mark[] => [...block(c, 6, 3, tall, WHITE), ...block(c + 1 + look, 6, 1, 2, INK)]);
const both = (marks: [number, number][]): Mark[] => marks.flatMap(([c, r]): Mark[] => [[c, r, INK], [-1 - c, r, INK]]);
const O: Mark[] = [...block(-2, 2, 4, 2, MOUTH), ...block(-1, 1, 2, 1, MOUTH), ...block(-1, 4, 2, 1, MOUTH)];

function features(mood: Mood): Mark[] {
  switch (mood) {
    case "ahead": return [...eyes(0), ...block(-1, 3, 2, 1, INK)];
    case "left": return [...eyes(-1, 4), ...block(-2, 2, 2, 2, MOUTH)];
    case "right": return [...eyes(1, 4), ...block(0, 2, 2, 2, MOUTH)];
    case "oh": return [...eyes(0, 4), ...O];
    case "grin": return [...eyes(0), [-4, 4, INK], [3, 4, INK], ...block(-3, 4, 6, 1, INK), ...block(-3, 3, 6, 1, WHITE), [-4, 3, INK], [3, 3, INK], ...block(-3, 2, 6, 1, MOUTH), ...block(-2, 1, 4, 1, TONGUE)];
    case "blink": return [...both([[-4, 6], [-3, 7], [-2, 6]]), [-4, 4, INK], [3, 4, INK], ...block(-3, 3, 6, 1, INK)];
    // Eyes screwed up, > <, and a wobbly mouth, or teeth gritted with the effort.
    case "stuck": return [...both([[-4, 9], [-3, 8], [-2, 7], [-3, 6], [-4, 5]]), [-3, 2, INK], [-2, 3, INK], [-1, 2, INK], [0, 3, INK], [1, 2, INK], [2, 3, INK]];
    case "strain": return [...both([[-4, 9], [-3, 8], [-2, 7], [-3, 6], [-4, 5]]), ...block(-3, 1, 6, 4, INK), ...block(-2, 2, 4, 2, WHITE)];
  }
}

/** How far out they are: each row of the face from the bottom up, as half its width; its bottom row first. */
const SHAPES: { low: number; half: number[] }[] = [
  { low: 0, half: [] },
  { low: 0, half: [] },                                        // only eyes in the dark
  { low: 3, half: [2, 3, 4, 4, 3, 2] },                        // half way
  { low: 1, half: [3, 4, 5, 5, 5, 5, 5, 5, 4, 3] },           // out
  { low: 1, half: [4, 6, 6, 6, 6, 6, 6, 5] },                  // squashed wide
  { low: 0, half: [2, 3, 4, 4, 4, 4, 4, 4, 4, 3, 2] },         // drawn tall
];

/** The colours of their own front round the eyes: the one at `across` (-1 to 1) of their width, `up` rows from the eyes. */
function skin(s: Solids, p: Body): (across: number, up: number) => string {
  const list = s.list.slice(), eye = p.eyeline ?? 1.3;
  const front = Math.max(0, ...list.filter((q) => q.lo[2] <= eye && q.hi[2] >= eye).map((q) => -q.lo[1]));
  const own = draw((o) => { o.list = list; }, 44, 48, 38), at = 37 - Math.floor((eye - front) * 10 * Math.SQRT1_2);
  const rows: string[][] = Array.from({ length: 48 }, (_, j) => Array.from({ length: 44 }, (_, i) => (j * 44 + i) * 4).filter((n) => own.data[n + 3] === 255)
    // (the black of their legs and the like left out, or half the face is a hole)
    .filter((n) => own.data[n] + own.data[n + 1] + own.data[n + 2] > 170)
    .map((n) => "#" + [0, 1, 2].map((c) => own.data[n + c].toString(16).padStart(2, "0")).join("")));
  return (across, up) => {
    let j = Math.max(0, Math.min(47, at - up));
    // Past the top of them, or past the bottom, the nearest row there is.
    while (rows[j].length < 3 && j !== at) j += Math.sign(at - j);
    const row = rows[j];
    // Their outline is left out: it would be a stripe down the face.
    return row[Math.round(((across + 1) / 2) * (row.length - 3)) + 1] ?? "#f2bd3a";
  };
}

const darker = (colour: string, by: number) => "#" + [1, 3, 5].map((i, n) => Math.round(parseInt(colour.slice(i, i + 2), 16) * (1 - by) + [58, 30, 90][n] * by).toString(16).padStart(2, "0")).join("");

/** The face, `lean` columns to a side, as far out as `shape`. */
function face(s: Solids, p: Body, shape: number, mood: Mood, lean: number): Dot[] {
  if (!shape) return [];
  if (shape === 1) return [-3, 1].flatMap((c) => [...block(c, 5, 2, 2, WHITE), ...block(c + (mood === "left" ? 0 : 1), 5, 1, 1, INK)]).map(([c, r, colour]) => px(c, r, colour));
  const { low, half } = SHAPES[shape], at = skin(s, p), dots: Dot[] = [];
  const wide = Math.max(...half), inside = (c: number, r: number) => r >= low && r < low + half.length && c >= -half[r - low] && c < half[r - low];
  for (let r = low; r < low + half.length; r++) for (let c = -half[r - low]; c < half[r - low]; c++) {
    let colour = at((c + .5) / wide, Math.round((r - 7) / 2));
    // Round: a dark rim on the side away from the sun, a softer one towards it.
    if (!inside(c + 1, r) || !inside(c, r - 1)) colour = darker(colour, .55);
    else if (!inside(c - 1, r) || !inside(c, r + 1)) colour = darker(colour, .3);
    dots.push(px(c + lean, r, colour));
  }
  for (const [c, r, colour] of features(mood)) if (inside(c, r)) dots.push(px(c + lean, r, colour));
  return dots;
}

/** Both arms out of the middle hole, a hand on the wall each side, `up` rows from level. */
function arms(up: [number, number]): Dot[] {
  return [-1, 1].flatMap((q, n) => {
    const h = up[n], mirror = (c: number) => (q < 0 ? -1 - c : c);
    // out to the elbow, then to the hand; two pixels thick
    const path: [number, number][] = [[5, 3], [6, 3], [7, 3 + Math.round(h / 2)], [8, 3 + h]];
    return [
      ...path.flatMap(([c, r]): Mark[] => [[c, r, LIMB], [c, r - 1, LIMB]]),
      ...block(8, 3 + h, 3, 2, LIMB), [9, 5 + h, LIMB] as Mark,
    ].map(([c, r, colour]) => px(mirror(c), r, colour));
  });
}

/** Little marks flying off as they pop free. */
const pop = (far: number): Dot[] => [-1, 1].flatMap((q) => [[5, 8], [7, 5], [5, 2]].flatMap(([c, r]) => {
  const out = c + far, v = r + Math.sign(r - 5) * far;
  return [px(q < 0 ? -1 - out : out, v, WHITE), px(q < 0 ? -2 - out : out + 1, v + Math.sign(r - 5), WHITE)];
}));

/** From this frame on: which hole (1 to 5), how far out, the face they pull and how far they lean to a side. */
type Step = [at: number, hole: number, shape: number, mood?: Mood, lean?: number];
/** Out of a hole at `at`, the face there for `stay` frames, and in again; each move `quick` frames long. */
const visit = (at: number, hole: number, quick: number, stay: number, looks: [number, Mood, number?][], last: Mood): Step[] => [
  [at, hole, 1], [at + 2 * quick, hole, 2, looks[0][1]], [at + 3 * quick, hole, 4, looks[0][1]],
  ...looks.map(([after, mood, lean]): Step => [at + 4 * quick + after, hole, 3, mood, lean]),
  [at + 4 * quick + stay, hole, 2, last], [at + 5 * quick + stay, hole, 1, last], [at + 7 * quick + stay, hole, 0],
];

const STEPS: Step[] = [
  [0, 2, 0],
  // hole 2: a grin, a happy blink, gone
  ...visit(8, 2, 3, 30, [[0, "ahead"], [6, "grin"], [20, "blink"], [24, "grin"]], "grin"),
  // hole 4: what was that? along to hole 2
  ...visit(66, 4, 3, 40, [[0, "oh"], [10, "left", -1], [30, "oh"]], "oh"),
  // hole 1 and hole 5, quicker, looking along the row for the other one
  ...visit(130, 1, 2, 22, [[0, "oh"], [4, "right", 1]], "right"),
  ...visit(168, 5, 2, 22, [[0, "oh"], [4, "left", -1]], "left"),
  // the middle one: out with a grin, then it will not go back
  [204, 3, 1], [210, 3, 2, "ahead"], [213, 3, 4, "grin"], [216, 3, 3, "grin"], [228, 3, 3, "blink"], [230, 3, 3, "ahead"],
  // a tug, and another
  [234, 3, 4, "stuck"], [238, 3, 3, "oh"], [244, 3, 4, "strain"], [250, 3, 3, "stuck"],
  // a wriggle from side to side
  [254, 3, 3, "stuck", -1], [259, 3, 3, "stuck", 1], [264, 3, 3, "stuck", -1], [269, 3, 3, "stuck", 1],
  // one great heave, and pop
  [274, 3, 4, "strain"], [286, 3, 5, "oh"], [289, 3, 2, "oh"], [291, 3, 1, "oh"], [297, 3, 0],
];
/** While stuck: from each frame on, how high the left and right hands are. */
const HANDS: [number, number, number][] = [[210, 1, 1], [216, 3, 3], [222, 1, 1], [234, -1, -1], [238, 2, 2], [244, -2, -2], [250, 1, 1], [254, 3, -1], [259, -1, 3], [264, 3, -1], [269, -1, 3], [274, -2, -2], [286, 4, 4]];
/** The arms are out from here to there. */
const ARMS = [213, 289], POP = 289;

const from = <T extends [number, ...unknown[]]>(list: T[], k: number): T | undefined => list.filter(([at]) => at <= k).pop();

function pose(k: number): Pose {
  const [, hole, shape, mood = "ahead", lean = 0] = from(STEPS, k)!;
  return {
    dx: HOLES[hole - 1] - AT.x, dy: -AT.z,
    // Every kind is built differently, and known only once it is: then all of it goes, and the face comes instead.
    hold(s, p) {
      const seen: Dot[] = [];
      if (k >= ARMS[0] && k < ARMS[1]) { const [, left, right] = from(HANDS, k)!; seen.push(...arms([left, right])); }
      seen.push(...face(s, p, shape, mood, lean));
      if (k >= POP && k < POP + 8) seen.push(...pop(Math.floor((k - POP) / 3)));
      s.list.length = 0;
      p.pose.hop = GONE;
      return seen.map(([x, y, z, colour]): Dot => [x, y, z - GONE, colour]);
    },
  };
}

export default {
  loop: 300,
  when: [],
  seats: [{ x: 0, y: 0, face: 0 }],
  least: 1,
  pose: (_, k) => pose(k),
} satisfies Act;
