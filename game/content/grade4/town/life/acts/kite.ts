/** A kite of folded notebook paper with a tail of paper bows. It sails slow figures of eight; one leans back against
 *  its pull and lets out line, a slow gust draws them a couple of steps forward, up on tiptoe, and they settle back.
 *  A friend watches, sways after it and points it out.
 *  The hands are at a different height on every kind of resident, so the line is in two parts that meet at one point
 *  (`knot`): the flyer draws from their real hands to it, and the kite's own piece draws from it up to the kite. */
import type { Dot, Solids } from "../../../../../src/life/draw";
import type { Act, Hold, Pose, Thing } from "../../../../../src/life/figure";
import { mod, smooth, span } from "../../../../../src/life/motion";
import { C45, line, px, round, spot, stamp, type Spot } from "../../../../../src/life/pixels";

const LOOP = 96;
const SEATS = [{ x: -2.4, y: 0, face: 0 as const }, { x: 3.7, y: -.3, face: 3 as const }];
const BACK = 2;            // how deep the kite's piece is sorted: behind both of them
const FAR = 6;
const STRING = "#5d4a78";

/** A slow gust: comes, holds a moment, goes. */
const gust = (k: number) => smooth(span(k, 36, 50)) - smooth(span(k, 62, 78));
/** Line let out before the gust, and wound in again at the end. */
const out = (k: number) => smooth(span(k, 10, 34)) - smooth(span(k, 74, 94));
const turn = (k: number) => 2 * Math.PI * k / LOOP;

/** The kite's middle: a figure of eight, carried up and away by the line and the gust. */
function kite(k: number): [x: number, z: number] {
  return [1.35 + .55 * Math.sin(turn(k)) + .25 * out(k) + .35 * gust(k), 4.35 + .28 * Math.sin(2 * turn(k)) + .15 * out(k) + .25 * gust(k)];
}
const spotOf = (k: number): Spot => { const [x, z] = kite(mod(k, LOOP)); return spot([x, 0, z]); };

/** Where the line is tied to the kite. A thing is tied at the same place. */
const bridleOf = (k: number): Spot => { const [c, r] = spotOf(k); return [c - 1, r - 1]; };

// ---- the flyer
/** How far the gust has drawn them forward, on whole pixels. */
const drawn = (k: number) => round(7 * (smooth(span(k, 40, 52)) - smooth(span(k, 68, 82)))) / 10;
/** Rows off the ground: up on tiptoe at the height of the gust. */
const toes = (k: number) => (52 <= k && k < 64 ? (54 <= k && k < 62 ? 2 : 1) : 0);
/** The whole line's curve at frame k, from about where a hand is to the kite's bridle, sagging less as it tugs. */
function course(k: number, bridle: Spot): Spot[] {
  const hand: Spot = [Math.round((SEATS[0].x + drawn(k)) * 10) + 5, 9 + round(toes(k) / 2)];
  return sag(hand, bridle, 7 - 4 * gust(k));
}
/** Where the two parts of the line meet, in the activity's own pixels. */
const knot = (k: number): Spot => course(k, bridleOf(k))[8];

/** A string of pixels sagging from a to b. */
function sag(a: Spot, b: Spot, drop: number): Spot[] {
  const n = 24, at = (i: number): Spot => {
    const t = i / n;
    return [round(a[0] + (b[0] - a[0]) * t), round(a[1] + (b[1] - a[1]) * t - 4 * drop * t * (1 - t))];
  };
  const m = [a];
  for (let i = 0; i < n; i++) for (const q of line(at(i), at(i + 1))) if (q[0] !== m[m.length - 1][0] || q[1] !== m[m.length - 1][1]) m.push(q);
  return m;
}

const lineFrom = (k: number): Hold => (s, _p, hands) => {
  const [reel, hand] = hands, x0 = Math.round((SEATS[0].x + drawn(k)) * 10), lift = toes(k);
  const [hc, hr] = spot(hand), [kc, kr] = knot(k);
  const to: Spot = [kc - x0, kr - lift];   // a hop raises the dots with the figure
  // The reel: a wooden spool wound with red thread, turning while line runs out or in.
  const [x, y, z] = reel;
  s.rod("red", x, y - .14, z, .11, .26);
  for (const q of [-1, 1]) s.rod("lightwood", x + q * .17, y - .14, z, .17, .08);
  const spinning = (10 <= k && k < 34) || (74 <= k && k < 94);
  const m: Dot[] = spinning ? [px(spot(reel)[0] - 1 + Math.floor(k / 2) % 3, spot([x, y - .14, z + .06])[1], "#ffd9c8", y - .35)] : [];
  const front = hand[1] - .2;
  for (const [c, r] of line([hc, hr], to)) m.push(px(c, r, STRING, front));
  s.ball("black", ...hand, .11);
  return m;
};

function flyer(k: number): Pose {
  const g = gust(k), walking = (k: number) => drawn(k) !== drawn(mod(k - 3, LOOP));
  const forth = 40 <= k && k < 56, moving = walking(k) && !toes(k);
  // Leaning away from the pull, further as it tugs; then drawn upright and over toward it.
  const tug = .025 * Math.sin(turn(k) * 4), lean = -.13 - tug + .22 * smooth(span(k, 38, 50)) * (1 - smooth(span(k, 64, 80)));
  return {
    dx: drawn(k), hop: toes(k) / (10 * C45), lean: round(lean * 50) / 50,
    step: moving ? (forth ? [1, 2, 3, 0] : [3, 2, 1, 0])[Math.floor(k / 3) % 4] : undefined,
    arms: [[-1, .12, .18, -.22 + .05 * g], [1, .36, .12, .06 + .2 * g]],
    hold: lineFrom(k), blink: [6, 7, 30, 31, 86, 87].includes(k),
  };
}

// ---- the friend: watches it, then turns to us to point it out
function friend(k: number): Pose {
  const late = turn(k - 7), dx = round(3 * Math.sin(late)) / 10, lean = .08 * Math.sin(late);
  const blink = [22, 23, 70, 71].includes(k);
  const point = (14 <= k && k < 34) || (46 <= k && k < 70);
  if (!point) return { dx, lean, blink, arms: [[-1, .04, -.2, -.33], [1, .04, -.2, -.33]] };
  // The arm goes up in a moment and follows the kite about.
  const from = k < 40 ? 14 : 46, to = k < 40 ? 34 : 70, up = smooth(span(k, from - 2, from + 5)) * (1 - smooth(span(k, to - 7, to + 1)));
  const [x, z] = kite(mod(k - 4, LOOP));
  const happy = 52 <= k && k < 64;
  return {
    dx, lean: -lean * .5 - .03, face: 0, blink,
    hop: happy ? .12 * Math.sin(Math.PI * ((k - 52) % 6) / 6) : 0,
    arms: [[-1, .12 + .1 * up + .03 * x, -.1 * up, -.28 + .68 * up + .05 * (z - 4.4)], [1, .1, .05, happy ? .1 : -.3]],
  };
}

// ---- the kite
const PAPER = "#fdf9ec", SHADE = "#e3dccf", RULE = "#7fb0e6", MARGIN = "#e0645c", EDGE = "#6a548c";
/** Half its width, and how far it reaches above and below its cross, in pixels. */
const WIDE = 7, UP = 7, DOWN = 10;
/** Notebook paper folded down the middle, leaning by `tilt` columns a row. */
function sheet([c0, r0]: Spot, tilt: number): Dot[] {
  const half = (r: number) => Math.round(r >= 0 ? WIDE * (UP - r) / UP : WIDE * (DOWN + r) / DOWN);
  const inside = (c: number, r: number) => r <= UP && r >= -DOWN && Math.abs(c) <= half(r);
  const m: Dot[] = [];
  for (let r = -DOWN; r <= UP; r++) {
    for (let c = -half(r); c <= half(r); c++) {
      const edge = !inside(c - 1, r) || !inside(c + 1, r) || !inside(c, r - 1) || !inside(c, r + 1);
      const colour = edge ? EDGE : c === -2 ? MARGIN : mod(r, 3) === 0 ? RULE : c >= 1 ? SHADE : c === 0 ? "#b9aecb" : PAPER;
      m.push(px(c0 + c + Math.round(r * tilt), r0 + r, colour));
    }
  }
  return m;
}

const BOWS = [["#d9483f", "#ff8f74"], ["#f2bd3a", "#ffe58a"], ["#3f78c9", "#7fb4ee"]];
/** The tail: each bow follows where the kite was a moment before, and flutters a little. */
function tail(k: number, from: Spot): Dot[] {
  const [bc, br] = spotOf(k), m: Dot[] = [];
  let last = from;
  BOWS.forEach(([a, l], i) => {
    const n = i + 1, [c, r] = spotOf(k - 6 * n);
    const at: Spot = [from[0] + 2 * n + round((c - bc) * .8 + 1.4 * Math.sin(turn(k) * 4 - 1.5 * n)), from[1] - 5 * n + round((r - br) * .6)];
    for (const q of sag(last, at, -.6)) m.push(px(q[0], q[1], STRING));
    m.push(...stamp(["l...a", "laaaa", "a...a"], { a, l }, at[0] - 2, at[1] + 1), px(at[0], at[1], EDGE));
    last = at;
  });
  return m;
}

const across = (k: number) => round(kite(k)[0] * 10) / 10;

/** The kite (or an upgrade's own thing), its tail, and the line down to the knot. */
function sky(s: Solids, k: number, thing?: Thing): Dot[] {
  const [c, r] = spotOf(k), [x, z] = kite(k);
  const tilt = .22 * Math.cos(turn(k)) + .08;
  const foot: Spot = thing ? [c, r - 6] : [c - Math.round(DOWN * tilt), r - DOWN];
  // From the knot on, a dot left out now and then, so that it looks thin.
  const hidden = ([a, b]: Spot) => thing !== undefined && a >= c - 4 && b >= r - 5;
  const string = course(k, bridleOf(k)).slice(8).filter((q, i) => i % 4 !== 3 && !hidden(q)).map(([a, b]) => px(a, b, STRING));
  // A thing is drawn nearer us and higher, which looks the same and throws its own shadow out of the picture: the
  // drifting diamond below is its shadow too.
  const own = thing ? thing(s, x, -FAR, z - .6 + FAR, k) ?? [] : sheet([c, r], tilt);
  const m = [...string, ...tail(k, foot), ...own];
  // All of it was placed about the activity's middle: move it to this piece's own.
  const dx = across(k);
  for (const p of s.list) {
    p.lo[0] -= dx; p.hi[0] -= dx; p.lo[1] -= BACK; p.hi[1] -= BACK;
    if (p.kind === "poly") p.planes = p.planes.map(([n, d]) => [n, d - n[0] * dx - n[1] * BACK]); else { p.c[0] -= dx; p.c[1] -= BACK; }
  }
  return m.map(([a, b, h, colour]): Dot => [a - dx, b - BACK, h, colour]);
}

/** The kite's shadow drifting on the grass: cast by a paper diamond high up and out of the picture. */
function shadow(s: Solids, k: number) {
  const H = 12, at = (x: number, y: number, size: number) => s.turned("white", x - .729 * H, y - .588 * H, H, size, size, .05, Math.PI / 4);
  const x = kite(k)[0] - .4, y = -.55 + .25 * Math.sin(2 * turn(k));
  at(x, y, 1.05);
}

export default {
  loop: LOOP,
  when: ["recess"],
  seats: SEATS,
  least: 1,
  pose: (i, k) => (i === 0 ? flyer(k) : friend(k)),
  flat: [shadow],
  stand: [{ x: across, y: BACK, draw: sky }],
} satisfies Act;
