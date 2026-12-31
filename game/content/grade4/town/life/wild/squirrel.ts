import type { Dot } from "../../../../../src/life/draw";
import { stamp } from "../../../../../src/life/pixels";
import type { Animal, Step } from "../../../../../src/life/wild";

// A red squirrel by its tree: it sits, flicks its tail, hops out, finds a nut, nibbles it and hops home.

/** Facing right. o coat, t tail, c cream, p paw, e eye, n nut, k the nut's cap. */
const SIT = [
  "..tttt......",
  ".tttttt.....",
  "ttttttt.o.o.",
  "tttttt..oo..",
  "ttttt..oooo.",
  "ttttt..ooeoo",
  "ttttt..ooocc",
  "ttttt.oooc..",
  ".tttooooocp.",
  "..ttoooooccc",
  "...tooooopp.",
];
/** Rows of a pose with its top ones changed. */
const top = (rows: string[], ...over: string[]) => [...over, ...rows.slice(over.length)];
const POSES: Record<string, string[]> = {
  sit: SIT,
  blink: SIT.map((r) => r.replace("e", "o")),
  // The tail's tip tips back, then curls over.
  back: top(SIT, "............", "ttttt.......", "tttttt..o.o."),
  curl: top(SIT, "...tttt.....", "..tttttt....", ".tttttt.o.o."),
  // Head down to the grass.
  sniff: [
    "..tttt......",
    ".tttttt.....",
    "ttttttt.....",
    "tttttt......",
    "ttttt.......",
    "ttttt...o.o.",
    "ttttt...oo..",
    "ttttt.oooooo",
    ".tttooooooeo",
    "..ttoooooocc",
    "...toooopppc",
  ],
  // The nut held up to its mouth, and the same with the head dipped to bite.
  hold: top(SIT, ...SIT.slice(0, 6), "ttttt..ooonk", "ttttt.ooopnn", ".tttooooocn."),
  bite: [
    "..tttt......",
    ".tttttt.....",
    "ttttttt.....",
    "tttttt..o.o.",
    "ttttt...oo..",
    "ttttt..oooo.",
    "ttttt..oooeo",
    "ttttt.oooonk",
    ".tttooooopnn",
    "..ttooooocc.",
    "...tooooopp.",
  ],
  // A hop: gathered to spring, stretched out in the air, and landing on its front paws.
  crouch: [
    ".ttt........",
    "ttttt.......",
    "ttttt.......",
    "tttt....o.o.",
    "tttt....oo..",
    ".ttt..ooooo.",
    ".ttoooooooeo",
    "..tooooooocc",
    "..ooooooocpp",
  ],
  leap: [
    ".ttt..........",
    "ttttt.........",
    "tttttt....o.o.",
    ".ttttt....oo..",
    "...tttt..oooo.",
    "....toooooooeo",
    ".....ooooooocc",
    ".....ooccccpp.",
    "....pp........",
  ],
  land: [
    ".ttt........",
    "ttttt.......",
    "ttttt.......",
    ".tttt...o.o.",
    "..ttt...oo..",
    "...ooooooooo",
    "...oooooooeo",
    "...oooooooc.",
    "...pp...pp..",
  ],
};

/** Each letter's colour: lit from the upper left, in itself, and on the edge away from the sun. */
const INKS: Record<string, [string, string, string]> = {
  o: ["#d57c47", "#c34a48", "#7c2938"],
  t: ["#f4964c", "#d57c47", "#8b5846"],
  c: ["#faf3e0", "#e9dabc", "#b09078"],
  p: ["#8b5846", "#724f40", "#5e3b32"],
  n: ["#e4bd83", "#c39d63", "#a57c5f"],
  k: ["#724f40", "#5e3b32", "#4e2c2f"],
  e: ["#230820", "#230820", "#230820"],
};

/** Where the middle of the body is in each pose, in columns from its left edge: the point that stays put. */
const MIDDLE: Record<string, number> = { leap: 8, land: 7 };

/** The block that casts each pose's shadow, placed so that none of it shows: x facing right and left, width, height. */
const SHADOW: Record<string, [number, number, number, number]> = {
  sit: [.25, .05, .5, .35], crouch: [.35, .15, .5, .35], sniff: [.35, .05, .5, .35], land: [.2, .3, .2, .35],
  leap2: [-.3, .24, .1, .14], leap3: [-.2, .29, .1, .45],
};

function pixels(rows: string[], dir: number, middle: number, lift: number): Dot[] {
  const empty = (i: number, j: number) => (rows[j]?.[i] ?? ".") === ".";
  return rows.flatMap((row, j) => [...row].flatMap((q, i) => {
    if (q === ".") return [];
    // The sun stays on the left whichever way it faces.
    const dark = empty(i + dir, j) || j === rows.length - 1, lit = empty(i - dir, j) || empty(i, j - 1);
    return stamp([q], { [q]: INKS[q][dark ? 2 : lit ? 0 : 1] }, dir > 0 ? i - middle : middle - 1 - i, rows.length - 1 - j + lift);
  }));
}

type Beat = [frames: number, pose: string, x?: number, y?: number, lift?: number];

/** One hop of `far` pixels on, and `down` pixels toward us, from (x, y). */
const hop = (x: number, y: number, far: number, down: number): Beat[] => {
  const at = (t: number) => [Math.round(x + far * t), Math.round(y + down * t)] as const;
  return [
    [4, "crouch", ...at(0)],
    [2, "leap", ...at(.25), 2],
    [3, "leap", ...at(.5), 3],
    [2, "leap", ...at(.75), 2],
    [3, "land", ...at(1)],
    [8, "sit", ...at(1)],
  ];
};
const flick = (x: number, y: number): Beat[] => [[4, "back", x, y], [5, "sit", x, y], [4, "curl", x, y], [6, "sit", x, y], [4, "back", x, y]];
const chew = (x: number, y: number, times: number): Beat[] => Array.from({ length: times }, (): Beat[] => [[5, "hold", x, y], [4, "bite", x, y]]).flat();

/** The loop, facing the way it starts: [frames, pose, x, y, lift], x counted that way; `back` turns it for home. */
const OUT: Beat[] = [
  [40, "sit"], [3, "blink"], [20, "sit"], ...flick(0, 0), [36, "sit"],
  ...hop(0, 0, 5, 1), ...hop(5, 1, 5, 2),
  [14, "sit", 10, 3], [24, "sniff", 10, 3], ...chew(10, 3, 6), [5, "hold", 10, 3], [30, "sit", 10, 3], [3, "blink", 10, 3], [12, "sit", 10, 3],
];
const BACK: Beat[] = [
  ...hop(-10, 3, 5, -1), ...hop(-5, 2, 5, -2),
  [20, "sit"], ...flick(0, 0), [30, "sit"],
];
/** The end of the loop, turned back to face as it began. */
const REST = 50;

const frames = [...OUT.map((b) => [b, 1] as const), ...BACK.map((b) => [b, -1] as const), [[REST, "sit"] as Beat, 1] as const]
  .flatMap(([[n, pose, x = 0, y = 0, lift = 0], way]) => Array.from({ length: n }, () => ({ pose, x, y, lift, way })));

export default {
  size: { w: 22, h: 20, foot: 16 },
  loop: frames.length,
  reach: { x: 18, y: 6 },
  step(k, n): Step {
    const f = frames[k], dir = n % 2 ? -1 : 1;
    // Going home it has turned about, so x (counted its way) and its facing both flip.
    return { key: `${f.pose}:${dir * f.way}:${f.lift}`, x: dir * f.way * f.x || 0, y: f.y };
  },
  draw(s, key) {
    const [pose, way, lift] = key.split(":"), dir = Number(way), up = Number(lift);
    // A thin block hidden behind the pixels, only there to cast the shadow.
    const [right, left, w, h] = SHADOW[pose === "leap" ? `leap${up}` : pose] ?? SHADOW.sit;
    s.box("#c34a48", dir > 0 ? right : left, 0, up / 7.07, w, .05, h);
    return pixels(POSES[pose], dir, MIDDLE[pose] ?? 6, up);
  },
} satisfies Animal;
