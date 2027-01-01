/** Splashdown at the cocoa baths (buildings/tomixed.1). One sits at the top of the foil slide, wrapped in a towel, peers
 *  down and shakes their head. The next in line taps a foot, looks at the sky, and gives one gentle poke: arms up, down,
 *  and a great slow cocoa splash that rains back. Up comes a cream-topped head, delighted. So the one who poked must go
 *  next, looks down... and gulps. The first comes out of the red door again, taps a foot, lifts a finger: and off the
 *  other one scrambles. */
import type { Dot, Solids } from "../../../../../src/life/draw";
import type { Act, Arm, Face, Hold, Pose } from "../../../../../src/life/figure";
import { span, swing } from "../../../../../src/life/motion";
import { px } from "../../../../../src/life/pixels";

// ---- Pieces of the building, copied exactly, to stand in front. Each row: [y, x of its first pixel, pixels], on the
// building's pictures (280 by 136; the ground under its middle is at 140, 108). A letter is its place in INKS.
// RAIL: foil-balcony.png, the rail, posts and ledge. NEAR: slide-mug.png, the slide's near red edge. RIM: slide-mug.png,
// the mug from the near edge of its cocoa down. DOOR: building.png under foil-balcony.png, about the red door, to fade
// someone in out of it. ----
type Art = [y: number, x: number, pixels: string][];
const LETTERS = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ";
const INKS = ["#7c2938", "#130063", "#4e0632", "#9e3443", "#ac98c4", "#8b7cac", "#b4abc2", "#e6e3e3", "#c8c1c8", "#5e448b", "#e16052", "#faf3e0", "#3e609d", "#5b86c2", "#1e3986", "#3d6db5", "#2f4f98", "#3a2532", "#5e3b32", "#4e2c2f", "#230820", "#4c3d48", "#8b5846", "#8d7165", "#a57c5f", "#0d021e", "#30151b", "#171976", "#745f99"];
const RAIL: Art = [[85, 143, "aaaaaaaaaaaaaaaaaaaaaab"], [86, 143, "cddddddddddddddddddddcb"], [87, 143, "ceeeedeeefdeefeedeeeecb"], [88, 143, "cghigdeiiidggihidghhhcb"], [89, 143, "jjjjjjjjjjjjjjjjjjjjjjb"]];
const NEAR: Art = [[83, 170, "kdk"], [84, 170, "dddkk"], [85, 172, "dddk"], [86, 173, "dddkk"], [87, 174, "ddddk"], [88, 176, "dddkk"], [89, 177, "ddddk"], [90, 179, "dddkkkl"], [91, 180, "ddddddka"], [92, 183, "ddddc"], [93, 187, "d"]];
const RIM: Art = [[100, 189, "l"], [101, 168, "l....................l"], [102, 168, "ll..................ll"], [103, 168, "lll...............lllg"], [104, 168, "hhlll............lllgg"], [105, 168, "hhhlllll.....lllllgggg"], [106, 168, "hhhhhhllllllllliiigggg"], [107, 168, "hhhhhhhhhhiiiiiiiiggg"], [108, 169, "hhhhhhhhhiiiiiiiiggm"], [109, 170, "nhhhhhhhiiiiiiiigo"], [110, 171, "pnhhhhhiiiiiiiq"], [111, 173, "ppppnpppqqqq"], [112, 176, "ppqqq"]];
const DOOR: Art = [[56, 158, "rrrrrsst"], [57, 163, "rru"], [59, 148, "vttttttt...vtrrrtr"], [60, 148, "wxxxxxxv...rxxxxxx"], [61, 148, "wyxxxxxu...ryxxxxy"], [62, 148, "wwyyyyyu...rwyyyyt"], [63, 148, "wwsssstuzzrwwsssst"], [64, 148, "wwssssturrwwwssssu"], [65, 148, "AwsssstttuAwsssruu"], [66, 148, "Awtttttttsxwwwvz"], [67, 148, "AwxxxxxwxxxxxxtzBB"], [68, 148, "AwlllllllllllytzqB"], [69, 148, "AwiiiiiiiiiiittzqB"], [70, 148, "AwiikkkkkkkkittzqB"], [71, 148, "AwiiddddddddittzqB"], [72, 148, "AwiiddddddddittzqB"], [73, 148, "AwiiddddddddittzqB"], [74, 148, "AwiiddddddddittuqB"], [75, 148, "AwiiddddddddittuqB"], [76, 148, "AwiiddddddddittuqB"], [77, 148, "ooCiddddddddCooqqo"], [78, 148, "ppiiddddgaddiooqqo"], [79, 148, "ppiiddddgeaaioqqno"], [80, 148, "gggfaadgeeaaggjiio"], [81, 148, "ggeefggeeeeefieeio"], [82, 148, "feeeefgeeeeiieeeeo"], [83, 148, "eeeeeeeeeeeheeeeeo"]];

const LOOP = 384;
const ease = (k: number, a: number, b: number) => swing(span(k, a, b));
const mix = (a: number, b: number, t: number) => a + (b - a) * t;
const within = (k: number, a: number, b: number) => k >= a && k < b;

/** A path through [frame, x, y] points on the building's picture, easing from each to the next. */
function path(k: number, points: [number, number, number][]): [number, number] {
  let [, x, y] = points[0];
  for (let i = 1; i < points.length; i++) if (k > points[i - 1][0]) {
    const t = ease(k, points[i - 1][0], points[i][0]);
    x = mix(points[i - 1][1], points[i][1], t); y = mix(points[i - 1][2], points[i][2], t);
  }
  return [Math.round(x), Math.round(y)];
}

/** Seat 0 stands at building (1.9, -.35, 3.28): the `at` of its building.json. */
const SEATS = [{ x: 0, y: 0, face: 1 as const }, { x: -1.5, y: 0, face: 1 as const }];
const PIXEL = .1414;
/** A point of the ground line at the balcony's height, as a place from the activity's middle. */
const spot = (X: number, Y: number) => ({ x: (X - 140) / 10 - 1.9, y: (108 - Y) * PIXEL - 2.93 });

/** Where they are, on the building's picture: at home behind the rail, behind the one at the top, and at the top. */
const HOME0: [number, number] = [159, 87], HOME1: [number, number] = [144, 87], WAIT: [number, number] = [156, 83], TOP: [number, number] = [168, 82];
/** The cocoa's surface where they come up. */
const BOB: [number, number] = [174, 104];

/** The poke, the push off, the splash, and coming up. */
const POKE = 156, GO = 162, SPLASH = 196, UP = 224;
/** Seat 0 under again, and out of the red door. */
const DUCK = 270, OUT = 290;

// The slide: feet's line a pixel under the top of its near edge.
const RIDE: [number, number, number][] = [[GO, ...TOP], [GO + 8, 171, 83], [GO + 14, 175, 85], [GO + 19, 180, 88], [GO + 24, 186, 91]];

function where(seat: number, k: number): [number, number] {
  if (seat === 0) {
    if (k < GO) return path(k, [[14, ...HOME0], [34, ...TOP], [GO - 6, ...TOP], [GO - 2, TOP[0] + 1, TOP[1]]]);
    // Slow off the top, then ever quicker, off the lip and into the cocoa.
    if (k < SPLASH) {
      if (k < GO + 24) { const t = span(k, GO, GO + 24); return path(GO + 24 * t * t * (1.7 - .7 * t), RIDE); }
      const t = span(k, GO + 24, SPLASH);
      return [Math.round(mix(186, 180, t)), Math.round(mix(91, 102, t * t) - 16 * t * (1 - t))];
    }
    if (k < OUT) return path(k, [[SPLASH, 180, 102], [UP - 4, ...BOB]]);
    return path(k, [[334, ...WAIT], [356, ...WAIT], [372, ...HOME0]]);
  }
  return path(k, [[18, ...HOME1], [42, ...WAIT], [246, ...WAIT], [266, ...TOP], [346, ...TOP], [352, 166, 82], [376, ...HOME1]]);
}

// ---- What they wear and show, placed by the body as it was drawn, so that it fits every kind. ----

/** The body without its arms and legs: how far it reaches. */
function size(s: Solids) {
  const q = s.list.filter((o) => o.colour !== "#38343f");
  return { half: Math.max(...q.map((o) => o.hi[0])), front: -Math.min(...q.map((o) => o.lo[1])), back: Math.max(...q.map((o) => o.hi[1])), top: Math.max(...q.map((o) => o.hi[2])) };
}

/** A towel wrapped round the middle, up to under the chin. */
function towel(s: Solids, half: number, front: number, back: number, eyes: number) {
  const z = Math.max(.38, eyes - 1.05), h = eyes - .2 - z, round = front > half * .75;
  for (const [mat, from, tall, more] of [["#ee9aa6", 0, 1, 0], ["#faf3e0", .36, .26, .015]] as const) {
    if (round) s.cyl(mat, 0, 0, z + h * from, half + .05 + more, h * tall);
    else s.box(mat, 0, -front - .04 - more, z + h * from, 2 * (half + .05 + more), front + back + .08, h * tall);
  }
}

/** A swirl of cream on the head; `much` 1 to 0 as it goes. */
function cream(s: Solids, x: number, z: number, much: number): Dot[] {
  if (much <= .4) return [];
  s.ball("#faf3e0", x, 0, z, .33 * much, .6);
  s.ball("#faf3e0", x + .05, 0, z + .19 * much, .23 * much, .7);
  s.ball("#faf3e0", x - .02, 0, z + .38 * much, .13 * much, 1.1);
  // A line about it, so that it shows against the white of the slide.
  return ([[-.4, -.05], [-.38, .09], [-.28, .2], [-.18, .3], [-.11, .42], [-.05, .54], [.05, .54], [.11, .42], [.23, .33], [.33, .22], [.4, .09], [.42, -.05]] as const)
    .map(([dx, dz]): Dot => [x + dx * much, 0, z + dz * much, "#745f99"]);
}

/** Where the pieces of their story are drawn on them. */
const dress = (seat: number, k: number): Hold => (s, p, hands) => {
  const { half, front, back, top } = size(s), eyes = p.eyeline ?? top - .5, dots: Dot[] = [];
  const [hx] = p.at(top);
  // Sitting, a short one is propped up until their eyes are clear of the slide's red edge.
  if (p.pose.sit) p.pose.hop = (p.pose.hop ?? 0) + Math.max(0, .55 - (eyes - Math.max(front, .45)));
  if (seat === 0 && !(k >= SPLASH && k < OUT)) towel(s, half, front, back, eyes);
  if (seat === 0 && k >= SPLASH && k < 376) dots.push(...cream(s, hx, top + .06, 1 - ease(k, 356, 376)));
  // Shaking the head: little strokes on both sides.
  const shaking = seat === 0 ? within(k, 68, 92) || within(k, 128, 140) : within(k, 312, 330);
  if (shaking) {
    const side = Math.floor(k / 6) % 2 ? 1 : -1;
    for (const dz of [-.14, .14, .28]) for (const out of [.3, .4]) dots.push([hx + side * (half + out - (dz ? .1 : 0)), -front, eyes + dz, "#2b2140"]);
  }
  // A drop of worry, running down beside the brow, and then a gulp: a lump goes down under the face.
  if (seat === 1 && within(k, 286, 344)) {
    const t = ((k - 286) % 30) / 30, x = -half - .15, z = eyes + .35 - .45 * t * t;
    dots.push([x, -front, z + .28, "#b0d3db"], [x, -front, z + .14, "#7bb4e0"], [x - .1, -front, z, "#7bb4e0"], [x, -front, z, "#b0d3db"]);
  }
  if (seat === 1 && within(k, 300, 310)) {
    const z = eyes - .25 - .4 * span(k, 300, 310);
    for (const dx of [.1, .2]) dots.push([dx, -front - .05, z, "#2b2140"], [dx, -front - .05, z - .14, "#2b2140"]);
  }
  // Waiting: a foot that taps, the toe up and down with a tick each time it lands.
  const tapping = seat === 1 ? within(k, 52, 96) || within(k, 128, 144) : within(k, 306, 328);
  if (tapping) {
    const up = Math.floor(k / 6) % 2 === 0, x = half + .02;
    s.ball("black", x + .12, -.2, up ? .46 : .12, .15, .8);
    s.ball("black", x - .02, -.2, up ? .3 : .12, .1);
    if (!up && k % 6 < 4) for (const [dx, dz] of [[.42, .12], [.52, .26], [.45, -.06], [.57, -.06]]) dots.push([x + dx, -.2, dz, "#2b2140"]);
  }
  // Looking at the sky, whistling: eyes rolled up, and a note drifting off.
  if (seat === 1 && within(k, 100, 126)) {
    const t = span(k, 102, 126), x = -half - .1 - .2 * t, z = eyes + .25 + .9 * t;
    for (const e of [-.17, .17]) dots.push([e, -front, eyes + .28, "#2b2140"]);
    for (const [dx, dz] of [[0, 0], [-.1, 0], [0, .14], [0, .28], [0, .42], [.1, .42], [.1, .28]]) dots.push([x + dx, -front, z + dz, "#461c7a"]);
  }
  // The finger.
  const finger = seat === 1 ? within(k, 142, 174) : within(k, 332, 352);
  if (finger && hands[0]) {
    const [x, y, z] = hands[0];
    for (const d of [.1, .2, .3]) dots.push([x + d, y, z, "#38343f"]);
    s.ball("black", x, y, z, .12);
  }
  // In the cocoa: lowered until the eyes are just over it, or all under.
  const under = seat === 0 && k >= SPLASH && k < OUT;
  if (under) {
    const out = ease(k, UP - 8, UP + 6) * (1 - ease(k, DUCK, DUCK + 12));
    const bob = .06 * Math.sin((k - UP) / 4) + .25 * Math.max(0, Math.sin(Math.PI * span(k, UP + 2, UP + 16)));
    const deep = mix(top + .9, Math.max(0, eyes - front - .5 - bob), out);
    p.pose.hop = -Math.max(0, deep - PIXEL);
  }
  return dots;
};

const arms = (out: number, up: number, forward = 0): Arm[] => [[-1, out, forward, up], [1, out, forward, up]];
const DOWN = arms(.05, -.32);
const walk = (k: number) => Math.floor(k / 3) % 4;

function pose(seat: number, k: number): Pose {
  const [X, Y] = where(seat, k), at = spot(X, Y - 1), me = SEATS[seat];
  // A pixel of `sunk`, given back in dy, takes away the shadow, which would hang in the air off the balcony.
  const p: Pose = { dx: at.x - me.x, dy: at.y - me.y, sunk: PIXEL, face: 1, arms: DOWN, hold: dress(seat, k) };
  const blink = (...at: number[]) => at.some((a) => k === a || k === a + 1);
  return seat === 0 ? { ...p, ...first(k), blink: first(k).blink || blink(8, 120, 250, 378) } : { ...p, ...second(k), blink: second(k).blink || blink(30, 90, 190, 370) };
}

/** Peering over the edge: a pixel forward, and back. */
const peer = (k: number, a: number, b: number) => (within(k, a, b) ? .1 : 0);

function first(k: number): Pose {
  const nudge = (d: number, p: Pose) => ({ ...p, dx: spot(...where(0, k)).x - SEATS[0].x + d });
  if (k < 14) return {};
  if (k < 34) return { step: walk(k) };
  if (k < 40) return {};
  if (k < 68) {
    // Sits, leans out to look... and draws back, hands gripping.
    const out = peer(k, 46, 60);
    return nudge(out - (within(k, 60, 68) ? .1 : 0), { sit: true, arms: within(k, 60, 68) ? arms(.3, -.1, -.1) : arms(.2, -.28) });
  }
  if (k < 92) return { sit: true, face: 0, lean: .12 * Math.sin((k - 68) * Math.PI / 6), arms: arms(.34, .02) };
  if (k < 128) return nudge(peer(k, 100, 116), { sit: true, arms: arms(.2, -.28) });
  if (k < 140) return { sit: true, face: 0, lean: .1 * Math.sin((k - 128) * Math.PI / 6), arms: arms(.34, .02) };
  if (k < POKE) return nudge(peer(k, 142, POKE), { sit: true, arms: arms(.2, -.28) });
  // The shriek, and away.
  if (k < GO) return { sit: true, face: 0, hop: .15, arms: arms(.34, .3) };
  if (k < SPLASH) return { sit: true, face: 0, arms: arms(.3, .46) };
  if (k < OUT) {
    const glad = within(k, UP + 20, DUCK - 4);
    return { face: 0, arms: glad ? arms(.3, .42) : [], lean: glad ? .06 * Math.sin((k - UP) / 3) : 0, blink: within(k, UP, UP + 8) || within(k, UP + 24, UP + 34) };
  }
  // Out of the door and waiting their turn, very pleased.
  if (k < 332) return { face: k < 298 ? 0 : 1, arms: arms(.1, -.2, -.1) };
  if (k < 352) return { arms: [[-1, 0, mix(0, .55, ease(k, 332, 344)), mix(-.3, .02, ease(k, 332, 340))], [1, .05, 0, -.32]] };
  if (k < 356) return {};
  if (k < 372) return { face: 3, step: walk(k) };
  return { face: k < 374 ? 0 : 1 };
}

function second(k: number): Pose {
  if (k < 18) return {};
  if (k < 42) return { step: walk(k) };
  if (k < 100) return {};
  if (k < 126) return { face: 0, lean: -.05, arms: arms(.08, -.3, -.15) };
  if (k < 142) return {};
  if (k < 174) {
    // One finger, slowly out; a gentle poke; and quickly back, innocent.
    const f = k < POKE ? mix(.1, .42, ease(k, 142, 150)) + .16 * ease(k, POKE - 3, POKE) : mix(.58, 0, ease(k, POKE + 6, POKE + 16));
    return { arms: [[-1, 0, f, mix(-.3, 0, ease(k, 142, 148)) - .3 * ease(k, POKE + 8, 172)], [1, .05, 0, -.32]] };
  }
  // Watches, ducks from the drops, and cheers.
  if (k < SPLASH + 6) return { arms: arms(.2, -.2) };
  if (k < UP) return { face: k < SPLASH + 18 ? 0 : 1, arms: arms(.2, .3, .15), blink: within(k, SPLASH + 8, SPLASH + 16) };
  if (k < 246) return { face: 1, arms: within(k, UP + 4, 244) ? arms(.3, .4) : DOWN, hop: within(k, UP + 6, UP + 12) ? .14 : 0 };
  if (k < 266) return { step: walk(k) };
  if (k < 272) return {};
  if (k < 312) {
    // Sits, leans out... a long look; draws back and gulps.
    const back = k >= 296;
    return { sit: true, dx: spot(...where(1, k)).x - SEATS[1].x + (back ? -.1 : peer(k, 278, 296)), arms: back ? arms(.3, -.1, -.1) : arms(.2, -.28), hop: within(k, 304, 308) ? -PIXEL : 0, blink: within(k, 302, 308) };
  }
  if (k < 330) return { sit: true, face: 0, lean: .12 * Math.sin((k - 312) * Math.PI / 6), arms: arms(.34, .02) };
  if (k < 340) return { sit: true, arms: arms(.2, -.28) };
  if (k < 346) return { sit: true, face: 3, arms: arms(.34, .3), hop: .15 };
  if (k < 376) return { face: 3, step: Math.floor(k / 2) % 4, arms: arms(.2, -.2) };
  return { face: k < 379 ? 0 : 1 };
}

// ---- The building's pieces, the splash, and the door. ----

/** A thing that draws on the building's pixels, standing with its (0, 0) at (X0, Y0) of the building's picture. */
function on(X0: number, Y0: number, draw: (px1: (x: number, y: number, c: string) => Dot, k: number) => Dot[]) {
  return { ...spot(X0, Y0), draw: (_s: Solids, k: number) => draw((x, y, c) => px(x - X0, Y0 - 1 - y, c), k) };
}
const art = (px1: (x: number, y: number, c: string) => Dot, a: Art, keep: (x: number, y: number) => boolean = () => true): Dot[] =>
  a.flatMap(([y, x, row]) => [...row].flatMap((q, i) => (q === "." || !keep(x + i, y) ? [] : [px1(x + i, y, INKS[LETTERS.indexOf(q)])])));

const DEEP = "#5e3b32", COCOA = "#8b5846", PALE = "#c39d63", FOAM = "#faf3e0";
/** Blobs of the splash: [frame after it, x to the side, height reached, frames in the air, size]. */
const BLOBS: [number, number, number, number, number][] = [
  [0, -19, 18, 34, 2], [0, 17, 20, 36, 2], [1, -13, 30, 42, 3], [1, 12, 33, 44, 3], [0, -4, 42, 48, 3], [2, 5, 39, 46, 3],
  [3, -24, 9, 30, 2], [2, 22, 11, 32, 2], [4, -8, 18, 38, 2], [5, 9, 20, 40, 2], [6, -16, 24, 40, 1], [7, 3, 28, 42, 2],
  [9, -1, 33, 40, 1], [11, -21, 27, 34, 1], [10, 19, 29, 36, 1],
];
/** A round drop, pale on its sunny side and dark on the other, so that it shows against anything. */
function blob(px1: (x: number, y: number, c: string) => Dot, x: number, y: number, r: number): Dot[] {
  const m: Dot[] = [], R = r + .3;
  for (let j = -r; j <= r; j++) for (let i = -r; i <= r; i++) if (i * i + j * j <= R * R) {
    const rim = (Math.abs(i) + 1) ** 2 + j * j > R * R || i * i + (Math.abs(j) + 1) ** 2 > R * R;
    m.push(px1(x + i, y + j, rim && i + j >= 0 ? DEEP : i + j < -r * .6 ? PALE : COCOA));
  }
  return m;
}
function ring(px1: (x: number, y: number, c: string) => Dot, x: number, y: number, rx: number, c: string): Dot[] {
  const m: Dot[] = [], n = rx * 5;
  for (let i = 0; i < n; i++) {
    const X = Math.round(x + rx * Math.cos((i / n) * 2 * Math.PI)), Y = Math.round(y + rx * .45 * Math.sin((i / n) * 2 * Math.PI));
    // Only on the cocoa.
    if ((X - 178.7) ** 2 / 100 + (Y - 97.5) ** 2 / 56 < 1) m.push(px1(X, Y, c));
  }
  return m;
}

const splash = on(180, 108, (px1, k) => {
  const m: Dot[] = [];
  const t = k - SPLASH;
  if (t >= 0 && t < 64) {
    // The crown: a wall of cocoa that heaves up, in points, and settles slowly.
    const up = t < 12 ? Math.sin((Math.PI / 2) * (t + 2) / 14) : 1 - ease(t, 16, 34);
    for (let i = -11; i <= 11; i++) {
      const tall = Math.round(up * [22, 19, 13, 9, 13, 17, 13, 8, 10, 13, 8, 5][Math.abs(i)]);
      if (tall > 0) for (let j = 0; j <= tall; j++) m.push(px1(178 + i + Math.round(i * j / 30), 103 - j - Math.round(Math.sqrt(Math.max(0, 1 - (i / 12) ** 2)) * 1), j === tall ? PALE : Math.abs(i) === 11 || i % 4 === 3 ? DEEP : COCOA));
    }
    for (const [from, x, high, long, r] of BLOBS) {
      const u = (t - from) / long;
      if (u > 0 && u < 1) m.push(...blob(px1, Math.round(178 + x * (.25 + .75 * u)), Math.round(101 - high * 4 * u * (1 - u)), r));
    }
    if (t > 14) m.push(...ring(px1, 177, 101, Math.min(11, 4 + Math.floor((t - 14) / 5)), PALE));
  }
  // Ripples about whoever is in there.
  if (k >= UP && k < DUCK + 14) {
    m.push(...ring(px1, BOB[0], BOB[1], 6, k % 16 < 8 ? PALE : DEEP));
    for (const dx of [-4, -3, 3, 4]) m.push(px1(BOB[0] + dx, BOB[1], PALE));
  }
  if (k >= DUCK + 8 && k < DUCK + 30) m.push(...ring(px1, BOB[0], BOB[1], 3 + Math.floor((k - DUCK - 8) / 4), PALE));
  return m;
});

/** Out of the red door: pieces of it lie over whoever it is, fewer and fewer. */
const ORDER = [0, 8, 2, 10, 12, 4, 14, 6, 3, 11, 1, 9, 15, 7, 13, 5];
const door = on(156, 84, (px1, k) => {
  if (k < OUT || k >= OUT + 16) return [];
  const gone = k - OUT;
  return art(px1, DOOR, (x, y) => ORDER[(y % 4) * 4 + (x % 4)] >= gone);
});

export default {
  loop: LOOP,
  when: ["recess", "clubs"],
  seats: SEATS,
  least: 2,
  pose,
  stand: [
    // Just in front of whoever comes out of it.
    { ...door, y: spot(...WAIT).y - .05 },
    splash,
    on(140, 88, (px1) => art(px1, RAIL)),
    // Not while someone is in the cocoa, in front of the slide.
    on(180, 92, (px1, k) => (within(k, SPLASH - 2, 266) ? [] : art(px1, NEAR))),
    on(180, 109, (px1) => art(px1, RIM)),
  ],
} satisfies Act;
