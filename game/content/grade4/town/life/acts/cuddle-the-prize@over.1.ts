/** Cuddling the prize at the toss house (buildings/over.1): one hugs Bertie the Big Bear, heaves him out of the booth and
 *  staggers about, seeing nothing, while a friend points the way. Whichever way the friend points, the bear goes the other,
 *  until they meet. A heap, the bear on top and two pairs of feet waving under him; then home they carry him, one at each
 *  end, and he gets a pat on the head. */
import type { Dot, Solids } from "../../../../../src/life/draw";
import type { Act, Face, Hold, Pose } from "../../../../../src/life/figure";
import { span, swing } from "../../../../../src/life/motion";
import { C45, line, px, stamp, type Spot } from "../../../../../src/life/pixels";

const LOOP = 432;
const ease = (k: number, a: number, b: number) => swing(span(k, a, b));
const within = (k: number, spans: [number, number][]) => spans.some(([a, b]) => k >= a && k < b);
/** A value through [frame, value] points, easing from each to the next. */
const path = (k: number, points: [number, number][]) => {
  let v = points[0][1];
  for (let i = 1; i < points.length; i++) if (k > points[i - 1][0]) v += (points[i][1] - v) * ease(k, points[i - 1][0], points[i][0]);
  return v;
};

// Places are the building's own: x from the middle of its front, y from its front (less than 0 is nearer us). A column C
// and a row R of its pictures are x = (C - 140) / 10 and, at y = 0, 108 - R rows up.

/** The activity's middle: seat 0 is at building.json's `at`. */
const MID = { x: -3, y: -1 };
const HOME = [{ x: -3.9, y: -.8 }, { x: -2.1, y: -1.2 }];

/** Every colour of the pictures below, by its letter. */
const INKS = {A: "#e3b347", B: "#c39d63", C: "#a57c5f", D: "#f9cc69", E: "#eeada4", F: "#8b5846", G: "#4c3d48", H: "#724f40", I: "#10142b", J: "#926e83", K: "#faf3e0", L: "#e9dabc", M: "#5e448b", N: "#b4abc2", O: "#e16052", P: "#c8c1c8", Q: "#9e3443", R: "#c34a48", S: "#7c2938", T: "#745f99", U: "#130063", V: "#171976", W: "#2f4f98", X: "#6f0f32", Y: "#8b7cac", Z: "#1e3986", a: "#e4bd83", b: "#3d6db5", c: "#5b86c2", d: "#d7ae76", e: "#8d7165", f: "#5e3b32", g: "#3a2532"};
/** Bertie himself: big-bear.png, columns 81 to 94, rows 87 to 106, without the booth behind him. */
const BEAR = [
  "..AAB.....AAC.",
  ".DDDACAAAADDAC",
  ".DDDADDDAADDAC",
  "..AEBDDDDAAEB.",
  "...DDDDDDAAC..",
  "...DDDDDDAAB..",
  "...FDDDDAABG..",
  "...HAIAAAIBG..",
  "...DHAAABBGC..",
  "..BDDJKKLMCCC.",
  ".DDBDLIIINBCCB",
  "DDDBOOPPNQQCBA",
  "HDABOOROOORCAB",
  ".HBBQQSSQQSCCH",
  "..GAAAKNLBBCG.",
  "..DDAKKKLPACC.",
  "..DDDLLLPNDAB.",
  "..DDDB...DDAB.",
  "..HKKH...HKKG.",
  "...JT.....JM..",
];
/** The booth without him, over every pixel big-bear.png covers: columns 80 to 104, rows 86 to 107. Its own dark inside
 *  and cream ledge, and building.png's wall round them. */
const EMPTY = [
  "..UUUUUUUUUUUUU..........",
  "..UUUUUUUUUUUUU..........",
  "..VVVVVVVVVVVUU..........",
  "..VVVVVVVVVVVUUV.........",
  "..VVVVVVVVVVVUUV.........",
  "..VVVVVVVVVVVUU..........",
  "..VVVVVVVVVVVUUV.........",
  "..VVVVVVVVVVVUUV.........",
  "..VVVVVVVVVVVUUV.........",
  "..VVVVVVVVVVVUUV.........",
  "..VVVVVVVVVVVUUV.........",
  "..VVVVVVVVVVVUUV.........",
  ".WVVVVVVVVVVVUUV.........",
  ".WVVVVVVVVVVVUUV.........",
  "..VVVVVVVVVVVUUV.........",
  "VKKKKKKKKKKKKKKK.........",
  "VLLLLLLLLLLLLLLL.........",
  "VPPPPPPPPPPPPPPP.........",
  "WTTTTTTTTTTTTTTT.........",
  "...WWWWWWWWWWWWW.........",
  "....WW...WWWWW.W.........",
  "..................W......",
];
/** The end of the awning (awning.png, columns 95 to 104, rows 87 to 97), which hangs in front of the booth. */
const AWNING = [
  ".BB.......",
  "WOOOOOOKKK",
  "WXOOOOOKKK",
  "WXOOOOOKKK",
  "WXOOOOOKKK",
  "WXOOOOOKKK",
  "WXOOOOOKKK",
  "WXOOOOOKKK",
  "WXXXXXXYYY",
  ".......ZZ.",
  "........Z.",
];
/** The basket of bags (bean-bags.png, columns 81 to 99, rows 107 to 120), in front of whoever is at the booth. */
const BASKET = [
  ".....HHHHHH........",
  "...HHaaaaaaHH......",
  ".HHaaaaaaaaaaHH....",
  "HaXXXXQaabZZVVaH...",
  "HOOOORDFHAcccbWH...",
  "XOOOODDDDAAcccbU...",
  "XOOODDDDDDABcbbU...",
  "HOOODDDDDDABbbWH...",
  "HdRRADDDDABCWZdF...",
  "CadddAAAABCCCdaH...",
  ".CddBBFCCCCdaaH....",
  ".HFCBBBBBBBBefg....",
  "..HHFCCCeeeHgg.....",
  "....HHHHffff.......",
];

// ---- The story ----

/** When he is out of the booth. */
const OUT = 100, BACK = 366;
/** The bump, and the frames of the heap. */
const BUMP = 214, DOWN = 228, UP = 292;

/** Bertie upright, while one carries him: where he is, how far off the ground in pixels, and where the feet under him are. */
function held(k: number): { x: number; y: number; h: number; feet: number } {
  const xs: [number, number][] = [[OUT, -5.2], [122, -5.2], [146, -3.9], [152, -3.9], [176, -4.8], [184, -4.8], [BUMP, -3.2], [220, -3.45], [DOWN, -2.8]];
  const x = path(k, xs);
  // His feet go first and he comes tottering after.
  return { x, y: path(k, [[OUT, -.45], [184, -.5], [BUMP, -1.15]]), h: Math.round(path(k, [[OUT + 4, 4], [118, 6], [218, 6], [222, 9], [DOWN, 4], [DOWN + 4, 6], [DOWN + 8, 5]])), feet: Math.max(-.2, Math.min(.2, (path(k + 6, xs) - x) * 1.2)) };
}
/** Bertie on his side, in the heap and on the way home. */
function flat(k: number): { x: number; y: number; h: number } {
  return {
    x: path(k, [[UP + 14, -2.8], [346, -4.6]]), y: path(k, [[UP + 14, -1.15], [346, -.7]]),
    h: Math.round(path(k, [[UP, 3], [UP + 12, 6]])),
  };
}
const lying = (k: number) => k >= UP && k < 348;
/** Bertie standing again, on his way back in. */
function home(k: number): { x: number; y: number; h: number } {
  return { x: -5.2, y: path(k, [[356, -.45], [BACK, 0]]), h: Math.round(path(k, [[348, 7], [356, 6], [BACK, 1]])) };
}

/** Where Bertie's stand is, and what it shows. */
const bearAt = (k: number) => (lying(k) ? flat(k) : k >= 348 ? home(k) : held(k));
const out = (k: number) => k >= OUT && k < BACK;

const SHOE = "#230820", LEG = "#3a2532", LIGHT = "#faf3e0", GOLD = "#f9cc69", PINK = "#e16052", ROSE = "#eeada4", DUST = "#e9dabc", DUSTIER = "#c8c1c8";

/** A limb of pixels, two across, through the given spots. */
const limb = (from: Spot, to: Spot): Dot[] => line(from, to).flatMap(([c, r]) => [px(c, r, LEG), px(c + 1, r, LEG)]);
const shoe = (c: number, r: number): Dot[] => [...stamp(["oooo", "oooo"], { o: SHOE }, c, r + 1), px(c + 1, r + 1, "#4c3d48")];

/** A shadow with nothing seen that casts it: a ball high up and off the picture, whose shadow falls at (x, 0). */
const shade = (s: Solids, x: number, r: number) => s.ball("black", x - .729 * 8, -.588 * 8, 8, r);

const STAR = [".a.", "aba", ".a."];
const HEART = ["aa.aa", "abaaa", "aaaaa", ".aaa.", "..a.."];

function bear(s: Solids, k: number): Dot[] {
  if (!out(k)) return [];
  const dots: Dot[] = [];
  if (lying(k)) {
    const { h } = flat(k);
    shade(s, -.45, .6); shade(s, .45, .6);
    // Turned on his side, head to the left.
    BEAR.forEach((row, j) => [...row].forEach((q, i) => { if (q !== ".") dots.push(px(j - 10, i + h, INKS[q as keyof typeof INKS])); }));
    return dots;
  }
  if (k >= DOWN && k < UP) {
    // The heap: he sits on the pair of them, and from under him two pairs of feet wave, one out of time with the other.
    const { h } = held(k);
    shade(s, -.6, .6); shade(s, .6, .6);
    const soles: Dot[] = [];
    for (const [side, late] of [[-1, 0], [1, 9]] as const) for (const leg of [0, 1]) {
      const wave = Math.sin(((k + late + leg * 14) / 28) * 2 * Math.PI) * (k < UP - 12 ? 1 : .25);
      // Down from under him, a knee on the ground, and the foot up in the air past his side; each shoe shows its sole.
      const at = (c: number) => (side < 0 ? -c : c - 1);
      const x = leg ? 17 : 11, y = Math.round(leg ? 5 + 2 * wave : 12 + 2.5 * wave);
      dots.push(...limb([at(leg ? 2 : 5), 6], [at(leg ? 12 : 9), 1]), ...limb([at(leg ? 12 : 9), 1], [at(x), y]));
      soles.push(...stamp([".ooo.", "ossso", "ossso", "ooooo", "osso.", ".oo.."].map((row) => (side < 0 ? row : [...row].reverse().join(""))), { o: SHOE, s: "#c39d63" }, at(x) - 2 + (side < 0 ? 1 : 0), y + 4));
    }
    dots.push(...soles);
    BEAR.forEach((row, j) => dots.push(...stamp([row], INKS, -7, h + 19 - j)));
    // A puff of dust where they land.
    const f = (k - DOWN) / 16;
    if (f < 1) for (const side of [-1, 1]) for (const [dx, dy] of [[0, 0], [3, 2], [2, 5]]) {
      const c = side * Math.round(9 + dx + 7 * f), r = Math.round(dy + 4 * f);
      dots.push(...stamp(f < .5 ? [".aa.", "abba", ".aa."] : ["a.", ".b"], { a: DUST, b: DUSTIER }, c - 2, r + 2));
    }
    return dots;
  }
  const at = bearAt(k), { h } = at, carried = k < 348;
  const walking = within(k, [[122, 146], [152, 176], [184, BUMP]]) && carried;
  const step = walking ? Math.floor(k / 6) % 2 : -1;
  const bob = step === 0 ? 1 : 0, up = h + bob, lean = walking ? (step ? 1 : -1) : 0;
  shade(s, 0, .55);
  if (carried) {
    // Only their feet below him.
    const feet = "feet" in at ? (at as ReturnType<typeof held>).feet : 0;
    for (const q of [0, 1]) {
      const c = Math.round(feet * 10) + (q ? 2 : -4) + (walking ? (q ? lean : -lean) : 0), lift = step === q ? 2 : 0;
      dots.push(...limb([q ? 1 : -3, up + 1], [c, lift + 1]), ...shoe(c - (q ? 0 : 1), lift));
    }
  }
  BEAR.forEach((row, j) => dots.push(...stamp([row], INKS, -7 + lean, up + 19 - j)));
  if (carried) {
    // And their arms round him, hands all but meeting on his tummy.
    for (const side of [-1, 1]) {
      const x = (c: number) => (side < 0 ? c : -1 - c) + lean;
      for (const [c, r] of [[-8, 9], [-8, 8], [-8, 7], [-7, 7], [-7, 6], [-6, 6], [-6, 5], [-5, 5], [-4, 5], [-3, 5], [-5, 4], [-4, 4], [-3, 4]]) dots.push(px(x(c), up + r, LEG));
      dots.push(px(x(-2), up + 5, LEG), px(x(-2), up + 4, SHOE), px(x(-3), up + 3, SHOE));
    }
  }
  // Stars where bear meets friend.
  if (k >= BUMP && k < DOWN + 6) for (const [c, r, late] of [[10, 17, 0], [8, 23, 3], [13, 11, 6]]) if (k >= BUMP + late) {
    dots.push(...stamp(STAR, { a: GOLD, b: LIGHT }, c - 1 + Math.floor((k - BUMP - late) / 5), r + 1));
  }
  return dots;
}

/** Legs and arms aside, a resident who is out of sight under or behind him. */
const hidden: Hold = (_s, p) => { p.pose.hop = 100; return []; };

/** The first one's hug: an arm round his middle, and a heart. */
const hug = (k: number, x: number, y: number): Hold => () => {
  const dots: Dot[] = [], c0 = Math.round((-5.2 - x) * 10), r0 = Math.round(-y * C45 * 10) + 1;
  const reach = ease(k, 58, 68), squeeze = within(k, [[72, 80], [86, 92]]) ? 1 : 0;
  // From their side, across his tummy, the hand wrapping round the far side of him.
  const from = c0 + 9, to = Math.round(from - (15 + squeeze) * reach);
  dots.push(...limb([from, r0 + 8], [to, r0 + 6]), ...limb([from, r0 + 7], [to, r0 + 5]), ...stamp([".aa.", "abaa", "aaaa", ".aa."], { a: SHOE, b: "#745f99" }, to - 2, r0 + 8));
  // And the other round behind his head, the hand showing over his far shoulder.
  if (reach > .9) dots.push(...stamp([".aa", "aaa", "aa."], { a: SHOE }, c0 - 7 + squeeze, r0 + 12));
  const f = (k - 68) / 28;
  if (f >= 0 && f < 1) dots.push(...stamp(HEART, { a: PINK, b: ROSE }, c0 + 5 + Math.round(2 * Math.sin(f * 7)), r0 + 20 + Math.round(8 * f)));
  return dots;
};

/** The friend's pat: a hand up to the top of his head, twice. */
const pat = (k: number, x: number, y: number): Hold => () => {
  const c0 = Math.round((-5.2 - x) * 10), r0 = Math.round(-y * C45 * 10) + 1;
  const reach = ease(k, 372, 380) * (1 - ease(k, 398, 404)), tap = within(k, [[382, 386], [391, 395]]) ? 0 : 4;
  if (!reach) return [];
  // Up from their side, over to the crown of his head.
  const sx = -4, sy = 7, hx = Math.round(sx + (c0 + 1 - sx) * reach), hy = Math.round(sy + (r0 + 17 + tap - sy) * reach), ex = c0 + 10, ey = r0 + 15;
  const elbow: Spot = [Math.round(sx + (ex - sx) * reach), Math.round(sy + (ey - sy) * reach)];
  return [...limb([sx, sy], elbow), ...limb(elbow, [hx, hy]), ...stamp([".oo.", "osso", ".oo."], { o: SHOE, s: "#745f99" }, hx - 2, hy + 1)];
};

type Way = [number, number, number][];
const where = (k: number, way: Way) => ({ x: path(k, way.map(([f, x]) => [f, x])), y: path(k, way.map(([f, , y]) => [f, y])) });
const moving = (k: number, way: Way) => way.some(([f, x, y], i) => i > 0 && k >= way[i - 1][0] && k < f && (x !== way[i - 1][1] || y !== way[i - 1][2]));
/** Which way they face for where they are going. */
const facing = (k: number, way: Way): Face => {
  const a = where(k, way), b = where(k + 2, way), dx = b.x - a.x, dy = b.y - a.y;
  return Math.abs(dx) > Math.abs(dy) * .6 ? (dx > 0 ? 1 : 3) : dy > 0 ? 2 : 0;
};
const walk = (k: number, seat: number, way: Way, face: Face): Pose => {
  const at = where(k, way), pose: Pose = { dx: at.x - HOME[seat].x, dy: at.y - HOME[seat].y, face };
  if (moving(k, way)) { pose.step = Math.floor(k / 4) % 4; pose.face = facing(k, way); }
  return pose;
};

/** Both on their feet again, one at each end of him. */
const END = 1.5;

function first(k: number): Pose {
  const { x, y } = HOME[0];
  if (k < OUT) {
    const way: Way = [[0, x, y], [22, x, y], [54, -4.25, -.3], [90, -4.25, -.3], [OUT, -5.2, -.45]];
    const pose = walk(k, 0, way, 3);
    if (k >= 58 && k < 90) {
      // Cheek to cheek, eyes shut, rocking him.
      pose.blink = k >= 66; pose.lean = -.06 - .05 * Math.sin(((k - 62) / 24) * 2 * Math.PI);
      pose.hold = hug(k, -4.25, -.3);
    }
    if (k >= 90) { pose.face = 2; pose.arms = [[-1, .3, .25, .2], [1, .3, .25, .2]]; }
    pose.blink ||= within(k, [[10, 12]]);
    return pose;
  }
  if (k < UP) return { hold: hidden };
  const at = flat(k);
  if (k < 348) {
    const way: Way = [[UP, at.x - END, at.y - .02], [348, at.x - END, at.y - .02]];
    const pose = walk(k, 0, way, 1);
    pose.arms = [[-1, .05, .48, -.1], [1, .05, .48, -.1]];
    // Backwards all the way.
    if (k >= UP + 14 && k < 346) pose.step = Math.floor(k / 5) % 4;
    pose.blink = within(k, [[UP, UP + 8], [322, 324]]);
    return pose;
  }
  // Out of the way while he goes back in, pleased to see him patted, then home.
  const way: Way = [[348, -6, -.7], [358, -6.4, -.6], [398, -6.4, -.6], [424, x, y]];
  const pose = walk(k, 0, way, k < 398 ? 1 : 3);
  if (k < 364) pose.arms = [[-1, .05, .48, .15], [1, .05, .48, .15]];
  if (k >= 424) pose.face = 3;
  pose.blink = within(k, [[380, 396]]);
  return pose;
}

function second(k: number): Pose {
  const { x, y } = HOME[1];
  if (k < DOWN) {
    const pose: Pose = { face: k < 100 ? 3 : 0, blink: within(k, [[40, 42], [108, 110], [160, 162]]) };
    // Calling, and pointing: this way! No, that way! No...
    const point = (side: -1 | 1): void => { pose.arms = [[side, .55, 0, .12]]; pose.lean = side * .07; };
    if (k >= 116 && k < 146) point(-1);
    if (k >= 148 && k < 178) point(1);
    if (k >= 180 && k < 202) { point(-1); pose.hop = k < 196 ? .1 * Math.abs(Math.sin(((k - 180) / 8) * Math.PI)) : 0; }
    // Too late.
    if (k >= 202) { pose.arms = [[-1, .3, .1, .4], [1, .3, .1, .4]]; pose.blink = k >= 208; }
    if (k >= BUMP) { pose.lean = .15 * ease(k, BUMP, BUMP + 5); pose.dx = .25 * ease(k, BUMP, BUMP + 8); }
    return pose;
  }
  if (k < UP) return { hold: hidden };
  const at = flat(k);
  if (k < 348) {
    const way: Way = [[UP, at.x + END, at.y - .02], [348, at.x + END, at.y - .02]];
    const pose = walk(k, 1, way, 3);
    pose.arms = [[-1, .05, .48, -.1], [1, .05, .48, -.1]];
    if (k >= UP + 14 && k < 346) pose.step = Math.floor(k / 5 + 2) % 4;
    pose.blink = within(k, [[UP, UP + 8], [312, 314]]);
    return pose;
  }
  const way: Way = [[348, -3.2, -.7], [356, -3.2, -.7], [370, -4.1, -.35], [406, -4.1, -.35], [424, x, y]];
  const pose = walk(k, 1, way, 3);
  if (k < 356) pose.arms = [[-1, .05, .48, .15], [1, .05, .48, .15]];
  if (k >= 372 && k < 404) pose.hold = pat(k, -4.1, -.35);
  if (k >= 424) pose.face = 0;
  pose.blink = within(k, [[384, 394]]);
  return pose;
}

// ---- The booth ----

/** Pictures of the building's own, placed by their column and row there, on a stand about column `oc`, row `or`. */
const copy = (rows: string[], col: number, row: number, oc: number, or: number) => rows.flatMap((r, j) => stamp([r], INKS, col - oc, or - 1 - row - j));
/** A stand about that column and row of the building's pictures: (2 rows or more back or forth, so that it is sorted
 *  where it is and drawn where the building has it). */
const onto = (col: number, row: number) => ({ x: (col - 140) / 10 - MID.x, y: (108 - row) / 10 / C45 - MID.y });

const empty = (_s: Solids, k: number) => (out(k) ? copy(EMPTY, 80, 86, 88, 94) : []);
const awning = (_s: Solids, k: number) => (out(k) ? copy(AWNING, 95, 87, 100, 98) : []);
const basket = () => copy(BASKET, 81, 107, 90, 116);

export default {
  loop: LOOP,
  when: ["recess", "evening"],
  seats: [{ x: HOME[0].x - MID.x, y: HOME[0].y - MID.y, face: 3 }, { x: HOME[1].x - MID.x, y: HOME[1].y - MID.y, face: 0 }],
  least: 2,
  pose: (seat, k) => (seat ? second(k) : first(k)),
  stand: [
    { ...onto(88, 94), draw: empty },
    // Just in front of the empty booth, and behind him.
    { needs: "awning", ...onto(100, 98), draw: awning },
    { x: (k) => bearAt(k).x - MID.x, y: (k) => bearAt(k).y - MID.y + (lying(k) ? .04 : 0), draw: bear },
    { needs: "bean-bags", ...onto(90, 116), draw: basket },
  ],
} satisfies Act;
