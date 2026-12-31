/** King Eleven's tale, told on the lawn under the four tubes. The teller points up at a tube, its cork hops and its
 *  leftover glows, and they act that knight out, each one grumpier: Sir Two's great chop, Sir Three's stamping, Sir Five's
 *  wild sword, Sir Seven's whole tantrum, steam and all. The friend listening shrinks further each time, until they are a
 *  little heap behind their own hands. "No, no, it ends well!" A hand on the heart, a promise; the friend pops up, both
 *  cheer, and both bow to the flask, which twinkles back. */
import type { Dot, Solids } from "../../../../../src/life/draw";
import type { Act, Arm, Body, Face, Hold, Pose } from "../../../../../src/life/figure";
import { mod, smooth, span, swing } from "../../../../../src/life/motion";
import { C45, px } from "../../../../../src/life/pixels";

const LOOP = 432;
const ease = (k: number, a: number, b: number) => smooth(span(k, a, b));
const mix = (a: number, b: number, t: number) => a + (b - a) * t;
const within = (k: number, a: number, b: number) => k >= a && k < b;
/** There and back: 0 at a and at b, 1 between, easing over `edge` frames. */
const held = (k: number, a: number, b: number, edge = 8) => ease(k, a, a + edge) - ease(k, b - edge, b);

/** When each knight's turn starts: the teller points, then acts. */
const TURN = [36, 96, 156, 216];
/** Where each turn's pointing ends and the acting starts, and where the last one is over. */
const ACT = 28, END = 288;

// ---- the building's own pixels (building.png and gold-corks.png), by column and row of those pictures
/** The building's middle and ground there, and building.json's `at`, [-2.9, -0.5, 0], where seat 0 stands. */
const MID = 140, GROUND = 108, SEAT = { x: -2.9, y: -.5 };
/** The overlays are anchored this many pixels up, so that the tube tops are within their picture. */
const UP = 28;
/** The left column of each cork's rows below. */
const LEFT = [102, 112, 160, 170];
/** The corks of 2, 3, 5 and 7: their top row is 37, the golden ones' 35. */
const CORK = [
  ["..aaaa..", ".abbbba.", ".cbbbbc.", ".dccccf.", ".dddeef.", "..ddeef.", "...de..."],
  ["..aaaa..", ".abbbba.", ".cbbbbc.", ".dccccf.", ".dddeff.", ".dddef..", "...de..."],
  ["..aaaa..", ".abbbba.", ".cbbbbc.", ".dccccf.", ".dddeef.", "..ddeef.", "...de..."],
  ["..aaaa..", ".abbbba.", ".cbbbbc.", ".dccccf.", ".dddeef.", "..dddee.", "...de..."],
];
const CORK_INK: Record<string, string> = { a: "#4e2c2f", b: "#8d7165", c: "#a57c5f", d: "#724f40", e: "#5e3b32", f: "#3a2532" };
const G1 = ["...aab..", ".bdcccb.", ".accccb.", ".acccefg", ".bcceefb", ".ceeefhd", ".fcc.cdd", ".fffhhdd", "..ffhh.."];
const G2 = ["..aaa...", ".acccbb.", ".dccceb.", "acccceb.", "acccefi.", "ffeefhf.", "ffc.ccd.", "ffffhhd.", "..ffhh.."];
const GOLD = [G1, G2, G1, G2];
const GOLD_INK: Record<string, string> = { a: "#8b5846", b: "#724f40", c: "#f9cc69", d: "#8d7165", e: "#e3b347", f: "#c39d63", g: "#5e3b32", h: "#a57c5f", i: "#4c3d48" };
/** The front of each tube's red leftover: first and last column, first and last row. */
const RED = [[103, 109, 60, 61], [112, 119, 60, 63], [161, 167, 60, 61], [170, 177, 60, 67]];
/** The colours of that red, from its left to its right edge, and each one brighter and brighter still. */
const SHADES = [["#c34a48", "#e16052", "#eeada4"], ["#9e3443", "#c34a48", "#e16052"], ["#7c2938", "#9e3443", "#c34a48"]];

/** A pixel of the building, in an overlay anchored at column `from`. */
const on = (from: number, x: number, y: number, c: string): Dot => px(x - from, GROUND - UP - y - 1, c);

/** The frame within a knight's turn, if it is that knight's. */
const told = (i: number, k: number) => (within(k, TURN[i], i < 3 ? TURN[i + 1] : END) ? k - TURN[i] : -1);
/** How many pixels a told cork is up: two hops, the first the higher. */
function cork(i: number, k: number): number {
  const t = told(i, k);
  if (t < 8 || t >= 28) return 0;
  return t < 20 ? Math.round(3 * Math.sin(Math.PI * (t - 8) / 12)) : Math.round(2 * Math.sin(Math.PI * (t - 20) / 8));
}

/** The corks of one pair of tubes, hopping, drawn only while they are off their places. */
const corks = (pair: number[], from: number, art: string[][], inks: Record<string, string>, top: number) => (_s: Solids, k: number): Dot[] => pair.flatMap((i): Dot[] => {
  const by = cork(i, k), dots: Dot[] = [];
  if (!by) return dots;
  const rows = art[i];
  // What it leaves bare shows the tube's white rim.
  rows.forEach((row, j) => [...row].forEach((c, n) => { if (c !== "." && (rows[j + by]?.[n] ?? ".") === ".") dots.push(on(from, LEFT[i] + n, top + j, (rows[j - 1]?.[n] ?? ".") === "." || (rows[j - 1 + by]?.[n] ?? ".") !== "." ? "#c8c1c8" : "#faf3e0")); }));
  rows.forEach((row, j) => [...row].forEach((c, n) => { if (c !== ".") dots.push(on(from, LEFT[i] + n, top + j - by, inks[c])); }));
  return dots;
});

/** The told tube's soft glow: its leftover brightens, and a little light stands round its cork. */
const glows = (pair: number[], from: number) => (_s: Solids, k: number): Dot[] => pair.flatMap((i): Dot[] => {
  const t = told(i, k), dots: Dot[] = [];
  if (t < 4 || t >= 52) return dots;
  const bright = t < 9 || t >= 46 ? 1 : mod(Math.floor((t - 9) / 9), 2) ? 1 : 2, [a, b, top, bottom] = RED[i];
  for (let x = a; x <= b; x++) for (let y = top; y <= bottom; y++) {
    // 3 and 7 stand in front of the pair's other tube and keep their own dark edge; the slant of the foot is the drawing's.
    const at = (x - a) / (b - a), shade = at < .42 ? 0 : at < .8 ? 1 : 2;
    const cut = y - top > 1 && i === 1 && y === 63 ? x < a + 2 || x > b - 2 : i === 3 && y >= 66 && x < a + 66 - y + (y === 67 ? 2 : 0);
    if (!cut && !(i === 3 && y === 67 && x > b - 2)) dots.push(on(from, x, y, SHADES[shade][bright]));
  }
  const mid = LEFT[i] + 4, lift = cork(i, k), far = bright === 2 ? 1 : 0;
  const rays: [number, number][] = [[-1, 33 - lift - far], [0, 33 - lift - far], [-1, 32 - lift - far], [0, 32 - lift - far],
    [-5 - far, 35 - far], [-4 - far, 36 - far], [4 + far, 35 - far], [3 + far, 36 - far], [-6 - far, 40], [-5 - far, 40], [4 + far, 40], [5 + far, 40]];
  for (const [dx, y] of rays) dots.push(on(from, mid + dx, y, bright === 2 ? "#ffeea2" : "#f9cc69"));
  return dots;
});

/** The flask's answer to the bow: little stars come and go about its crown. */
function twinkle(_s: Solids, k: number): Dot[] {
  return ([[123, 41, 378], [157, 36, 388], [121, 30, 398], [159, 46, 406]] as const).flatMap(([x, y, at]): Dot[] => {
    const t = k - at;
    if (t < 0 || t >= 18) return [];
    const r = t < 4 || t >= 14 ? 1 : 2, dots = [on(MID, x, y, "#faf3e0")];
    for (let d = 1; d <= r; d++) for (const [a, b] of [[d, 0], [-d, 0], [0, d], [0, -d]]) dots.push(on(MID, x + a, y + b, d === 2 ? "#e3b347" : "#f9cc69"));
    return dots;
  });
}

// ---- the people
const DOWN: Arm = [-1, .12, 0, -.32], DOWN2: Arm = [1, .12, 0, -.32];
/** An arm from a to b. */
const move = (a: Arm, b: Arm, t: number): Arm => [b[0], mix(a[1], b[1], t), mix(a[2], b[2], t), mix(a[3], b[3], t)];
/** An arm held out to the side and up at an angle. */
const up = (side: -1 | 1, deg: number, long = .54): Arm => [side, long * Math.cos(deg * Math.PI / 180), 0, long * Math.sin(deg * Math.PI / 180)];
/** The pointing arm for 2, 3, 5 and 7: up to the left, nearly overhead, and lower and lower to the right. */
const AT = [up(-1, 58), up(1, 82), up(1, 48), up(1, 22)];

/** The top of the head, over whatever kind it is. */
const crownOf = (s: Solids) => Math.max(...s.list.filter((q) => q.hi[0] - q.lo[0] > .155).map((q) => q.hi[2]));
/** A dot a pixel right of the figure's middle and r pixels above height z. */
const dot = (c: number, r: number, z: number, colour: string): Dot => [c / 10, -.6, z + .6 + r / (10 * C45), colour];

const PUFF = [".ww.", "wwww", ".ww."], SMALL = ["ww", "ww"];
/** Grumpy marks: dust where a foot or a fist comes down. */
const dust = (age: number): Dot[] => (age < 0 || age >= 7 ? [] : [-1, 1].flatMap((q) => [[5, 0], [6, 0], [5, 1], [7, 2]].slice(0, age < 4 ? 4 : 2).map(([c, r]): Dot => {
  const x = q * (c + age / 2);
  return [(x + (q < 0 ? 0 : -1)) / 10, -.5, (r + age / 3) / (10 * C45) + .5 + .02, age < 4 ? "#c39d63" : "#d7ae76"];
})));

/** What goes with the teller's voice: dust, a sword's swoosh, steam from the ears, and the heart of a promise. */
function marks(k: number): Hold {
  return (s: Solids, p: Body) => {
    const dots: Dot[] = [], top = crownOf(s), eye = p.eyeline ?? top - .5;
    // Sir Two's chop lands; Sir Three stamps.
    for (const at of [74, 87, 128, 138, 148, 250, 268]) dots.push(...dust(k - at));
    // Sir Seven fumes: steam puffs off both sides of the head.
    if (within(k, 246, 288)) for (const q of [-1, 1]) for (const lag of [0, 9]) {
      const t = mod(k - 246 - lag, 18), rows = t < 6 ? SMALL : PUFF;
      if (k - 246 < lag) continue;
      rows.forEach((row, j) => [...row].forEach((c, i) => { if (c === "w" && t < 15) dots.push(dot(q * (6 + Math.floor(t / 3)) + i - 2, Math.floor(t / 2) - j, eye + .25, t < 11 ? "#faf3e0" : "#c8c1c8")); }));
    }
    return dots;
  };
}

/** How far out from the wall someone has stepped to tell or hear it, so that their arms show against the grass. */
const out = (k: number) => ease(k, 2, 22) - ease(k, 414, 430);
const stepping = (k: number) => within(k, 2, 22) || within(k, 414, 430);
function stepped(p: Pose, k: number, by: number): Pose {
  p.dy = -by * out(k);
  if (stepping(k)) Object.assign(p, { face: 0, step: Math.floor(k / 3) % 4, arms: [DOWN, DOWN2] });
  return p;
}

function teller(k: number): Pose {
  const p: Pose = { face: 0, arms: [DOWN, DOWN2], blink: within(k, 14, 16) || within(k, 310, 312) || within(k, 424, 426) };
  const arms = (a: Arm, b: Arm) => { p.arms = [a, b]; };
  const knight = TURN.findIndex((_, i) => told(i, k) >= 0);
  if (k < TURN[0]) {
    // "Now listen..."
    p.face = within(k, 4, 30) ? 1 : 0;
    const t = held(k, 6, 34);
    arms(DOWN, move(DOWN2, [1, .3, .1, .1], t));
    p.lean = .06 * t;
  } else if (knight >= 0 && k - TURN[knight] < ACT) {
    // Up there!
    const t = k - TURN[knight], w = held(t, 0, ACT, 7), arm = AT[knight], rest = arm[0] < 0 ? DOWN : DOWN2, now = move(rest, arm, w);
    arms(arm[0] < 0 ? now : DOWN, arm[0] > 0 ? now : DOWN2);
    p.lean = -.04 * w * (knight < 2 ? 1 : -1);
  } else if (knight === 0) {
    // Sir Two: up goes the sword of a hand, and CHOP. And again.
    const t = k - TURN[0] - ACT, c = mod(t, 13), high = t < 26 ? ease(c, 0, 6) - ease(c, 9, 11) : 0;
    arms(move(DOWN, [-1, .3, .15, -.05], held(t, 0, 32, 4)), move([1, .2, .3, -.3], up(1, 55), high));
    p.lean = -.05 * high;
    p.hop = .2 * high;
  } else if (knight === 1) {
    // Sir Three: fists on hips, stamp, stamp, stamp.
    const t = k - TURN[1] - ACT, c = mod(t + 6, 10);
    arms([-1, .3, 0, -.22], [1, .3, 0, -.22]);
    if (t < 26 && c >= 3 && c < 8) p.step = c < 6 ? 1 : 3;
    else p.lean = t < 26 ? .09 * (mod(Math.floor((t + 6) / 10), 2) ? 1 : -1) : 0;
  } else if (knight === 2) {
    // Sir Five: swish to the left, swash to the right, all the way round.
    const t = k - TURN[2] - ACT, a = Math.sin(t / 16 * 2 * Math.PI), q = held(t, 0, 32, 5);
    p.face = t >= 4 && t < 28 ? (a > 0 ? 1 : 3) : 0;
    if (p.face === 0) arms(move(DOWN, [-1, .2, .3, .1], q), move(DOWN2, [1, .2, .3, .1], q));
    // In profile the arm nearer us does the swinging, high and then low.
    else {
      const swipe: Arm = [p.face === 1 ? 1 : -1, .05, .5 * Math.cos(t * .8), .05 + .4 * Math.sin(t * .8)];
      arms(p.face === 1 ? [-1, .1, 0, -.3] : swipe, p.face === 1 ? swipe : [1, .1, 0, -.3]);
      p.step = Math.floor(t / 4) % 4;
      p.dx = .25 * a * q;
    }
    p.hold = marks(k);
    return p;
  } else if (knight === 3) {
    // Sir Seven: the whole tantrum. Up, BANG, up, BANG, and then arms folded, fuming.
    const t = k - TURN[3] - ACT;
    if (t < 26) {
      const c = t < 18 ? t : t - 18, high = t < 36 ? ease(c, 0, 5) - ease(c, 6, 8) : 0;
      arms(move([-1, .3, .2, -.25], up(-1, 50), high), move([1, .3, .2, -.25], up(1, 50), high));
      p.hop = within(t, 1, 6) ? .45 * Math.sin(Math.PI * span(t, 1, 6)) : within(t, 19, 24) ? .55 * Math.sin(Math.PI * span(t, 19, 24)) : 0;
      p.blink = true;
    } else {
      arms([-1, -.3, .22, -.14], [1, -.3, .22, -.2]);
      p.blink = true;
      p.lean = .05 * Math.sin(t * 1.3) * (1 - ease(t, 40, 44));
    }
  } else if (k < 340) {
    if (k < 298) {
      // Oh! They look. Oh dear.
      const t = held(k, END, 306);
      p.face = 1;
      arms(move(DOWN, [-1, .25, .1, .05], t), move(DOWN2, [1, .25, .1, .05], t));
      p.dx = .3 * ease(k, 290, 298);
    } else if (k < 318) {
      // No, no, no, it ends well!
      const w = .14 * Math.sin((k - 298) / 7 * 2 * Math.PI);
      p.dx = .3;
      arms([-1, .28 + w, .1, .18], [1, .28 - w, .1, .18]);
      p.lean = -w / 3;
    } else {
      // Hand on heart, the other raised: I promise.
      const t = ease(k, 318, 325);
      p.dx = .3;
      arms(move([-1, .28, .1, .18], [-1, -.3, .2, -.05], t), move([1, .28, .1, .18], up(1, 62, .5), t));
      p.blink = within(k, 328, 334);
    }
  } else if (k < 356) {
    p.dx = .3;
    arms([-1, -.3, .2, -.05], up(1, 62, .5));
  } else {
    p.dx = .3 * (1 - ease(k, 414, 428));
    after(p, k, 0);
  }
  p.hold = k < 318 ? marks(k) : promise(k);
  return p;
}

const HEART = [".rr.rr.", "rprrrrr", "rrrrrrr", ".rrrrr.", "..rrr..", "...r..."];
/** A heart goes up from the promise. */
const promise = (k: number): Hold => (s) => {
  const t = k - 322;
  if (t < 0 || t >= 34) return [];
  const top = crownOf(s), c = 5 + Math.round(Math.sin(t / 5)), r = 4 + Math.floor(t / 4), small = t < 4 || t >= 30;
  return (small ? ["r.r", "rrr", ".r."] : HEART).flatMap((row, j) => [...row].flatMap((q, i): Dot[] => (q === "." ? [] : [dot(c + i - 3, r - j, top - .6, q === "p" ? "#eeada4" : "#c34a48")])));
};

/** Both together, from the cheer to the end: two hops with arms up, then two deep bows to the flask behind them. */
function after(p: Pose, k: number, lag: number) {
  const t = k - 356 - lag;
  if (t < 20) {
    const high = held(t, 0, 22, 5);
    p.face = 0;
    p.arms = [move(DOWN, up(-1, 62), high), move(DOWN2, up(1, 62), high)];
    p.hop = t > 0 && t < 18 ? .4 * Math.abs(Math.sin(Math.PI * t / 9)) : 0;
    p.blink = high > .8;
  } else if (k < 418 + lag) {
    const bow = held(k, 382 + lag, 396 + lag, 5) + held(k, 398 + lag, 416 + lag, 6);
    p.face = 2;
    p.arms = [move(DOWN, [-1, .5, 0, -.02], Math.max(held(k, 378 + lag, 418 + lag, 6), 0)), move(DOWN2, [1, .5, 0, -.02], held(k, 378 + lag, 418 + lag, 6))];
    p.sunk = .35 * bow;
  }
}

/** How small the listener has made themselves. */
function shrunk(k: number): number {
  const by = .07 * ease(k, 70, 80) + .08 * ease(k, 122, 134) + .09 * ease(k, 182, 194) + .12 * ease(k, 240, 256) + .04 * ease(k, 266, 274);
  return by * (1 - ease(k, 336, 342));
}

function listener(k: number): Pose {
  const sunk = shrunk(k), p: Pose = { face: 0, arms: [DOWN, DOWN2], blink: within(k, 52, 54) || within(k, 112, 114) || within(k, 328, 330) };
  if (k < 340) {
    // All ears: turned to the teller, and up to each tube; then leaning further and further off.
    if (k >= 4 && k < TURN[0] + 6) p.face = 3;
    else if (TURN.some((at) => within(k, at + 10, at + 26)) && k < 180) p.face = 2;
    else if (within(k, 298, 340)) p.face = 3;
    p.lean = .03 * ease(k, 72, 82) + .04 * ease(k, 132, 144) + .05 * ease(k, 190, 204) - .12 * ease(k, 320, 340);
    // Hands come up: to the chin, then over the face.
    const chin = ease(k, 124, 136), hide = ease(k, 240, 254), out = ease(k, 318, 336);
    p.arms = [-1, 1].map((q): Arm => move(move(move(q < 0 ? DOWN : DOWN2, [q as -1 | 1, -.22, .22, .08], chin), [q as -1 | 1, -.24, .2, .32], hide), q < 0 ? DOWN : DOWN2, out));
    p.sunk = sunk;
    // The shivers.
    if (within(k, 204, 216) || within(k, 254, 298)) p.dx = mod(Math.floor(k / 2), 2) ? .1 : 0;
    if (within(k, 260, 300)) p.blink = true;
    // Sweat.
    if (within(k, 188, 316)) p.hold = (s, q) => {
      const eye = q.eyeline ?? crownOf(s) - .5, t = mod(k - 188, 20);
      return t < 15 ? [[0, 1], [0, 0], [-1, -1], [0, -1], [1, -1], [0, -2]].map(([c, r]): Dot => dot(6 + c, r - Math.floor(t / 4), eye - .45, r === -1 && c === -1 ? "#faf3e0" : "#5596c4")) : [];
    };
  } else if (k < 356) {
    // Really? Really! Up they pop.
    p.face = 3;
    p.hop = .25 * Math.sin(Math.PI * span(k, 340, 352));
    if (k >= 352) p.face = 0;
  } else after(p, k, 2);
  return p;
}

/** Whoever else comes to hear: they look up at each tube, flinch at the knights, and join the cheer and the bow. */
function company(seat: number, k: number): Pose {
  const home: Face = seat === 2 ? 1 : 3, p: Pose = { face: home, arms: [DOWN, DOWN2], blink: within(mod(k + seat * 37, 96), 0, 2) };
  if (k >= 356) { after(p, k, seat === 2 ? 4 : 5); if (k >= 426) p.face = home; return p; }
  const lag = seat - 1;
  if (TURN.some((at) => within(k, at + 6 + lag, at + 30 + lag))) p.face = 2;
  for (const at of [74, 138, 250]) if (within(k, at + lag * 2, at + 10 + lag * 2)) { p.hop = .2 * Math.sin(Math.PI * span(k, at + lag * 2, at + 10 + lag * 2)); p.face = 0; }
  const fret = swing(span(k, 196, 214)) - swing(span(k, 334, 344));
  p.arms = [move(DOWN, [-1, -.2, .22, .1], fret), move(DOWN2, [1, -.2, .22, .1], fret)];
  p.sunk = shrunk(k) * .4;
  return p;
}

const pose = (seat: number, k: number): Pose => (seat === 0 ? stepped(teller(k), k, 1.1) : seat === 1 ? stepped(listener(k), k, .7) : company(seat, k));

/** An overlay on the building, anchored at column `col`. */
const over = (col: number, draw: (s: Solids, k: number) => Dot[], needs?: string) => ({ needs, x: (col - MID) / 10 - SEAT.x, y: -SEAT.y + UP / (10 * C45), draw });

export default {
  loop: LOOP,
  when: ["lunch", "evening"],
  seats: [{ x: 0, y: 0, face: 0 }, { x: 1.8, y: -.3, face: 0 }, { x: -1.7, y: -.8, face: 1 }, { x: 5.6, y: -.3, face: 3 }],
  least: 2,
  pose,
  stand: [
    over(111, glows([0, 1], 111)), over(169, glows([2, 3], 169)),
    over(111, corks([0, 1], 111, CORK, CORK_INK, 37)), over(169, corks([2, 3], 169, CORK, CORK_INK, 37)),
    over(111, corks([0, 1], 111, GOLD, GOLD_INK, 35), "gold-corks"), over(169, corks([2, 3], 169, GOLD, GOLD_INK, 35), "gold-corks"),
    over(MID, twinkle),
  ],
} satisfies Act;
