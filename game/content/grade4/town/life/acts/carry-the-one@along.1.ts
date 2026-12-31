/** Carry the one, at the Times-Three Nursery (along.1): 243 threes over, worked from the right. One stands under the 3 and
 *  counts three threes on their fingers: nine. A step left, three fours are twelve: ten of them are tied up into a pot,
 *  the carried one, and two stay. The pot is handed to a friend under the 2, who balances it on their head, counts three
 *  twos and is very pleased with six. A polite cough, a point at the pot: oh! Seven. 243 threes over is 729.
 *
 *  All is placed pixel by pixel, in the building's own picture: a column right of its front's middle and a row up from its
 *  ground. A digit is lit by drawing its crate's face over itself; the faces and digits are copied from building.png and
 *  answer.png. Without the answer crates the lit ones appear on the bare wall. */
import type { Dot, Solids } from "../../../../../src/life/draw";
import type { Act, Arm, Body, Pose } from "../../../../../src/life/figure";
import { span, swing } from "../../../../../src/life/motion";
import { C45, px, stamp } from "../../../../../src/life/pixels";

const LOOP = 480;
const mix = (a: number, b: number, t: number) => a + (b - a) * t;
const ease = (k: number, a: number, b: number) => swing(span(k, a, b));
const during = (k: number, a: number, b: number) => k >= a && k < b;
const arc = (k: number, a: number, b: number, h: number) => (during(k, a, b) ? h * Math.sin(Math.PI * span(k, a, b)) : 0);

// --- the story's frames ---

/** The upper 3, 4 and 2 light, and the 9, 2 and 7 below them; all go out at DARK. */
const LIT3 = 30, LIT9 = 100, LIT4 = 146, LIT2 = 226, LIT_2 = 270, LIT7 = 388, DARK = 448;
const NINE = [44, 60, 76], TWELVE = [156, 170, 184], SIX = [280, 292, 304];
const TIE = 202, POT = 218, LIFT = 234, TAKE = 250, WORN = 264, COUGH = 322, OH = 350, OFF = 358, TOSS = 368, ONE = 380;

// --- the digits ---

const A = "..XXXXXX..", L = "..XX......", R = "......XX..";
const TOP2 = [A, A, R, R, A, A, L, L, A], TOP4 = [".XX..XX...", ".XX..XX...", ".XX..XX...", ".XX..XX...", ".XXXXXX...", ".XXXXXX...", ".....XX...", ".....XX...", ".....XX..."], TOP3 = [A, A, R, R, A, A, R, R, A];
const LOW7 = [A, A, R, R, "....XX....", "....XX....", "....XX....", "....XX....", "....XX...."];
const LOW2 = [".XXXXXX...", ".XXXXXX...", ".....XX...", ".....XX...", ".XXXXXX...", ".XXXXXX...", ".XX.......", ".XX.......", ".XXXXXX..."];
const LOW9 = [A, A, "..XX..XX..", "..XX..XX..", A, A, R, R, A];
/** A lit face: its left column, the row of its digit's top, the digit, and when it lights. */
const FACES: [column: number, row: number, digit: string[], from: number][] = [
  [18, 26, TOP3, LIT3], [18, 12, LOW9, LIT9], [5, 26, TOP4, LIT4], [5, 12, LOW2, LIT2], [-9, 26, TOP2, LIT_2], [-9, 12, LOW7, LIT7],
];
function lights(k: number, near: boolean): Dot[] {
  // Only the 9 is nearer us than everyone, as the counter stands right before it; the others are behind, so that no face is hidden.
  return FACES.filter(([, , , from]) => (from === LIT9) === near).flatMap(([c, r, digit, from]) => {
    if (k < from || k >= DARK) return [];
    // A rim of gold, wider as it comes on.
    const wide = k < from + 8 ? 2 : 1, dots: Dot[] = [];
    for (let y = r - 8 - wide; y <= r + wide; y++) for (let x = -wide; x < 10 + wide; x++) {
      const rim = y > r || y < r - 8 || x < 0 || x > 9;
      if (rim && (y === r - 8 - wide || y === r + wide) && (x === -wide || x === 9 + wide)) continue;
      dots.push(px(c + x, y, rim ? "#f4964c" : digit[r - y][x] === "X" ? "#10142b" : "#ffeea2"));
    }
    return dots;
  });
}

// --- flowers and the pot ---

/** A neighbor's roof stands before this building, over the ground left of the middle: the friend keeps to what shows
 *  above and right of it, and the flowers are all to the right, in three rows. */
const ROWS = [-3, -11, -19];
/** Columns: where the friend's middle is, and where the pot is tied up. */
const FRIEND = 2, TIED = 22;
const PINK = "#eeada4", WHITE = "#faf3e0", ORANGE = "#f4964c", RED = "#e16052", SUN = "#f9cc69";
/** A flower, 5 across and 7 high, ringed dark to stand out, its left column at c; a bud while it is coming up. */
const flower = (c: number, r: number, petal: string, age = 9): Dot[] =>
  age < 0 ? [] : age < 4 ? stamp([".k.", "kpk", ".g."], { k: "#4e2c2f", p: petal, g: "#2d514a" }, c + 1, r + 2)
    : stamp([".kkk.", "kpppk", "kpypk", "kpppk", ".kkk.", "..g..", ".gg.."], { k: "#4e2c2f", p: petal, y: petal === SUN ? "#8b5846" : "#f4964c", g: "#2d514a" }, c, r + 6);
/** Ten blossoms, four, three, two and one, in a little pot: 8 across and 12 high, its middle at c. */
const pot = (c: number, r: number): Dot[] => {
  const dots: Dot[] = [], hues = [RED, WHITE, SUN, PINK];
  [4, 3, 2, 1].forEach((n, row) => {
    for (let i = 0; i < n; i++) dots.push(...stamp(["aa", "ab"], { a: hues[(i + row * 2) % 4], b: "#8b5846" }, c - n + 2 * i, r + 5 + 2 * row));
  });
  return [...dots, ...stamp(["hhhhhhhhhh", "kooooooook", ".koooooqk.", "..kqqqqk.."], { h: "#f4964c", o: "#d57c47", q: "#9e3443", k: "#5e3b32" }, c - 5, r + 3)];
};

/** Three rows each time: of three, of four (the last two of them stay) and of two, and the seventh off by itself. */
const column = (j: number) => 27 + 6 * j;
const SEVENTH: [number, number] = [44, ROWS[1]], HUES = [PINK, WHITE, SUN];

function bed(_s: Solids, k: number): Dot[] {
  const dots: Dot[] = lights(k, true);
  const grown = (c: number, r: number, petal: string, from: number, to: number) => {
    if (k >= from && k < to) dots.push(...flower(c, r - (k >= to - 4 ? 1 : 0), petal, k >= to - 4 ? 0 : k - from));
  };
  NINE.forEach((from, g) => [0, 1, 2].forEach((j) => grown(column(j), ROWS[g], HUES[g], from + 2 * j, 120)));
  TWELVE.forEach((from, g) => [0, 1, 2, 3].forEach((j) => {
    const c = column(j), r = ROWS[g];
    // The first ten run together to be tied up; two stay where they are.
    if (g * 4 + j >= 10) grown(c, r, HUES[g], from + 2 * j, 262);
    else if (k < TIE) grown(c, r, HUES[g], from + 2 * j, TIE);
    // Without their rings while they run, so that they don't pile into a dark lump.
    else if (k < POT) {
      const t = ease(k, TIE, POT);
      dots.push(...stamp(["pp", "pp"], { p: HUES[g] }, Math.round(mix(c + 1, TIED - 1, t)), Math.round(mix(r + 4, ROWS[2] + 4 + (j % 2) * 2, t))));
    }
  }));
  SIX.forEach((from, g) => [0, 1].forEach((j) => grown(column(j), ROWS[g], HUES[g], from + 3 * j, DARK)));
  grown(...SEVENTH, RED, ONE, DARK);
  // The pot: tied up, lifted and handed over; and at last down again to be the seventh.
  if (during(k, POT, LIFT)) dots.push(...pot(TIED, ROWS[2] + (k < POT + 8 ? Math.round(arc(k, POT, POT + 8, 3)) : 0)));
  if (during(k, LIFT, TAKE)) {
    const t = ease(k, LIFT, TAKE - 4), u = ease(k, TAKE - 6, TAKE);
    dots.push(...pot(Math.round(mix(mix(TIED, 10, t), FRIEND, u)), Math.round(mix(ROWS[2], HANDS, t))));
  }
  if (during(k, TOSS, ONE)) {
    const t = ease(k, TOSS, ONE);
    dots.push(...pot(Math.round(mix(FRIEND, SEVENTH[0] + 2, t)), Math.round(mix(HANDS, SEVENTH[1], t) + 12 * Math.sin(Math.PI * t))));
  }
  // A sparkle where the pot becomes one.
  if (during(k, ONE, ONE + 8)) {
    const d = 4 + Math.floor((k - ONE) / 3), c = SEVENTH[0] + 2, r = SEVENTH[1] + 3;
    for (const [x, y] of [[-d, 0], [d, 0], [0, d], [-d + 1, d - 1], [d - 1, d - 1]]) dots.push(px(c + x, r + y, "#ffeea2"));
  }
  return dots;
}

// --- the two ---

const HANG: Arm[] = [[-1, .06, 0, -.32], [1, .06, 0, -.32]];
const UP: Arm[] = [[-1, .26, .05, .4], [1, .26, .05, .4]];
const HIPS: Arm[] = [[-1, .26, .02, -.2], [1, .26, .02, -.2]];
/** Where the counter is, from their seat: forward to the front of the terrace, and under the 3 and the 4. The friend
 *  stays in their own seat, up by the 2; their feet are HAND_UP rows under their hands. */
const FRONT = -.4, AT3 = .5, AT4 = -.3;
const BEHIND = -7, HAND_UP = 4, HANDS = BEHIND + HAND_UP;
const walk = (k: number) => Math.floor(k / 4) % 4;
/** The top of the head, in rows above the feet, from the solids that aren't limbs. */
const head = (s: Solids) => Math.round(Math.max(...s.list.filter((p) => p.colour !== "#38343f").map((p) => p.hi[2])) * 10 * C45) - 1;
const cheer = (k: number, late: number): Pose => ({ face: 0, arms: UP, hop: .28 * Math.abs(Math.sin((k - 394 - late) * Math.PI / 14)), blink: during((k - late) % 28, 8, 18) });

/** The one who knows to carry. */
function counter(k: number): Pose {
  const blink = k % 71 < 3;
  if (k < 24) {
    const t = ease(k, 6, 24);
    return { face: k < 6 ? 0 : 1, step: during(k, 6, 24) ? walk(k) : undefined, dx: AT3 * t, dy: FRONT * t, arms: HANG, blink };
  }
  if (k < 124) {
    const under = { dx: AT3, dy: FRONT };
    if (k < 38) return { ...under, face: 0, look: [0, 1], arms: HANG, blink };
    // A finger for each three: the hand bobs up as each comes.
    const tap = NINE.reduce((v, from) => v + arc(k, from - 2, from + 10, 1), 0);
    if (k < LIT9) return { ...under, face: 0, arms: [[-1, .06, 0, -.32], [1, .24, .25, .05 + .3 * tap]], lean: -.04 * tap, blink };
    return { ...under, face: 0, arms: HIPS, hop: arc(k, LIT9, LIT9 + 10, .2), blink: during(k, 108, 118) };
  }
  if (k < 140) return { face: 3, dx: mix(AT3, AT4, ease(k, 124, 140)), dy: FRONT, hop: arc(k, 124, 132, .35) + arc(k, 132, 140, .35), arms: HANG };
  const under = { dx: AT4, dy: FRONT };
  if (k < 396) {
    if (k < 154) return { ...under, face: 0, look: [0, 1], arms: HANG, blink };
    const tap = TWELVE.reduce((v, from) => v + arc(k, from - 2, from + 10, 1), 0);
    if (k < TIE) return { ...under, face: 0, arms: [[-1, .06, 0, -.32], [1, .24, .25, .05 + .3 * tap]], lean: -.04 * tap, blink };
    // Too many for one crate: both hands gather them up.
    if (k < LIT2) return { ...under, face: 0, arms: [[-1, .05, .35, -.2], [1, .05, .35, -.2]], sunk: arc(k, TIE, POT + 6, .2), blink };
    if (k < LIFT) return { ...under, face: 0, arms: HIPS, blink: during(k, 228, 232) };
    if (k < TAKE + 6) return { ...under, face: 3, arms: [[-1, .06, .42, -.1], [1, .06, .42, -.1]], lean: -.08 * ease(k, LIFT, TAKE - 4) };
    if (k < COUGH) return { ...under, face: during(k, 258, 300) ? 3 : 0, arms: HANG, blink };
    if (k < 336) {
      // Ahem.
      const huff = arc(k, COUGH, COUGH + 6, 1) + arc(k, COUGH + 7, COUGH + 13, 1);
      const hold = (_s: Solids, p: Body): Dot[] => {
        if (huff < .5) return [];
        const r = Math.round((p.eyeline ?? 1.2) * 10 * C45) - 4;
        return [[-5, 0], [-7, 1], [-7, -1], [-9, 2], [-9, -2]].map(([x, y]) => px(x, r + y, "#faf3e0"));
      };
      return { ...under, face: 0, arms: [[-1, .06, 0, -.32], [1, -.2, .35, .15]], hop: .1 * huff, blink: huff > .3, hold };
    }
    if (k < ONE) return { ...under, face: 0, look: [-1, 1], arms: [[-1, .45, .1, k < OH + 4 ? .3 + .06 * Math.sin((k - 336) * .8) : .2], [1, .06, 0, -.32]], lean: -.05, blink: during(k, 344, 346) };
    return { ...under, face: 0, look: k < LIT7 ? [-1, 0] : undefined, arms: HANG, blink };
  }
  if (k < 444) return { ...under, ...cheer(k, 0) };
  const t = ease(k, 450, 474);
  return { face: during(k, 450, 474) ? 1 : 0, step: during(k, 450, 474) ? walk(k) : undefined, dx: mix(AT4, 0, t), dy: mix(FRONT, 0, t), arms: HANG, blink };
}

/** What the friend has of the pot, in their hands or on their head, and the mark over their surprise. */
const wear = (k: number) => (s: Solids): Dot[] => {
  if (!during(k, TAKE, TOSS)) return [];
  const top = head(s), t = k < OFF ? ease(k, TAKE + 2, WORN) : 1 - ease(k, OFF, TOSS - 2);
  const dots = pot(0, Math.round(mix(HAND_UP, top, t)));
  if (during(k, OH, OFF + 6)) dots.push(...stamp([".oooo.", "owkkwo", "owkkwo", "owkkwo", "owkkwo", "owwwwo", "owkkwo", ".oooo."], { o: "#4e2c2f", w: "#faf3e0", k: "#c34a48" }, -13, top + 6));
  return dots;
};

/** The one who forgets it. */
function friend(k: number): Pose {
  const blink = (k + 31) % 67 < 3;
  const hold = wear(k);
  if (k < 24) return { face: 0, arms: HANG, blink };
  if (k < TAKE - 14) return { face: k < 120 ? 0 : 1, arms: HANG, hop: arc(k, LIT9 + 4, LIT9 + 14, .15), blink };
  if (k < TAKE + 2) return { face: 1, arms: [[-1, .06, .42, -.1], [1, .06, .42, -.1]], hold, blink };
  // Up it goes, and there it stays.
  if (k < WORN + 4) return { face: 0, arms: k < WORN - 2 ? [[-1, -.04, .2, .42 * ease(k, TAKE + 2, WORN - 2)], [1, -.04, .2, .42 * ease(k, TAKE + 2, WORN - 2)]] : HANG, hold, blink };
  if (k < 312) {
    const tap = SIX.reduce((v, from) => v + arc(k, from - 2, from + 9, 1), 0);
    return { face: 0, look: k < 278 ? [0, 1] : undefined, arms: k < 278 ? HANG : [[-1, .24, .25, .05 + .3 * tap], [1, .06, 0, -.32]], hold, blink };
  }
  // Six! Very pleased, eyes shut, swaying.
  if (k < 340) return { face: 0, arms: HIPS, hold, lean: .05 * Math.sin((k - 312) * Math.PI / 14), blink: during(k, 314, 338) };
  if (k < OH) return { face: 0, look: [1, 0], arms: HIPS, hold, blink: during(k, 340, 343) };
  if (k < OFF) return { face: 0, look: [0, 1], arms: [[-1, .42, .05, .12], [1, .42, .05, .12]], hop: arc(k, OH, OFF, .2), hold };
  if (k < TOSS) return { face: 0, arms: [[-1, -.04, .25, .42 * (1 - ease(k, OFF, TOSS))], [1, -.04, .25, .42 * (1 - ease(k, OFF, TOSS))]], hold };
  if (k < 394) return { face: 0, look: [1, 0], arms: k < ONE ? [[-1, .06, .4, -.08], [1, .3, .3, .05]] : HANG, blink: during(k, 382, 384) };
  if (k < 444) return { ...cheer(k, 7) };
  return { face: 0, arms: HANG, blink };
}

// The stands are at the building's middle (seat 0 is 1.9 right of it and 1.45 before its front): the lit faces on its
// front, behind everyone (but the 9), and the flowers at the terrace's edge, whose point is 14 rows below the front's.
const EDGE = 14;

export default {
  loop: LOOP,
  when: ["morning", "clubs"],
  seats: [{ x: 0, y: 0, face: 0 }, { x: -1.7, y: .45, face: 0 }],
  least: 2,
  pose: (seat: number, k: number) => (seat === 0 ? counter(k) : friend(k)),
  stand: [
    { x: -1.9, y: 1.45, draw: (_s: Solids, k: number) => lights(k, false) },
    { x: -1.9, y: 1.45 - EDGE / (10 * C45), draw: (s: Solids, k: number) => bed(s, k).map(([x, y, z, c]): Dot => [x, y, z + EDGE / (10 * C45), c]) },
  ],
} satisfies Act;
