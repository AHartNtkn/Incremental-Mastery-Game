/** Share out, at the packing house bring.2: three go in by the door, come out on the lift's landing, count to three and
 *  push off down the three golden slides together, a tub apiece. The fourth, who came last, finds no slide left and sits
 *  by the saucer with the one ball that will not go round. The three climb out and send the fourth first: up, one, two,
 *  three, and down the middle slide while they cheer.
 *
 *  Places are (x, up): x in the building's units (building.py), up its height on screen (y + z together). */
import type { Dot, Solids } from "../../../../../src/life/draw";
import type { Act, Arm, Body, Face, Pose } from "../../../../../src/life/figure";
import { span, swing } from "../../../../../src/life/motion";
import { C45, px, stamp } from "../../../../../src/life/pixels";

const LOOP = 576;
const PIXEL = .1414;
const mix = (a: number, b: number, t: number) => a + (b - a) * t;
const ease = (k: number, a: number, b: number) => swing(span(k, a, b));

type At = [x: number, up: number];
/** Seat 0, as building.json has it, and where each stands from it. Seat 3 is the one who comes last. */
const AT: At = [-2.2, -1.4];
const SEATS = [{ x: 0, y: 0, face: 2 as Face }, { x: -1.5, y: -.9, face: 2 as Face }, { x: 1.5, y: -.9, face: 2 as Face }, { x: 3.6, y: -1.1, face: 2 as Face }];
const home = (n: number): At => [AT[0] + SEATS[n].x, AT[1] + SEATS[n].y];

// building.py: each slide's x at the landing and at its tub, the line it follows, and the face of its golden strip.
const SLIDES = [[-1.5, -4.45], [0, 0], [1.5, 4.45]], TUBS = [-4.45, 0, 4.45];
const TOP = 4.6, FOOT = 1.2, END = 1.5, FACE = -.26;
const atZ = (slide: number, z: number) => mix(SLIDES[slide][0], SLIDES[slide][1], (TOP - z) / (TOP - FOOT));
const onSlide = (slide: number, z: number): At => [atZ(slide, z), z + FACE];
/** Seat 0 takes the middle slide, seat 1 the left, seat 2 the right. */
const LANE = [1, 0, 2];
const DOOR: At = [-2.2, -.12];
/** Beside the saucer (building.py: at 2.2, -1.2). */
const SAUCER: At = [3.2, -1.9];

// The frames at which things happen.
const GO = 156, LAND = 180, IN = LAND + 8, OUT = 270, AGAIN = 452, LAND2 = AGAIN + 24, IN2 = LAND2 + 8, OUT2 = 508;

// --- ways of being somewhere ---

/** Off the ground: held up and cut off a pixel below, which takes the shadow away. */
const LIFT = .8;
function put(seat: number, [x, up]: At, p: Pose, high = false): Pose {
  const [hx, hup] = home(seat), dx = x - hx, dy = up - hup;
  return high ? { ...p, dx, dy: dy - LIFT + PIXEL, hop: LIFT + (p.hop ?? 0), sunk: p.sunk ?? PIXEL } : { ...p, dx, dy };
}
const HIDDEN: Pose = { sunk: 6 };
const HANG: Arm[] = [[-1, .05, 0, -.32], [1, .05, 0, -.32]];
const UPHIGH = (wave = 0): Arm[] => [[-1, .25 + wave, .05, .42], [1, .25 - wave, .05, .42]];
const LAP: Arm[] = [[-1, .05, .25, -.2], [1, .05, .25, -.2]];

/** Walking from a to b between frames t0 and t1, facing the way they go. */
function walk(seat: number, k: number, t0: number, t1: number, a: At, b: At): Pose {
  const t = span(k, t0, t1), dx = b[0] - a[0], dup = b[1] - a[1];
  const face: Face = Math.abs(dx) > Math.abs(dup) * .8 ? (dx > 0 ? 1 : 3) : dup > 0 ? 2 : 0;
  return put(seat, [mix(a[0], b[0], t), mix(a[1], b[1], t)], { face, step: Math.floor(k / 3) % 4 });
}

/** In a tub: however tall, the eyes come well above the balls; the front of the tub is drawn again over the rest. */
function inTub(seat: number, x: number, p: Pose, bob = 0): Pose {
  const pose = put(seat, [x, 0], p, true);
  pose.hold = (_s: Solids, body: Body) => {
    body.pose.hop = LIFT + Math.min(.05, Math.max(-.75, 1.3 - (body.eyeline ?? 1.3))) + bob;
  };
  return pose;
}

/** Sitting down the slide from GO, then the drop off its end into the tub. */
function ride(seat: number, slide: number, k: number, go: number): Pose {
  const land = go + 24, wave = .04 * Math.sin((k - go) * .7);
  if (k < land) {
    const t = span(k, go, land), z = mix(TOP, END, t * t * .6 + t * .4);
    return put(seat, onSlide(slide, z), { face: 0, sit: true, arms: UPHIGH(wave) }, true);
  }
  const t = span(k, land, land + 8), from = onSlide(slide, END);
  return put(seat, [mix(from[0], TUBS[slide], t), mix(from[1], 0, t * t)], { face: 0, arms: UPHIGH(.08), hop: .5 * Math.sin(Math.PI * t) - .3 * t }, true);
}
/** Waiting at the top of a slide: up out of the landing from `from`. */
function atTop(seat: number, slide: number, k: number, from: number, p: Pose): Pose {
  const t = ease(k, from, from + 7);
  return put(seat, onSlide(slide, TOP), { face: 0, sit: true, ...p, sunk: mix(2.6, PIXEL, t) }, true);
}
/** Out of the tub in one hop, down to the ground in front. */
function climbOut(seat: number, k: number, from: number, x: number, to: At): Pose {
  const t = span(k, from, from + 18);
  if (t < .25) return inTub(seat, x, { face: 0, arms: [[-1, .28, .1, .05], [1, .28, .1, .05]] }, 2 * t);
  const q = (t - .25) / .75;
  return put(seat, [mix(x, to[0], q), mix(0, to[1], q * q)], { face: 0, arms: UPHIGH(), hop: 1.1 * Math.sin(Math.PI * q) });
}

// --- the three ---

/** When each sets off for the door, and is through it. */
const SETS = [8, 20, 32], THROUGH = [32, 46, 60];
/** When each comes up on the landing. */
const COMES = [88, 96, 104];
/** Where they stand round the fourth, and where they cheer from. */
const ROUND: At[] = [[.95, -2.55], [-.75, -2.25], [4.5, -2.35]];
const CHEER: At[] = [[-1.75, -2.55], [-3.3, -2.3], [1.8, -2.55]];

function three(seat: number, k: number): Pose {
  const slide = LANE[seat], mine = home(seat), blink = (k + seat * 17) % 61 < 3;
  const start = SETS[seat], door = THROUGH[seat];
  if (k < start) return put(seat, mine, { face: k < 4 ? 2 : seat === 1 ? 1 : 2, blink });
  if (k < door) return walk(seat, k, start, door, mine, DOOR);
  if (k < door + 3) return put(seat, DOOR, { face: 2 });
  if (k < COMES[seat]) return HIDDEN;
  if (k < GO) {
    // The one in the middle counts, an arm up for each; the others look to them, then all lean back.
    const count = seat === 0 ? [120, 132, 144].some((at) => k >= at && k < at + 7) : false;
    const ready = k >= 150;
    const face: Face = seat === 0 || ready || k < 114 ? 0 : seat === 1 ? 1 : 3;
    const arms: Arm[] = ready ? [[-1, .2, -.15, -.15], [1, .2, -.15, -.15]] : count ? [[-1, .05, .2, -.2], [1, .2, .05, .45]] : LAP;
    return atTop(seat, slide, k, COMES[seat], { face, arms, blink, lean: ready ? 0 : k >= 108 && k < 114 ? (seat - 1) * .05 : 0 });
  }
  if (k < IN) return ride(seat, slide, k, GO);
  if (k < OUT) {
    const x = TUBS[slide];
    // Hooray; then, one after another, they notice who is sitting all alone.
    if (k < 218) return inTub(seat, x, { face: 0, arms: UPHIGH(.08 * Math.sin((k + seat * 5) * .5)), blink: k % 30 < 3 }, .12 * Math.abs(Math.sin((k - IN) * .35 + seat)));
    const noticed = k >= 222 + seat * 7;
    // Facing us, a finger out their way.
    const toward = seat === 2 ? -1 : 1;
    return inTub(seat, x, { face: 0, arms: noticed ? [[toward, .42, .1, .2], [toward === 1 ? -1 : 1, .05, .1, -.25]] : LAP, lean: noticed ? .09 * toward : 0, blink });
  }
  const out = OUT + seat * 4, there = ROUND[seat], down: At = [TUBS[slide], -2.25];
  if (k < out) return inTub(seat, TUBS[slide], { face: seat === 2 ? 3 : 1, blink });
  if (k < out + 18) return climbOut(seat, k, out, TUBS[slide], down);
  if (k < 330) return walk(seat, k, out + 18, 330, down, there);
  if (k < 374) {
    // "No, you first!": a hand to the fourth, then both arms sweep to the door.
    const toward: Face = seat === 2 ? 3 : 1;
    if (k < 346) return put(seat, there, { face: toward, arms: [[-1, .05, .1, -.25], [1, .15, .4, .1]], lean: 0, hop: seat === 1 && k >= 334 && k < 342 ? .15 * Math.sin(Math.PI * (k - 334) / 8) : 0 });
    const nod = (k - 346) % 14 < 7;
    return put(seat, there, { face: 0, arms: [[-1, .45, .1, nod ? .2 : .08], [1, .05, .15, -.05]], lean: nod ? -.08 : -.04, blink });
  }
  const spot = CHEER[seat];
  if (k < 376 + seat * 2) return put(seat, there, { face: 3, blink });
  if (k < 420) return walk(seat, k, 376 + seat * 2, 420, there, spot);
  if (k < IN2) {
    // They count for the fourth, together.
    const count = [430, 438, 446].some((at) => k >= at && k < at + 5);
    const cheering = k >= AGAIN;
    return put(seat, spot, { face: 2, arms: cheering ? UPHIGH(.07 * Math.sin(k * .6 + seat)) : count ? [[-1, .05, 0, -.3], [1, .2, .05, .45]] : HANG, hop: cheering ? .15 * Math.abs(Math.sin((k - AGAIN) * .3 + seat)) : 0 });
  }
  if (k < 522) return put(seat, spot, { face: seat === 2 ? 3 : 1, arms: UPHIGH(.1 * Math.sin(k * .7 + seat)), hop: .25 * Math.abs(Math.sin((k - IN2) * .3 + seat * 1.3)) });
  if (k < 560) return walk(seat, k, 522, 560, spot, mine);
  return put(seat, mine, { face: 2, blink });
}

// --- the fourth ---

function last(k: number): Pose {
  const mine = home(3), blink = k % 53 < 3, step: At = [DOOR[0] + .1, -.75];
  // Dawdles, then trots after them; the door shuts before they get there.
  if (k < 44) return put(3, mine, { face: k < 24 ? 0 : k < 34 ? 1 : 3, blink });
  if (k < 66) return walk(3, k, 44, 66, mine, [-1.3, -2.15]);
  if (k < 76) return walk(3, k, 66, 76, [-1.3, -2.15], step);
  if (k < 92) return put(3, step, { face: 2, arms: k >= 80 && k < 90 ? [[-1, .05, 0, -.32], [1, .08, .4, 0]] : HANG, blink: k >= 90 });
  if (k < 104) return walk(3, k, 92, 104, step, [-2.6, -1.9]);
  if (k < 152) {
    // Counts the slides with a finger: taken, taken, taken. And sags.
    const n = k < 114 ? -1 : k < 124 ? 0 : k < 134 ? 1 : k < 144 ? 2 : 3;
    const at: Arm[][] = [[[1, .05, .2, .4], [-1, .3, .05, .3]], [[-1, .05, 0, -.32], [1, .1, .25, .42]], [[-1, .05, 0, -.32], [1, .4, .15, .25]]];
    return put(3, [-2.6, -1.9], { face: n === 3 || n < 0 ? 2 : 0 + 2 as Face, arms: n < 0 || n === 3 ? HANG : at[n], lean: n === 3 ? .06 : 0, blink: n === 3 });
  }
  if (k < 196) return walk(3, k, 152, 196, [-2.6, -1.9], SAUCER);
  if (k < 334) {
    // Down beside the one ball. A look at it, a pat, a sigh.
    const pat = (k >= 226 && k < 232) || (k >= 238 && k < 244), sigh = k >= 252 && k < 268, pats = k >= 222 && k < 248;
    return put(3, SAUCER, {
      sit: true, face: pats || k >= 292 ? 3 : 0, blink: blink || sigh,
      lean: sigh ? .07 : 0, arms: pats ? [[-1, .12, pat ? .42 : .34, pat ? .02 : .18], [1, .05, .25, -.2]] : LAP,
    });
  }
  if (k < 362) {
    // Me? Me! Up they jump.
    const jump = k >= 346 ? .4 * Math.abs(Math.sin(Math.PI * (k - 346) / 8)) : 0;
    return put(3, SAUCER, k < 342 ? { sit: true, face: 3, arms: [[-1, .05, .25, -.2], [1, .02, .3, .05]] } : { face: k < 346 ? 3 : 0, arms: k < 346 ? HANG : UPHIGH(), hop: jump, blink: k >= 342 && k < 345 });
  }
  // In front of the middle tub, and in.
  if (k < 390) return walk(3, k, 362, 390, SAUCER, [-1.5, -2.1]);
  if (k < 402) return walk(3, k, 390, 402, [-1.5, -2.1], DOOR);
  if (k < 405) return put(3, DOOR, { face: 2 });
  if (k < 420) return HIDDEN;
  if (k < AGAIN) return atTop(3, 1, k, 420, { arms: k >= 448 ? [[-1, .2, -.15, -.15], [1, .2, -.15, -.15]] : k >= 428 ? LAP : UPHIGH(.08 * Math.sin(k)), blink });
  if (k < IN2) return ride(3, 1, k, AGAIN);
  if (k < OUT2) return inTub(3, 0, { face: 0, arms: UPHIGH(.09 * Math.sin(k * .5)), blink: (k >= 494 && k < 502) }, .15 * Math.abs(Math.sin((k - IN2) * .35)));
  const down: At = [0, -2.2];
  if (k < OUT2 + 18) return climbOut(3, k, OUT2, 0, down);
  if (k < 562) return walk(3, k, OUT2 + 18, 562, down, mine);
  return put(3, mine, { face: k < 568 ? 0 : 2 });
}

const pose = (seat: number, k: number): Pose => (seat === 3 ? last(k) : three(seat, k));

// --- the building's own pieces ---

/** A stand's y, a whole number of pixels, and the dot at a column and row of the building's picture (ball-tubs.png,
 *  building.png: 280 wide, the building's (0, 0, 0) at column 140, row 108), from a stand at x = 0. */
const rows = (n: number) => n / (10 * C45);
const dot = (column: number, row: number, colour: string, y: number): Dot => px(column - 140, Math.round(107 - row - y * 10 * C45), colour);

/** The front of each tub, from ball-tubs.png, columns 85, 130 and 174 on, rows 103 to 118: the front balls, the rim and the
 *  body, which hide whoever is in it. */
const TUB_Y = -rows(9);
const INKS: Record<string, string> = { a: "#8b7cac", b: "#e16052", c: "#c34a48", d: "#9e3443", e: "#7c2938", f: "#faf3e0", g: "#745f99", h: "#4d2b73", i: "#5e448b", j: "#461c7a", k: "#130063", l: "#e9dabc", m: "#e6e3e3", n: "#b4abc2", o: "#c8c1c8", p: "#6f0f32", q: "#4e0632", r: "#926e83" };
const FRONTS = [
  ["..abb...........cda..", "..abb...........bda..", "..abb...........cda..", "..acccbbbcebbbcedea..", "..afgbbbbcdbbbcdhfa..", "..affcbbbcebbbceffi..", "..jaffcccdacccdffik..", "..jlmmfffffffffnnnk..", "..gglmmmmmfoooonnih..", "...jgllmmmooooonik...", "...jggllllooooohhk...", "...gggggggggiiihhh...", "...lggggggiiiiihhn...", "....llggggiiiiinn....", ".....llllgiiooon.....", "......llllooooo......"],
  ["..abb...........ca...", "..pbb...........cq...", "..pbb...........cq...", ".afccbbbcdbbbcdcdfi..", "..afabbbbdbbbbdafa...", "..affbbbcdbbbcdofi...", "..amfcccdecccdefni...", "..jmmffffffffffnnk...", "..jlmmmmmffoooonnk...", "..jglllmmmoooonnhk...", "..ggggllllooooihhh...", "..lggggggggiiiihhn...", "...lggggggiiiiihn....", "...llgggggiiiiinn....", "....lllllgiooonn.....", "......lllloooo......."],
  ["..acb...........cda..", "..abb...........bda..", "..abb...........cda..", "..acccbbbccbbbcedea..", "..afgcbbbcdbbbcdhfa..", "..affcbbbcebbbcdffi..", "...affcccdacccdffik..", "...rmmfffffffffnnnk..", "...jlmmmmmfoooonnih..", "...jgllmmmooooonik...", "...jggllllooooohhk...", "...gggggggggiiihhh...", "...lggggggiiiiihhn...", "....llggggiiiiinn....", ".....llllgiiooon.....", "......llllooooo......"],
];
const tubFront = (n: number) => () => stamp(FRONTS[n], INKS, -10, Math.round(107 - 103 - TUB_Y * 10 * C45));

/** A few balls knocked out of a tub as someone lands: up, out, and back in with a small bounce. */
function splash(k: number, from: number, slide: number, s: Solids) {
  s.floor = [0, 0, 0, 0];
  for (const [side, high, late, far] of [[-1, 1.3, 0, 1.15], [1, 1.7, 2, 1], [-.55, 2.3, 1, 1.3], [.65, 1.1, 4, 1.35]]) {
    const t = span(k, from + late, from + late + 22);
    if (t <= 0 || t >= 1) continue;
    const up = t < .7 ? .3 + high * Math.sin(Math.PI * t / .7) : .3 + .35 * high * Math.sin(Math.PI * (t - .7) / .3);
    s.ball("red", side * far * Math.min(1, t * 1.3) * (slide === 1 ? 1.1 : 1), 0, up - TUB_Y + .08, .2);
  }
}

/** The door (building.png: its leaf is columns 112 to 123, rows 96 to 107) standing open: dark inside, the leaf swung in. */
const DOOR_Y = .4;
const OPEN = [[18, 68], [376, 410]];
function door(_s: Solids, k: number): Dot[] {
  if (!OPEN.some(([a, b]) => k >= a && k < b)) return [];
  const wide = OPEN.some(([a, b]) => k >= a + 2 && k < b - 2) ? 3 : 7;
  return Array.from({ length: 12 * 12 }, (_, n) => {
    const i = n % 12, j = Math.floor(n / 12);
    return dot(112 + i, 96 + j, i < wide ? (i === wide - 1 ? "#4e2c2f" : "#724f40") : "#0d021e", DOOR_Y);
  });
}

/** One, two, three: a pip for each, over the landing. */
function pips(k: number): Dot[] {
  const times = k < 300 ? [120, 132, 144] : [430, 438, 446], gone = k < 300 ? GO + 4 : AGAIN + 4;
  return times.flatMap((at, n) => (k >= at && k < gone ? stamp([".kk.", "kwwk", "kwwk", ".kk."], { k: "#4d2b73", w: "#faf3e0" }, -31 + n * 5, 0) : []));
}

export default {
  loop: LOOP,
  when: ["recess", "clubs"],
  seats: SEATS,
  least: 4,
  pose,
  stand: [
    { x: -AT[0], y: DOOR_Y - AT[1], draw: door },
    // Over the landing, above the middle one's head.
    { x: -AT[0], y: 7.9 - AT[1], draw: (_s: Solids, k: number) => pips(k) },
    ...TUBS.flatMap((x, n) => [
      { x: x - AT[0], y: TUB_Y - AT[1], draw: tubFront(n) },
      { x: x - AT[0], y: TUB_Y - AT[1] - .02, draw: (s: Solids, k: number) => { splash(k, IN - 1, n, s); if (n === 1) splash(k, IN2 - 1, n, s); } },
    ]),
  ],
} satisfies Act;
