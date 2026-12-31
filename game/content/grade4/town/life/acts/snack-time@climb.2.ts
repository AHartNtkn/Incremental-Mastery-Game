/** Snack time at the crocodile house (climb.2). Two hold up snack crates: 29 and 41. The one with 29 is very proud of
 *  that nine and taps it. Then both look at the first digits, which light up: 4 is more than 2. The 41 sails up into the
 *  open jaws; gulp, the crocodile shuts its eyes with delight. The loser sets its crate down and sulks, arms folded.
 *  The empty crate comes back with a biscuit on it, and the winner breaks it in two and shares.
 *
 *  Crates and biscuit are placed pixel by pixel: columns right and rows up from the activity's middle. The closed eyes
 *  cover the crocodile's own (building.png, x 149 to 173, y 57 to 65). */
import type { Dot, Solids } from "../../../../../src/life/draw";
import type { Act, Arm, Face, Pose } from "../../../../../src/life/figure";
import { span, swing } from "../../../../../src/life/motion";
import { C45, px, stamp } from "../../../../../src/life/pixels";

const LOOP = 480;
const mix = (a: number, b: number, t: number) => a + (b - a) * t;
const ease = (k: number, a: number, b: number) => swing(span(k, a, b));
const within = (k: number, a: number, b: number) => k >= a && k < b;

// --- when ---

const LIFT = 24, TAP = 66, LOOK = 150, KNOWN = 190, THROW = 238, IN = 290, GONE = 306, BACK = 338, LANDED = 376;
const TAKE = 380, WALK = 386, THERE = 408, BREAK = 420, EAT = 434, HOME = 456, END = 478;

// --- the crates ---

const SEAT = 1.2;
/** The crates' middle columns, the row they are held at, and the mouth's. */
const LEFT = -24, RIGHT = 24, HELD = 5, MOUTH: [number, number] = [-8, 28], LIP = 30;
const DIGITS: Record<string, string[]> = {
  "2": [".###.", "#...#", "....#", "...#.", "..#..", ".#...", "#####"],
  "4": ["...#.", "..##.", ".#.#.", "#..#.", "#####", "...#.", "...#."],
  "9": ["###", "#.#", "###", "..#", "###"],
  "1": [".#.", "##.", ".#.", ".#.", "###"],
};
const WOOD = { d: "#724f40", w: "#c39d63", l: "#e4bd83", f: "#faf3e0" };
/** The snacks heaped on top, `n` of them, as on the building's own crates. */
const snacks = (c: number, r: number, n = 4): Dot[] =>
  Array.from({ length: n }, (_, i) => stamp([".h.", "ooo"], i % 2 ? { h: "#ffeea2", o: "#e3b347" } : { h: "#eeada4", o: "#b47a8f" }, c - 6 + 3 * i + (i > 1 ? 1 : 0), r + 12)).flat();
const RED = "#9e3443", INK = "#10142b", LIT = "#f9cc69", BRIGHT = "#ffeea2";
/** A crate 13 wide and 11 high, its bottom row at r. `lit`: the first digit's ground. */
function crate(c: number, r: number, first: string, rest: string, lit?: string): Dot[] {
  const x = c - 6, face = ["lllllllllllll", ...Array<string>(9).fill("wfffffffffffw"), "ddddddddddddd"];
  return [
    ...stamp(face, WOOD, x, r + 10),
    ...(lit ? stamp(Array<string>(9).fill("#######"), { "#": lit }, x + 1, r + 9) : []),
    ...stamp(DIGITS[first], { "#": RED }, x + 2, r + 8),
    ...stamp(DIGITS[rest], { "#": INK }, x + 8, r + 6),
  ];
}
const lifted = (k: number) => Math.round(HELD * ease(k, LIFT, LIFT + 26));
const glow = (k: number) => (Math.floor(k / 9) % 2 ? LIT : BRIGHT);
const sparkle = (c: number, r: number): Dot[] => stamp([".#.", "###", ".#."], { "#": BRIGHT }, c - 1, r + 1);

/** The 29's: up, down again as its owner sulks, and to stay there. */
function losing(_s: Solids, k: number): Dot[] {
  const r = k < IN + 6 ? lifted(k) : Math.round(HELD * (1 - ease(k, IN + 6, IN + 30)));
  const lit = within(k, LOOK, KNOWN) ? glow(k) : undefined;
  const dots = [...crate(LEFT, r, "2", "9", lit), ...snacks(LEFT, r)];
  // Tap, tap, tap on the nine.
  const t = k - TAP - 14;
  if (t >= 0 && t < 66 && t % 22 < 8) dots.push(...stamp(["#..#..#", ".#.#.#."], { "#": "#faf3e0" }, LEFT, r + 15));
  if (within(k, LOOK, KNOWN) && k % 24 < 14) dots.push(...sparkle(LEFT - 8, r + 11));
  return dots;
}

/** The 41 standing or held on the right. */
function winning(_s: Solids, k: number): Dot[] {
  if (within(k, THROW, LANDED)) return [];
  const r = k >= LANDED ? 0 : lifted(k);
  const lit = within(k, LOOK, THROW) ? glow(k) : undefined;
  // Eaten: the crate is empty until new snacks pop up in it, one by one.
  const dots = [...crate(RIGHT, r, "4", "1", lit), ...snacks(RIGHT, r, k < LANDED ? 4 : Math.max(0, Math.floor((k - HOME) / 5)))];
  if (within(k, LOOK, THROW) && k % 24 < 14) dots.push(...sparkle(RIGHT - 8, r + 11), ...(k >= KNOWN ? sparkle(RIGHT + 8, r + 9) : []));
  return dots;
}

// --- in the air, and the biscuit ---

const BISCUIT = [".ooooo.", "oyycyyo", "oyyyyco", "ocyyyyo", "oyyycyo", ".ooooo."], CRUMB = { o: "#8b5846", y: "#f9cc69", c: "#5e3b32" };
const NEAR = 4;
/** Where the winner stands, in columns. */
const winnerAt = (k: number) => Math.round(mix(12, 3, ease(k, WALK, THERE) * (1 - ease(k, HOME, END))));

function air(_s: Solids, k: number): Dot[] {
  const dots: Dot[] = [];
  const arc = (from: [number, number], to: [number, number], t: number, high: number): [number, number] =>
    [Math.round(mix(from[0], to[0], t)), Math.round(mix(from[1], to[1], t) + high * Math.sin(Math.PI * t))];
  if (within(k, THROW, IN)) {
    const [c, r] = arc([RIGHT, HELD], MOUTH, ease(k, THROW, IN), 14);
    dots.push(...crate(c, r, "4", "1"), ...snacks(c, r));
  }
  // Down it goes, out of sight behind the lower teeth.
  if (within(k, IN, GONE)) {
    const r = Math.round(mix(MOUTH[1], LIP - 15, ease(k, IN, GONE)));
    dots.push(...[...crate(MOUTH[0], r, "4", "1"), ...snacks(MOUTH[0], r)].filter(([, , z]) => z * C45 * 10 > LIP));
  }
  // Crumbs tumble out of the gulp.
  if (within(k, GONE, GONE + 22)) {
    const t = span(k, GONE, GONE + 22);
    for (const [c, side] of [[-16, -5], [-10, -1], [-2, 4]] as const) dots.push(...stamp(["##", "##"], { "#": "#e4bd83" }, c + Math.round(side * t), Math.round(32 - 22 * t * t)));
  }
  // Out comes the crate again, and on it one biscuit.
  if (within(k, BACK, LANDED)) {
    const [c, r] = arc(MOUTH, [RIGHT, 0], ease(k, BACK, LANDED), 12);
    dots.push(...crate(c, r, "4", "1"), ...stamp(BISCUIT, CRUMB, c - 3, r + 17));
  }
  // The biscuit: taken up, carried over, broken, and eaten bite by bite.
  if (within(k, LANDED, BREAK)) {
    const hand: [number, number] = [winnerAt(k) - 9, 6];
    const top: [number, number] = [RIGHT, 12];
    const [c, r] = k < TAKE ? top : k < WALK ? arc(top, hand, ease(k, TAKE, WALK), 3) : hand;
    dots.push(...stamp(BISCUIT, CRUMB, c - 3, r + 5));
  }
  if (within(k, BREAK, HOME)) {
    const apart = ease(k, BREAK, EAT - 2), bite = k < EAT + 6 ? 0 : k < EAT + 14 ? 1 : 2;
    if (k < HOME - 2) {
      // Jagged where it broke; bitten from the outer side.
      const edge = (j: number) => (j % 2 ? 4 : 3);
      const left = BISCUIT.map((row, j) => row.slice(bite, edge(j))), right = BISCUIT.map((row, j) => row.slice(edge(j), 7 - bite));
      const r = 12;
      dots.push(...stamp(left, CRUMB, Math.round(-8 - 3 * apart) + bite, r), ...stamp(right, CRUMB, Math.round(-5 + 3 * apart), r));
    }
    if (k < BREAK + 8) dots.push(...stamp(["#...#", ".....", "..#.."], { "#": "#faf3e0" }, -6, 16));
  }
  return dots.map(([x, y, z, col]): Dot => [x, y, z + NEAR / (10 * C45), col]);
}

// --- the crocodile's eyes, shut with delight ---

/** Rows of each eye from y 57 down: first and last x. */
const EYES: [number, number][][] = [
  [[151, 156], [150, 157], [150, 158], [149, 158], [149, 158], [149, 158], [149, 158], [149, 158], [150, 156]],
  [[166, 171], [165, 172], [164, 173], [164, 173], [164, 173], [164, 173], [164, 173], [164, 173], [165, 171]],
];
const BEHIND = 4;
function eyes(_s: Solids, k: number): Dot[] {
  // A blink on the way down, and on the way up.
  if (!within(k, GONE, BACK - 4)) return [];
  const half = k < GONE + 4 || k >= BACK - 8;
  return EYES.flatMap((rows) => rows.flatMap(([a, b], j) => {
    if (half && j > 4) return [];
    return Array.from({ length: b - a + 1 }, (_, i) => {
      const x = a + i, mid = (rows[3][0] + rows[3][1]) / 2, off = Math.abs(x - mid);
      const arc = !half && ((off < 2 && j === 3) || (off >= 2 && off < 3 && j === 4) || (off >= 3 && off < 4.6 && j === 5));
      const colour = arc || (half && j === 4) ? "#10142b" : j < 2 ? "#88ba5d" : j < 7 ? "#72a759" : "#54924f";
      return px(x - 136, 116 - (57 + j) - BEHIND, colour);
    });
  }));
}

// --- the two ---

const hang = (side: -1 | 1): Arm => [side, .06, 0, -.32];
const HANG: Arm[] = [hang(-1), hang(1)];
/** The outer hand under its crate, from hanging (0) to up (1). */
const under = (side: -1 | 1, t: number): Arm => [side, mix(.06, .46, t), mix(0, .2, t), mix(-.32, -.06, t)];
const FOLDED: Arm[] = [[-1, -.42, .22, -.1], [1, -.42, .26, -.22]];

/** A cross little scribble over the sulker's head, whatever its height. */
const cross = (k: number) => (s: Solids): Dot[] => {
  const head = Math.max(...s.list.filter((p) => p.colour !== "#38343f").map((p) => p.hi[2]));
  const r = Math.round(head * 10 * C45) + 6 + (Math.floor(k / 14) % 2);
  return stamp(["..##.#..", ".#..#.#.", "#.##...#", ".#..###."], { "#": "#4c3d48" }, -1, r + 3);
};

function boaster(k: number): Pose {
  const blink = k % 71 < 3;
  const up = ease(k, LIFT, LIFT + 26);
  const holding: Arm[] = [under(-1, up), hang(1)];
  if (k < TAP) return { arms: holding, blink, look: k >= LIFT + 26 ? [-1, 0] : undefined };
  if (k < LOOK - 14) {
    // Turned to its own crate: that nine!
    const t = k - TAP - 8, reach = t >= 0 && t < 72 ? Math.sin(Math.PI * Math.min(1, (t % 22) / 14)) : 0;
    if (k < TAP + 8 || k >= TAP + 76) return { arms: holding, hop: k >= TAP + 80 && k < TAP + 90 ? .15 * Math.sin(Math.PI * span(k, TAP + 80, TAP + 90)) : 0, blink };
    return { face: 3, arms: [[-1, 0, .3, -.1], [1, 0, mix(.3, .55, Math.max(0, reach)), .12]], blink };
  }
  if (k < KNOWN) return { arms: holding, look: [1, 0], blink: k >= LOOK + 26 && k < LOOK + 29 };
  // Oh.
  if (k < THROW) return { arms: holding, look: [1, 0], lean: -.05 * ease(k, KNOWN, KNOWN + 16) };
  if (k < IN + 6) return { arms: holding, look: k > THROW + 20 ? [-1, 1] : [1, 1], lean: -.05, blink };
  if (k < IN + 30) return { arms: [under(-1, 1 - ease(k, IN + 6, IN + 30)), hang(1)], blink: k > IN + 16 };
  if (k < THERE + 4) return { hold: k > IN + 36 && k < WALK ? cross(k) : undefined, arms: FOLDED, lean: -.11 * ease(k, IN + 30, IN + 44), look: [-1, 0], blink: blink || within(k, IN + 46, IN + 62) || within(k, BACK + 20, BACK + 34), wink: within(k, WALK + 8, THERE + 4) ? -1 : undefined };
  if (k < BREAK - 4) return { arms: FOLDED, lean: -.11 * (1 - ease(k, THERE + 4, BREAK - 4)), look: [1, 0] };
  if (k < HOME) {
    const munch = k >= EAT ? Math.floor((k - EAT) / 5) % 2 : 0;
    return { arms: [hang(-1), [1, .4, .2, -.08]], look: [1, 0], blink: k >= EAT && munch === 1, hop: k >= EAT + 4 && k < EAT + 14 ? .18 * Math.sin(Math.PI * span(k, EAT + 4, EAT + 14)) : 0 };
  }
  return { arms: HANG, blink };
}

function winner(k: number): Pose {
  const blink = (k + 31) % 67 < 3;
  const holding: Arm[] = [hang(-1), under(1, ease(k, LIFT, LIFT + 26))];
  if (k < TAP) return { arms: holding, blink, look: k >= LIFT + 26 ? [1, 0] : undefined };
  if (k < LOOK - 14) return { arms: holding, look: [-1, 0], blink };
  if (k < KNOWN) return { arms: holding, look: [-1, 0], blink: k >= LOOK + 32 && k < LOOK + 35 };
  if (k < KNOWN + 30) return { arms: holding, hop: .28 * Math.abs(Math.sin(Math.PI * span(k, KNOWN, KNOWN + 30) * 2)) };
  if (k < THROW) return { arms: [hang(-1), [1, .46, .2, -.06 - .2 * ease(k, KNOWN + 30, THROW - 6)]], look: [-1, 1], lean: .1 * ease(k, KNOWN + 30, THROW - 6) };
  if (k < IN) return { arms: [hang(-1), [1, mix(.46, .1, ease(k, THROW, THROW + 14)), .1, .42]], look: [-1, 1], lean: -.07 * Math.sin(Math.PI * span(k, THROW, IN)), blink: false };
  if (k < BACK) {
    const glad = within(k, GONE, GONE + 24);
    return { arms: glad ? [[-1, .3, .05, .4], [1, .3, .05, .4]] : HANG, hop: glad ? .25 * Math.abs(Math.sin(Math.PI * span(k, GONE, GONE + 24) * 2)) : 0, look: k < GONE ? [-1, 1] : k >= GONE + 24 ? [-1, 0] : undefined, blink };
  }
  if (k < TAKE) return { arms: HANG, look: [-1, k < LANDED - 12 ? 1 : 0], blink };
  if (k < WALK) return { arms: [hang(-1), [1, .4, .2, .05]], look: [1, 0] };
  const offer: Arm[] = [[-1, .42, .22, -.08], hang(1)], at = (winnerAt(k) - 12) / 10;
  if (k < THERE) return { face: 3 as Face, dx: at, step: Math.floor(k / 5) % 4, arms: [[-1, 0, .45, -.1], [1, 0, .45, -.1]] };
  if (k < HOME) {
    const munch = k >= EAT ? Math.floor((k - EAT + 3) / 5) % 2 : 0;
    return { dx: at, arms: offer, look: [-1, 0], blink: k >= EAT && munch === 1, hop: k >= EAT + 9 && k < EAT + 19 ? .18 * Math.sin(Math.PI * span(k, EAT + 9, EAT + 19)) : 0 };
  }
  if (k < END) return { face: 1 as Face, dx: at, step: Math.floor(k / 5) % 4, arms: HANG };
  return { arms: HANG };
}

export default {
  loop: LOOP,
  when: ["recess", "lunch"],
  seats: [{ x: -SEAT, y: 0, face: 0 }, { x: SEAT, y: 0, face: 0 }],
  least: 2,
  pose: (seat: number, k: number) => (seat === 0 ? boaster(k) : winner(k)),
  stand: [
    { x: 0, y: BEHIND / (10 * C45), draw: eyes },
    { x: 0, y: .01, draw: losing },
    { x: 0, y: -.01, draw: winning },
    { x: 0, y: -NEAR / (10 * C45), draw: air },
  ],
} satisfies Act;
