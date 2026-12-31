/** Watering King Eleven's flower boxes: a tiny can along the left box and then the right one, while a friend nods off in
 *  the open window above it, z's and all. The last splash goes in through the window. Up they sit, dripping; down out of
 *  sight; and out of the door for a gentle chase round the flag, until there is nothing for it but another nap. */
import { draw, type Dot, type Solids } from "../../../../../src/life/draw";
import type { Act, Body, Face, Hold, Pose } from "../../../../../src/life/figure";
import { span, swing } from "../../../../../src/life/motion";
import { C45, px, stamp } from "../../../../../src/life/pixels";

const LOOP = 408;
const ease = (k: number, a: number, b: number) => swing(span(k, a, b));
const bump = (k: number, a: number, b: number, c: number, d: number) => ease(k, a, b) - ease(k, c, d);
const within = (k: number, spans: [number, number][]) => spans.some(([a, b]) => k >= a && k < b);
/** A value through [frame, value] points, easing from each to the next. */
const path = (k: number, points: [number, number][]) => {
  let v = points[0][1];
  for (let i = 1; i < points.length; i++) if (k > points[i - 1][0]) v += (points[i][1] - v) * ease(k, points[i - 1][0], points[i][0]);
  return v;
};

// Everything is placed from the middle of the activity, which the seats put on a whole pixel of the building: its column
// 25 right of the front's middle, on the ground. So a column C and a row R here are column 165 + C and row 107 - R of the
// building's pictures (windows.png, flags.png).

// Seat 0 is in the right window (building.json); seat 1 is beside the left one.
const SLEEPER = { x: .07, y: .1 }, WATERER = { x: -6.4, y: -.5 };
/** Where the sleeper's own picture is, in columns and rows. */
const AT_WINDOW = [1, 1] as const;

// ---- The sleeper, seen in the window ----

/** The open window: the glass and a pixel of its frame, columns -4 to 4, rows 6 to 13. */
const HALF = 4, SILL = 6, HIGH = 8;
/** The frames they are in the window: from the end of the loop, round, until they duck down to go and get the waterer. */
const DUCKED = 228, BACK = 378;
const SPLASH = 176;
/** Lifted this far, the body's own picture and its eyes are out of theirs. */
const GONE = 100;

const DARK = "#3a2532", DEEP = "#230820", INK = "#0d021e", WHITE = "#faf3e0", MOUTH = "#6f0f32", BLUE = "#7bb4e0", DEEPBLUE = "#3d6db5", SHADE = "#2a566a";

/** Their own body from the front, with its eyes at row 3 of the window. */
function body(s: Solids, p: Body): (c: number, r: number) => string | undefined {
  const list = s.list.slice(), eye = p.eyeline ?? 1.3;
  const front = Math.max(0, ...list.filter((q) => q.lo[2] <= eye && q.hi[2] >= eye).map((q) => -q.lo[1]));
  const own = draw((o) => { o.list = list; }, 44, 48, 38), shift = 3 - Math.floor((eye - front) * 10 * C45);
  return (c, r) => {
    const j = 37 - (r - shift), at = (j * 44 + 22 + c) * 4;
    if (j < 0 || j >= 48 || own.data[at + 3] < 255) return;
    return "#" + [0, 1, 2].map((i) => own.data[at + i].toString(16).padStart(2, "0")).join("");
  };
}

/** How many rows short of sitting up they are: slowly sinking, a little start, sinking again. */
function low(k: number): number {
  if (k >= BACK) return path(k, [[BACK, 8], [386, 0], [394, 0], [LOOP, 1]]);
  return path(k, [[0, 1], [30, 3], [35, 0], [42, 1], [78, 3], [83, 0], [90, 1], [124, 3], [129, 0], [137, 1], [170, 3],
    [SPLASH, 3], [SPLASH + 3, -1], [SPLASH + 7, 0], [214, 0], [DUCKED, 9]]);
}
const asleep = (k: number) => k < SPLASH || k >= 394;

const Z = ["aaa", ".a.", "a..", "aaa"];
function zs(k: number): [number, number, string][] {
  if (!asleep(k)) return [];
  // One little z after another, drifting up the corner of the glass, each with a dark edge so that it shows on anyone.
  const up = Math.floor((k % 34) / 9), r = Math.min(up, 3), c = HALF - 2;
  const ink = Z.flatMap((row, j) => [...row].flatMap((q, i): [number, number][] => (q === "a" ? [[c + i, r + 3 - j]] : [])));
  const edge = ink.flatMap(([x, y]): [number, number, string][] => [[x - 1, y, DARK], [x, y - 1, DARK], [x + 1, y, DARK], [x, y + 1, DARK]]);
  return [...edge, ...ink.map(([x, y]): [number, number, string] => [x, y, WHITE])].filter(([x, y]) => x <= HALF && y >= 0 && y < HIGH);
}

/** The face, as pixels: column from the window's middle, row above the sill. */
function face(k: number): [number, number, string][] {
  if (asleep(k) || k >= 372) {
    const out: [number, number, string][] = [[-3, 3, INK], [-2, 3, INK], [1, 3, INK], [2, 3, INK]];
    // Mouth open a little on every other breath.
    if (Math.floor(k / 17) % 2) out.push([-1, 1, MOUTH], [0, 1, MOUTH]); else out.push([0, 1, MOUTH]);
    return out;
  }
  const eyes: [number, number, string][] = [];
  if (k < 196) {
    // Wide awake, all at once.
    for (const c of [-3, 1]) for (let i = 0; i < 2; i++) for (let j = 2; j < 5; j++) eyes.push([c + i, j, WHITE]);
    eyes.push([-2, 3, INK], [1, 3, INK], [-1, 0, MOUTH], [0, 0, MOUTH], [-1, 1, MOUTH], [0, 1, MOUTH]);
  } else {
    // Brows down, mouth turned down: who did that.
    eyes.push([-3, 5, INK], [-2, 5, INK], [-1, 4, INK], [0, 4, INK], [1, 5, INK], [2, 5, INK], [-2, 3, INK], [1, 3, INK], [-1, 1, INK], [0, 1, INK], [-2, 0, INK], [1, 0, INK]);
  }
  return eyes;
}

/** Water running off them in the window. */
function wet(k: number): [number, number, string][] {
  if (k < SPLASH || k >= DUCKED) return [];
  const out: [number, number, string][] = [];
  for (const [c, at] of [[-4, 0], [-2, 9], [3, 4], [4, 13], [0, 16]] as const) {
    const r = HIGH - 1 - (Math.floor((k - SPLASH + at) / 2) % 10);
    if (r >= 0 && r < HIGH - 1 && !(c > -4 && c < 3 && r < 6 && r > 1)) out.push([c, r + 1, WHITE], [c, r, BLUE]);
  }
  // A sheet of it over the top of the head.
  if (k < SPLASH + 30) for (let c = -3; c <= 2; c++) out.push([c, 6 + (c === -3 || c === 2 ? -1 : 0), c % 2 ? BLUE : DEEPBLUE]);
  return out;
}

const inWindow = (k: number) => k < DUCKED || k >= BACK;

/** What the window shows while they are in it. */
function window(s: Solids, p: Body, k: number): Dot[] {
  const at = body(s, p), down = Math.round(low(k)), aside = asleep(k) ? -1 : 0, tilt = asleep(k) && down >= 2 ? -1 : 0;
  const marks = new Map(face(k).map(([c, r, colour]) => [`${c},${r}`, colour]));
  const over = new Map([...wet(k), ...zs(k)].map(([c, r, colour]) => [`${c},${r}`, colour]));
  const dots: Dot[] = [];
  for (let c = -HALF; c <= HALF; c++) for (let r = 0; r < HIGH; r++) {
    // Over to one side to doze, the top of the head tipping further.
    const u = c - aside - (r + down > 2 ? tilt : 0);
    let skin = at(u, r + down);
    // A kind that draws its own eyes (it has no eyeline) shuts them too: their whites take the colour of its rims.
    if (p.eyeline === undefined && asleep(k) && ["#faf3e0", "#e6e3e3", "#c8c1c8", "#b4abc2", "#ac98c4"].includes(skin ?? "")) skin = "#d57c47";
    const own = marks.get(`${u},${r + down}`) ?? skin;
    const colour = over.get(`${c},${r}`) ?? (r + down < 0 ? DARK : own) ?? (r === HIGH - 1 ? DEEP : DARK);
    dots.push(px(c - AT_WINDOW[0], SILL + r - AT_WINDOW[1], colour));
  }
  return dots;
}

// ---- The chase ----

/** The way round: from the door, along the front, round the flag's pole at (1.5, 1.9) and back to the door's side. */
const LAP: [number, number][] = [[-1.4, -.8], [.6, -1], [2.2, 0], [2.7, 1.8], [1.9, 2.8], [1.05, 2.1], [1.4, .7], [.3, -.8], [-1.4, -1]];
const DOOR: [number, number] = [-2.5, -.5];
type Way = [number, number][];
const WATERER_WAY: Way = [[-1.1, WATERER.y], ...LAP, [WATERER.x, WATERER.y]];
const SLEEPER_WAY: Way = [DOOR, ...LAP, DOOR];
/** Where one is, so far (0 to 1) along a way. */
function along(way: Way, t: number): { x: number; y: number; face: Face } {
  const lengths = way.slice(1).map(([x, y], i) => Math.hypot(x - way[i][0], y - way[i][1]));
  let left = Math.min(.999999, Math.max(0, t)) * lengths.reduce((a, b) => a + b, 0), i = 0;
  while (left > lengths[i]) left -= lengths[i++];
  const [a, b] = [way[i], way[i + 1]], f = left / lengths[i], dx = b[0] - a[0], dy = b[1] - a[1];
  return { x: a[0] + dx * f, y: a[1] + dy * f, face: Math.abs(dx) > Math.abs(dy) * .6 ? (dx > 0 ? 1 : 3) : dy > 0 ? 2 : 0 };
}
const RUN = [238, 348] as const, AFTER = [240, 350] as const;

// ---- The waterer ----

/** Where the waterer stands while they are not running. */
function stands(k: number): number {
  if (k >= 150 && k < 238) return path(k, [[150, -1.45], [160, -1.1]]);
  return path(k, [[0, WATERER.x], [30, WATERER.x], [38, -5.9], [56, -5.9], [102, -1.45], [128, -1.45], [134, -1.2]]);
}
const running = (k: number) => k >= RUN[0] && k < RUN[1];
function watererAt(k: number): { x: number; y: number; face: Face } {
  if (running(k)) return along(WATERER_WAY, span(k, ...RUN));
  return { x: k >= RUN[1] ? WATERER.x : stands(k), y: WATERER.y, face: 1 };
}

/** From, to, and the column and row where the water lands. */
const POURS: [number, number, number, number][] = [[10, 30, -53, 5], [40, 56, -49, 5], [108, 126, -2, 5], [136, 154, 2, 5]];
const THROW = [164, SPLASH] as const;
const tip = (k: number) => POURS.reduce((v, [a, b]) => v + bump(k, a - 6, a, b, b + 6), 0);

/** A little yellow can, level, pouring and flung up: the art, the pixel held, the pixel the water leaves. */
const TIN = { o: "#4e2c2f", t: "#f9cc69", l: "#ffeea2", d: "#d57c47" };
const CANS: [string[], [number, number], [number, number]][] = [
  [["..ooo....",
    ".o...o...",
    "olllllo.o",
    "otttttooo",
    "odddddo..",
    ".ooooo..."], [0, 2], [8, 2]],
  [[".oo......",
    "o.lo.....",
    "olttloo..",
    ".ottttdo.",
    "..oddo.oo",
    "...oo...o"], [0, 2], [8, 5]],
  [["......ooo",
    "....ool.o",
    "..oltto..",
    "olttddo..",
    ".oddoo...",
    "..oo....."], [1, 4], [8, 0]]];

const drop = (c: number, r: number, y: number): Dot[] => [px(c, r, BLUE, y), px(c + 1, r, DEEPBLUE, y), px(c, r + 1, WHITE, y)];

const can = (k: number): Hold => (_s, _p, hands) => {
  const { x, y } = watererAt(k), x0 = Math.round(x * 10), y0 = Math.round(y * C45 * 10);
  const flung = k >= THROW[0] && k < SPLASH + 4, t = tip(k);
  const [art, [gu, gv], [su, sv]] = CANS[flung ? 2 : t > .5 ? 1 : 0];
  const [hx, hy, hz] = hands[0], u = Math.floor(hx * 10), v = Math.floor((hy + hz) * C45 * 10);
  const c = u - gu + 1, r = v + gv, front = hy - .2;
  const dots = stamp(art, TIN, c, r, front), spout: [number, number] = [c + su, r - sv];
  // Drops from the spout to the flowers.
  for (const [a, b, C, R] of POURS) for (let start = a; start < b - 2; start += 4) {
    const f = (k - start) / 9, to = [C - x0, R - y0];
    if (f >= 0 && f < 1) dots.push(...drop(Math.round(spout[0] + (to[0] - spout[0]) * f), Math.round(spout[1] + (to[1] - spout[1]) * f * f), front));
    else if (f >= 1 && f < 1.4) dots.push(px(to[0] - 1, to[1] + 1, WHITE, front), px(to[0] + 2, to[1] + 1, WHITE, front), px(to[0], to[1] + 2, BLUE, front));
  }
  // The last of it, in one long throw, up and in at the window.
  for (let n = 0; n < 6; n++) {
    const f = (k - THROW[0] - n) / 8;
    if (f < 0 || f >= 1) continue;
    const to = [-1 - x0, 11 - y0], u1 = Math.round(spout[0] + (to[0] - spout[0]) * f), v1 = Math.round(spout[1] + (to[1] - spout[1]) * f + 24 * f * (1 - f));
    dots.push(...drop(u1, v1, front), px(u1 + 1, v1 + 1, BLUE, front));
  }
  return dots;
};

function waterer(k: number): Pose {
  const at = watererAt(k), walking = running(k) || within(k, [[30, 38], [56, 102], [128, 134], [150, 160]]);
  const pose: Pose = { dx: at.x - WATERER.x, dy: at.y - WATERER.y, face: at.face };
  if (walking) pose.step = Math.floor(k / (running(k) ? 3 : 4)) % 4;
  pose.arms = [[-1, .02, .3, running(k) ? .05 : -.06 + .1 * tip(k)]];
  pose.hold = can(k);
  // Eyes shut and very pleased with themselves, as the last of it goes.
  if (within(k, [[2, 4], [70, 72], [118, 120], [162, 182], [356, 359], [396, 398]])) pose.blink = true;
  if (k >= 162 && k < 182) { pose.face = 0; pose.arms = [[-1, .2, .1, .3]]; }
  // What was that? Round they look: the window, and a jump.
  if (k >= 188 && k < 196) pose.hop = .25 * Math.sin((Math.PI * (k - 188)) / 8);
  if (k >= 196 && k < RUN[0]) {
    pose.lean = -.08 * ease(k, 198, 204) * (1 - ease(k, 214, 222));
    // Gone? They peer in from where they are, then turn to us.
    if (k >= 226 && k < 234) pose.face = 0;
    // And there they are at the door.
    if (k >= 234) { pose.face = 3; pose.hop = .3 * Math.sin((Math.PI * (k - 234)) / 4); }
  }
  // Getting their breath back.
  if (k >= RUN[1] && k < 386) { pose.face = 0; pose.hop = Math.floor(k / 9) % 2 ? .06 : 0; pose.blink = within(k, [[356, 359], [370, 374]]); }
  return pose;
}

// ---- The sleeper, out of doors ----

/** Water dripping off them as they go. */
const drips = (k: number): Hold => (s, p) => {
  const top = Math.round((Math.max(...s.list.map((q) => q.hi[2])) + (p.pose.hop ?? 0)) * C45 * 10), dots: Dot[] = [];
  for (const [c, at] of [[-5, 0], [4, 6], [-3, 11], [6, 15]] as const) {
    const f = (k + at) % 18;
    if (f < 12) dots.push(...drop(c, top - f, -.8));
  }
  return dots;
};

function sleeper(k: number): Pose {
  if (inWindow(k)) {
    return {
      blink: true,
      hold(s, p) {
        const seen = window(s, p, k);
        s.list.length = 0;
        p.pose.hop = GONE;
        return seen.map(([x, y, z, colour]): Dot => [x, y, z - GONE, colour]);
      },
    };
  }
  const running = k >= AFTER[0] && k < AFTER[1];
  const at = running ? along(SLEEPER_WAY, span(k, ...AFTER)) : { x: DOOR[0], y: DOOR[1], face: 0 as Face };
  const pose: Pose = { dx: at.x - SLEEPER.x, dy: at.y - SLEEPER.y, face: at.face };
  if (running) {
    pose.step = Math.floor(k / 3) % 4;
    // Arms out ahead, to catch them.
    pose.arms = [[-1, .05, .4, .05], [1, .05, .4, .05]];
  }
  if (k < AFTER[0]) {
    // Out of the door with a stamp.
    pose.face = k < 234 ? 0 : 3; pose.hop = k < 236 ? .2 * Math.sin((Math.PI * (k - DUCKED)) / 8) : 0;
    pose.arms = [[-1, .2, 0, -.35], [1, .2, 0, -.35]];
  }
  if (k >= AFTER[1]) {
    // Puffed out: a great big yawn, and back indoors.
    const yawn = bump(k, 352, 360, 366, 372);
    pose.face = k < 372 ? 0 : 2;
    pose.arms = [[-1, .1 + .18 * yawn, 0, -.3 + .66 * yawn], [1, .1 + .18 * yawn, 0, -.3 + .66 * yawn]];
    pose.blink = k >= 354 && k < 370;
    if (k >= 372) { pose.step = Math.floor(k / 4) % 4; pose.dy = DOOR[1] - SLEEPER.y + .5 * span(k, 372, BACK); }
  }
  if (k < 352) pose.hold = drips(k);
  return pose;
}

// ---- The window and the flag ----

/** The window stands open: its two halves swung out against the wall, the room dark behind. */
const SASH = ["ab", "cd", "cd", "cd", "ab", "cd", "cd", "cd", "ab"];
const GLAZE = { a: "#faf3e0", b: "#c8c1c8", c: "#c8c1c8", d: "#5596c4" };
function open(_s: Solids, k: number): Dot[] {
  const dots: Dot[] = [];
  for (let c = -HALF; c <= HALF; c++) for (let r = 0; r < HIGH; r++) dots.push(px(c, SILL + r - 2, r === HIGH - 1 ? DEEP : DARK));
  dots.push(...stamp(SASH, GLAZE, -8, 12), ...stamp(SASH.map((row) => row[1] + row[0]), GLAZE, 6, 12));
  // The splash, bursting out of the window all round.
  const f = (k - SPLASH) / 12;
  if (f >= 0 && f < 1) for (const [vx, vy] of [[-9, 5], [-6, 9], [-2, 10], [3, 10], [7, 8], [10, 4]]) {
    const c = Math.round(vx * (.4 + f)), r = Math.round(10 + vy * f * 1.6 - 9 * f * f) - 2;
    dots.push(px(c, r, BLUE), px(c + 1, r, DEEPBLUE), px(c, r + 1, WHITE));
  }
  return dots;
}

/** The right-hand flag and its pole again, to stand before whoever goes behind it: flags.png, columns 179 to 190, rows 36
 *  to 94. */
const FLAG: string[] = [
  "...aa.......", "..bcca......", "..bcca......", "...ade......", "....afggffff", "....ahhhhhhh", "....ahhhhhhh",
  "....eiihhhhh", "....eiihhhhh", "....eiiihhhh", "....eiiihhhg", "....eijkkkkg", "....eikkkkkg", "....eijjkkkg",
  "....eiiiiihh", "....eiiiiiih", "....eiiiiiih", "...ejiiiiiih", "....eiiiiiih", "....eggggggg",
  ...Array<string>(33).fill("....e......."), "...ee.......", "....e.......", "....e.......", "....j.......", "....j.......", "....j.......",
];
const FLAG_END = ["", "", "", "", "ff", "hhg", "hhg", "hhg", "hhg", "hgg", "g", "g", "g", "g", "gi", "hhg", "hhg", "hhg", "hhg", "ggg"];
const CLOTH = { a: "#724f40", b: "#8b5846", c: "#f9cc69", d: "#e3b347", e: "#4c3d48", f: "#83364f", g: "#4e0632", h: "#9e3443", i: "#7c2938", j: "#a57c5f", k: "#c39d63" };
/** Its foot is this many rows up from the middle of the activity. */
const FOOT = 13;
const flag = (): Dot[] => stamp(FLAG.map((row, i) => row + (FLAG_END[i] ?? "")), CLOTH, 11, 71 - FOOT);

export default {
  loop: LOOP,
  when: ["morning", "evening"],
  seats: [{ ...SLEEPER, face: 0 }, { ...WATERER, face: 1 }],
  least: 2,
  pose: (seat, k) => (seat ? waterer(k) : sleeper(k)),
  stand: [
    // (2 and 13 rows back, so that each is sorted where it is and drawn where the building has it)
    { x: 0, y: 2 / 10 / C45, draw: open },
    { needs: "flags", x: 0, y: FOOT / 10 / C45, draw: flag },
  ],
} satisfies Act;
