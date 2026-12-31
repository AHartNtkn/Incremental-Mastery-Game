/** A campfire of craft paper, on logs that are fat brown crayons. One toasts a marshmallow: white, golden, then a bit
 *  too brown; blows on it, looks it over, eats it with a long happy blink, and fetches another from the bag. One tells
 *  a tale with wide slow arms and at the great moment rises; the listeners lean back a beat late, one after another,
 *  and one of them laughs. */
import type { Dot, Solids, V3 } from "../../../../../src/life/draw";
import type { Act, Arm, Face, Hold, Pose, Thing } from "../../../../../src/life/figure";
import { mod, smooth, span } from "../../../../../src/life/motion";
import { C45, line, px, round, spot, stamp } from "../../../../../src/life/pixels";

const LOOP = 192;
const SEATS: { x: number; y: number; face: Face }[] = [
  { x: -2.6, y: -.15, face: 1 },   // toasts
  { x: 1.25, y: 1.95, face: 0 },   // tells
  { x: 2.75, y: .15, face: 3 },    // warms its hands, and laughs
  { x: -1.35, y: 1.95, face: 0 },  // eyes shut, swaying
  { x: 1.85, y: -2.2, face: 2 }];   // cocoa, its back to us
const SEAT = .2;   // how high the logs hold them

const ease = (k: number, a: number, b: number) => smooth(span(k, a, b));
/** 0, eased up from a to b, held, and back down from c to d. */
const bump = (k: number, a: number, b: number, c: number, d: number) => ease(k, a, b) - ease(k, c, d);
const blinks = (k: number, ...at: number[]) => at.some((a) => mod(k - a, LOOP) < 2);

// ---- the ground: a fat crayon to sit on at every place, and the ring of pebbles
const WAX = "#8b5846", BAND = "#d7ae76", STRIPE = "#5e3b32";

function crayon(s: Solids, x: number, y: number, face: Face) {
  const r = .17;
  if (face % 2) {   // lying front to back, its flat end to us
    // It reaches out behind the sitter and in front, so that it shows.
    s.disc(WAX, x, y - .72, r, r, 1.44); s.disc(BAND, x, y - .52, r, r + .012, 1.04);
    for (const q of [-.42, .34]) s.disc(STRIPE, x, y + q, r, r + .022, .1);
    s.disc(BAND, x, y - .75, r, .09, .04);
    return;
  }
  // Lying left to right, its point turned away from the fire.
  const way = x > 0 ? 1 : -1;
  s.rod(WAX, x, y, r, r, 1.36); s.rod(BAND, x, y, r, r + .012, .96);
  for (const q of [-.4, .4]) s.rod(STRIPE, x + q, y, r, r + .022, .1);
  [.14, .1, .055].forEach((q, i) => s.rod(WAX, x + way * (.73 + .1 * i), y, r, q, .11));
}

function ground(s: Solids) {
  // Charred paper under the flames.
  s.cyl("#724f40", 0, 0, 0, .78, .03);
  for (let i = 0; i < 11; i++) {
    const a = 2 * Math.PI * (i + .5) / 11;
    s.ball(["#c8c1c8", "#8b7cac", "#b4abc2"][i % 3], 1.05 * Math.cos(a), .92 * Math.sin(a), .08, i % 2 ? .18 : .21, .7);
  }
}
const logs = (s: Solids) => { for (const q of SEATS) crayon(s, q.x, q.y, q.face); };

// ---- the fire: three sheets of cut paper, one before another, each swaying slowly on its own
const RED = ["........a........",
             "........aa.......",
             ".......aaa.......",
             ".......aaaa......",
             "..a....aaaa......",
             "..aa..aaaaa...a..",
             "..aa..aaaaaa.aa..",
             ".aaaa.aaaaaa.aa..",
             ".aaaaaaaaaaaaaaa.",
             ".aaaaaaaaaaaaaaa.",
             "aaaaaaaaaaaaaaaaa",
             "aaaaaaaaaaaaaaaaa",
             "aaaaaaaaaaaaaaaaa",
             ".aaaaaaaaaaaaaaa.",
             "..aaaaaaaaaaaaa..",
             "....aaaaaaaaa...."];
const ORANGE = [".....a.......",
                ".....aa......",
                "....aaa......",
                "....aaaa..a..",
                ".a..aaaa..a..",
                ".aa.aaaaaaa..",
                ".aaaaaaaaaaa.",
                "aaaaaaaaaaaa.",
                "aaaaaaaaaaaaa",
                "aaaaaaaaaaaaa",
                ".aaaaaaaaaaa.",
                "..aaaaaaaaa.."];
const YELLOW = ["....a....",
                "...aa....",
                "...aaa...",
                ".a.aaaa..",
                ".aaaaaaa.",
                "aaaaaaaaa",
                "aaaaaaaaa",
                ".aaaaaaa.",
                "..aaaaa.."];
/** Its rows, its foot's row, its colour, lit edge and shaded edge, and when it sways. */
const SHEETS: [string[], number, string, string, string, number][] = [
  [RED, -1, "#d9483f", "#e16052", "#9e3443", 0], [ORANGE, -1, "#f4964c", "#f9cc69", "#d57c47", 1.9], [YELLOW, -1, "#f9cc69", "#ffeea2", "#e3b347", 3.8]];

function flames(k: number): Dot[] {
  const m: Dot[] = [];
  for (const [rows, foot, body, lit, dark, at] of SHEETS) {
    const w = rows[0].length, h = rows.length;
    const bend = 1.45 * Math.sin(2 * Math.PI * k / 64 + at);
    rows.forEach((row, j) => {
      const up = h - 1 - j, shift = round(bend * (up / (h - 1)) ** 1.4);
      [...row].forEach((q, i) => {
        if (q !== "a") return;
        const colour = row[i + 1] !== "a" ? dark : row[i - 1] !== "a" ? lit : body;
        m.push(px(i - Math.floor(w / 2) + shift, foot + up, colour));
      });
    });
  }
  return m;
}

/** Now and then a scrap of yellow paper floats up, turning over as it goes. */
function spark(k: number): Dot[] {
  const m: Dot[] = [];
  for (const [from, c0, way] of [[34, 1, 1], [132, -2, -1]]) {
    const a = (k - from) / 34;
    if (a < 0 || a >= 1) continue;
    const c = c0 + round(way * (3 * a + 1.5 * Math.sin(a * 7))), r = 15 + round(13 * a), flat = Math.floor((k - from) / 6) % 2;
    m.push(px(c, r, "#ffeea2"));
    if (a < .8) m.push(...(flat ? [px(c - 1, r, "#f9cc69"), px(c + 1, r, "#f4964c")] : [px(c, r + 1, "#f9cc69"), px(c, r - 1, "#f4964c")]));
  }
  return m;
}

function fire(_s: Solids, k: number): Dot[] {
  // Two rolled paper twigs, crossed, their ends showing at the foot.
  const twig = (a: [number, number], b: [number, number]) => line(a, b).flatMap(([c, r]) => [px(c, r, "#a9713f"), px(c, r - 1, "#5e3b32")]);
  return [...flames(k), ...twig([-8, 0], [3, -2]), ...twig([8, 0], [-3, -2]), px(-9, 0, "#e4bd83"), px(9, 0, "#e4bd83"), ...spark(k)];
}

// ---- the marshmallow, its stick and its bag
const MALLOW = [".lll.",
                "llaaa",
                "aaaad",
                ".ddd."];
/** White, warmed, golden, and a little too brown. */
const TOAST: Record<string, string>[] = [
  { l: "#faf3e0", a: "#faf3e0", d: "#c8c1c8" }, { l: "#faf3e0", a: "#ffeea2", d: "#e4bd83" },
  { l: "#ffeea2", a: "#e3b347", d: "#a57c5f" }, { l: "#d57c47", a: "#8b5846", d: "#4e2c2f" }];
const EATEN = 146, FRESH = 176;
const toast = (k: number) => (k >= FRESH || k < 34 ? 0 : k < 54 ? 1 : k < 72 ? 2 : 3);
const BAG: [number, number] = [-1.75, -.95];

function bag(s: Solids) {
  s.box("#c39d63", 0, 0, 0, .56, .34, .42);
  s.box("#d7ae76", 0, -.02, .34, .6, .38, .1);
  s.ball("white", -.12, .08, .5, .13); s.ball("white", .13, .12, .48, .12);
  s.box("#d9483f", 0, -.04, .12, .3, .04, .14);
}

/** Where the marshmallow is, from the toaster's own middle. `hand` is where the stick is held. */
function tip(k: number, hand: V3): V3 {
  const at = SEATS[0];
  const fire: V3 = [-.98 - at.x, -.12 - at.y, 1.12];
  const near: V3 = [hand[0] + .52, hand[1] - .05, hand[2] + .32];
  const mouth: V3 = [hand[0] - .14, hand[1] - .1, hand[2] + .16];
  const fetch: V3 = [BAG[0] - at.x, BAG[1] - at.y, .66];
  const to = (a: V3, b: V3, u: number): V3 => [0, 1, 2].map((i) => a[i] + (b[i] - a[i]) * u) as V3;
  let p = to(fire, near, ease(k, 80, 94));
  p = to(p, mouth, ease(k, 134, 144));
  p = to(p, near, ease(k, EATEN, 154));   // the bare stick, held while it savours
  p = to(p, fetch, ease(k, 158, 172));
  return to(p, fire, ease(k, 176, 191));
}

const roast = (k: number): Hold => (s, _p, hands) => {
  const hand = hands[0], end = tip(k, hand), y = hand[1] - .1;
  const [c0, r0] = spot(hand), [c, r] = spot(end);
  // The stick runs a little way back past the hand.
  const back = Math.sign(c - c0) || 1;
  const m: Dot[] = line([c0 - back * 2, r0 - round(2 * (r - r0) / Math.max(1, Math.abs(c - c0)))], [c, r]).map(([a, b]) => px(a, b, "#5e3b32", y));
  if (k < EATEN || k >= FRESH - 2) {
    const colours = TOAST[toast(k)];
    // Bitten: only the far half is left for a moment.
    const bitten = k >= EATEN - 6 && k < EATEN, rows = bitten ? ["..ll.", "..waa", "..wad", "..dd."] : MALLOW;
    m.push(...stamp(rows, bitten ? { ...colours, w: "#faf3e0" } : colours, c - 2, r + 2, y - .01));
    // Turning: its seam comes slowly round, down and under.
    const turn = Math.floor(k / 7) % 4;
    if (k < 80 && turn < 3) m.push(px(c - 1 + (turn === 1 ? 1 : 0), r + 1 - turn, colours.d, y - .02), px(c + (turn === 1 ? 1 : 0), r + 1 - turn, colours.d, y - .02));
    // A thread of smoke when it has gone too far.
    if (k >= 78 && k < 100) {
      const n = Math.floor((k - 78) / 4);
      for (let i = 0; i < 3; i++) m.push(px(c + [0, 1, 0, -1][(i + n) % 4], r + 4 + i, "#e6e3e3", y));
    }
  }
  // Two puffs of breath.
  for (const from of [99, 112]) {
    const a = (k - from) / 9;
    if (a < 0 || a >= 1) continue;
    const u = c - 8 + round(3 * a);
    m.push(px(u, r + 1, "#faf3e0", y), px(u + 1, r + 1, "#faf3e0", y), px(u - 1, r - 1, "#b0d3db", y), px(u, r - 1, "#b0d3db", y));
  }
  // Delicious.
  const a = (k - 148) / 24;
  if (a >= 0 && a < 1) {
    const top = Math.round(Math.max(...s.list.map((q) => q.hi[2])) * C45 * 10);
    m.push(...stamp([".a.a.", "aaaaa", ".aaa.", "..a.."], { a: "#e16052" }, -2 + round(Math.sin(a * 6)), top + 3 + round(4 * a), -.5));
  }
  return m;
};

// ---- the others' things
/** A mug of cocoa, its steam rising. */
const cocoa = (k: number): Hold => (_s, _p, hands) => {
  const [c, r] = spot(hands[0]), y = hands[0][1];
  const m = stamp(["kkkk.", "bbbdbb", "bbbd.b", "bbbdbb", ".dd.."], { k: "#8b5846", b: "#5596c4", d: "#2f4f98" }, c - 1, r + 3, y);
  const n = Math.floor(k / 8);
  for (let i = 0; i < 3; i++) m.push(px(c + [0, 1, 1, 0][(n + i) % 4], r + 5 + i, "#faf3e0", y));
  return m;
};

/** Short strokes flying off a laughing head. */
const haha = (k: number): Hold => (s) => {
  const m: Dot[] = [], a = mod(k, 10);
  if (a >= 7) return m;
  const top = Math.round(Math.max(...s.list.map((q) => q.hi[2])) * C45 * 10), out = a < 3 ? 0 : 1;
  for (const q of [-1, 1]) for (const [i, j] of [[0, 0], [1, 1]]) m.push(px(q * (5 + out + i) - (q < 0 ? 1 : 0), top + out + j, "#4d2b73", -.5));
  return m;
};

// ---- who does what
const GREAT = 108;   // the teller rises
/** How far back a listener is, `late` frames after the great moment. */
const back = (k: number, late: number) => bump(k, GREAT + late, GREAT + late + 7, GREAT + 30 + late, GREAT + 46 + late);
const both = (out: number, forward: number, up: number): Arm[] => [[-1, out, forward, up], [1, out, forward, up]];

function toaster(k: number): Pose {
  const b = back(k, 8), joy = bump(k, 148, 153, 159, 164), eating = bump(k, 134, 144, 156, 168);
  // In close to blow, back with a start, and a little wiggle of joy.
  const lean = .12 * bump(k, 94, 99, 110, 114);
  return {
    sit: true, hop: SEAT + .12 * b + .08 * joy * Math.abs(Math.sin(Math.PI * (k - 148) / 8)),
    dx: lean - .3 * b, arms: [[-1, .04, .4 - .14 * eating, -.12 + .1 * ease(k, 80, 94) - .1 * ease(k, 156, 172)]], hold: roast(k),
    blink: (k >= 145 && k < 166) || (k >= 99 && k < 108) || blinks(k, 30, 66, 122, 127),
  };
}

/** The tale: each moment's frame, and both hands as [out, up], the left first. */
const TALE: [number, number, number, number, number][] = [
  [0, .12, -.22, .12, -.22],
  [14, .5, .02, .5, .02],     // once, a great wide land
  [28, .5, .02, .5, .02],
  [42, .1, -.2, .45, .26],    // a mountain over there
  [56, .14, -.2, .48, .2],
  [68, .46, .24, .12, -.2],   // and something over here
  [80, .48, .2, .12, -.2],
  [90, -.08, -.02, -.08, -.02],   // hands drawn in, hushed
  [GREAT - 4, -.08, -.04, -.08, -.04],
  [GREAT + 7, .3, .45, .3, .45],  // THIS big!
  [GREAT + 24, .46, .28, .46, .28],
  [GREAT + 44, .12, -.22, .12, -.22],
  [166, .4, -.05, .14, -.24],   // and that was that
  [180, .14, -.22, .4, -.05],
  [LOOP, .12, -.22, .12, -.22]];

function teller(k: number): Pose {
  const n = TALE.findIndex((q) => q[0] > k), a = TALE[n - 1], b = TALE[n], u = ease(k, a[0], b[0]);
  const v = [1, 2, 3, 4].map((i) => a[i] + (b[i] - a[i]) * u);
  const hush = bump(k, 88, 96, GREAT - 4, GREAT);
  const up = k >= GREAT && k < GREAT + 36;
  // Up off the log, onto tiptoe, and down again.
  const rise = bump(k, GREAT - 5, GREAT, GREAT + 36, GREAT + 41), tall = bump(k, GREAT + 1, GREAT + 9, GREAT + 28, GREAT + 35);
  return {
    sit: !up, hop: up ? .34 * tall : SEAT + .18 * rise, dy: -.3 * rise - .12 * hush,
    lean: .07 * (v[2] > v[0] ? 1 : -1) * Math.min(1, Math.abs(v[2] - v[0]) * 3),
    arms: [[-1, v[0], .1, v[1]], [1, v[2], .1, v[3]]], blink: blinks(k, 34, 76, 156, 186),
  };
}

function warmer(k: number): Pose {
  const b = back(k, 14), laugh = bump(k, 146, 150, 170, 176), w = Math.sin(2 * Math.PI * k / 24);
  const rub = w * (1 - b) * (1 - laugh);
  const arms: Arm[] = [[-1, -.04, .42 - .05 * rub, -.06 + .08 * rub + .3 * b - .2 * laugh], [1, -.04, .42 + .05 * rub, -.06 - .08 * rub + .3 * b - .2 * laugh]];
  return {
    sit: true, arms, dx: .34 * b + .12 * laugh, hop: SEAT + .14 * b + .12 * laugh * Math.abs(Math.sin(Math.PI * k / 10)),
    hold: laugh > .7 ? haha(k) : undefined, blink: (k >= 147 && k < 173) || blinks(k, 20, 84, 184),
  };
}

function dreamer(k: number): Pose {
  const b = back(k, 20), s = Math.sin(2 * Math.PI * k / 64) * (1 - b);
  // Its eyes open only for the great moment.
  const open = k >= GREAT + 18 && k < GREAT + 52;
  const arms: Arm[] = b > .05 ? both(.14 + .34 * b, .12, -.2 + .42 * b) : both(-.06, .2, -.26);
  return { sit: true, lean: .14 * s, dx: .12 * s, dy: .3 * b, hop: SEAT + .16 * b, arms, blink: !open || blinks(k, GREAT + 36) };
}

function sipper(k: number): Pose {
  const b = back(k, 26), sip = bump(k, 36, 48, 62, 74);
  // Its mug comes up from its side to its face and down again.
  const arms: Arm[] = [[-1, .3 - .2 * sip, .1, -.16 + .34 * sip + .2 * b], [1, .08 + .38 * b, .12, -.26 + .5 * b]];
  return {
    sit: true, arms, hold: cocoa(k), hop: SEAT + .14 * b, dy: -.35 * b,
    lean: .05 * Math.sin(2 * Math.PI * k / 96) * (1 - sip) - .07 * sip,
  };
}

const WHO = [toaster, teller, warmer, dreamer, sipper];

export default {
  loop: LOOP,
  when: ["evening"],
  seats: SEATS,
  least: 2,
  pose: (seat, k) => WHO[seat](mod(k, LOOP)),
  flat: [ground, logs],
  stand: [
    { x: 0, y: 0, draw: fire },
    { x: BAG[0], y: BAG[1], draw: bag },
    { x: -2.95, y: -1.6, draw: (s, k, thing?: Thing) => thing?.(s, 0, 0, 0, k) },
  ],
} satisfies Act;
