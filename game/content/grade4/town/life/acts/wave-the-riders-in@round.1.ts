/** At station 40: one waves a car home with great circles of the arm while a friend looks out for it. Car 38 swoops down
 *  from behind 37 and calls its number; it arrives so fast that the waver's cap blows off, sails over in an arc and is
 *  caught by the friend, who puts it on and is very proud of it, then tosses it back as the car rolls calmly up again. */
import type { Dot, Solids, V3 } from "../../../../../src/life/draw";
import type { Act, Arm, Body, Hold, Pose } from "../../../../../src/life/figure";
import { span, swing } from "../../../../../src/life/motion";

const LOOP = 240;
const ease = (k: number, a: number, b: number) => swing(span(k, a, b));
const mix = (a: number, b: number, t: number) => a + (b - a) * t;

/** Seat 0 is the friend, where building.json says; seat 1 the waver, toward the car. */
const FRIEND = 0, WAVER = 1, APART = 1.5;
/** How far each steps from their seat to their spot between the shelter's posts. */
const IN = [.15, .55];
const spot = (k: number) => ease(k, 8, 22) - ease(k, 224, 238);
/** Between them on their spots. */
const GAP = APART - IN[WAVER] + IN[FRIEND];

/** The frames at which things happen. */
const CAR = 48, OFF = 62, CAUGHT = 84, ON = 100, BACK = 150, HOME = 170, ROLL = 176, GONE = 228;
/** The height over the platform to which the cap flies. */
const APEX = 2.2;
/** The highest a worn cap may reach under the eave: the taller ones stand a little lower (hop), as if nearer the edge. */
const EAVE = 2.5;
function duck(p: Body, z: number) { return Math.min(0, EAVE - (z + .45)); }

// ---- The cap. ----

/** A ticket collector's cap, its foot at (x, y, z), the peak toward `to` (0 us, 1 right, 3 left). */
function cap(s: Solids, x: number, y: number, z: number, to: number): Dot[] {
  const side = to === 1 ? 1 : to === 3 ? -1 : 0;
  s.cone("navy", x, y, z, .29, .37, .3);
  // The gold band and the black shiny peak are a row of pixels each, so that they stay crisp.
  const row = (from: number, to: number, up: number, c: string): Dot[] => Array.from({ length: to - from + 1 }, (_, i): Dot => [x + (from + i) / 10, y - .5, z + up + .5, c]);
  return [...row(-2 + side, 2 + side, -.12, "#f9cc69"), ...row(-3 + 2 * side, 2 + 2 * side + (side ? 1 : 0), -.26, "#10142b")];
}
/** The top of this one's head (its arms aside), and where the cap sits on it: never over the eyes. */
function seated(s: Solids, p: Body): number {
  const top = Math.max(...s.list.filter((q) => !(q.kind === "ball" && q.r === .075)).map((q) => q.hi[2]));
  return Math.max(top - .1, (p.eyeline ?? top - .4) + .27);
}
/** The arc's half on one side of the apex: `u` 0 at the apex and 1 at the end at height z, both in the holder's measure. */
const arc = (z: number, apex: number, u: number) => z + (apex - z) * (1 - u * u);
/** The cap's flight, 0 on the waver's side to 1 on the friend's. */
const flight = (k: number) => (k < BACK ? span(k, OFF, CAUGHT) : 1 - span(k, BACK + 4, HOME));

/** Where in its circle the waving arm is. */
const circling = (k: number) => ((k - 22) / 16) * 2 * Math.PI;

const waverHold = (k: number): Hold => (s, p, hands) => {
  const z = seated(s, p), t = flight(k), low = duck(p, z);
  p.pose.hop = (p.pose.hop ?? 0) + low;
  // The station's round bat, carried on past the hand, so that the circles are big ones.
  const bat: Dot[] = [];
  if (hands[0] && k >= 24 && k < CAUGHT + 4) {
    const turn = circling(k), [dx, dz] = k < OFF ? [-Math.cos(turn), Math.sin(turn)] : [-.5, .87], [x, y, h] = hands[0];
    const at = (f: number, i: number, j: number, c: string): Dot => [x + dx * f + i / 10, y - .2, h + dz * f + j / 7.07, c];
    for (let f = .05; f < .3; f += .07) bat.push(at(f, 0, 0, "#30151b"));
    for (let i = -3; i <= 3; i++) for (let j = -3; j <= 3; j++) {
      const d = i * i + j * j;
      if (d <= 10) bat.push(at(.55, i, j, d > 6 ? "#6f0f32" : d > 2 ? "#e16052" : "#faf3e0"));
    }
  }
  if (k < OFF || k >= HOME) return [...bat, ...cap(s, p.at(z)[0], 0, z + p.up, p.face)];
  if (t < .5) return [...bat, ...cap(s, GAP * t, -.05, arc(z, APEX - low, 2 * t), t < .25 ? p.face : 3)];
  return bat;
};

/** "38", three pixels by five each, in a speech bubble whose tail ends at height z. */
const DIGITS: Record<string, string[]> = { "3": ["###", "..#", "###", "..#", "###"], "8": ["###", "#.#", "###", "#.#", "###"] };
function bubble(z: number): Dot[] {
  const INK = "#2b2140", PAPER = "#faf3e0", m: Dot[] = [];
  const put = (i: number, j: number, c: string) => m.push([(i + .5) / 10, 0, z + (j + .5) / 7.07, c]);
  for (let i = -6; i <= 6; i++) for (let j = 3; j <= 11; j++) {
    const side = Math.abs(i) === 6, end = j === 3 || j === 11;
    if (!(side && end)) put(i, j, side || end ? INK : PAPER);
  }
  put(-1, 3, PAPER); put(0, 3, PAPER); put(-2, 2, INK); put(-1, 2, PAPER); put(0, 2, INK); put(-1, 1, INK);
  for (const [n, d] of ["3", "8"].entries()) DIGITS[d].forEach((row, j) => [...row].forEach((c, i) => c === "#" && put(-3 + n * 4 + i, 9 - j, INK)));
  return m;
}

const friendHold = (k: number): Hold => (s, p, hands) => {
  const z = seated(s, p), t = flight(k), head: V3 = [p.at(z)[0], 0, z + p.up], dots: Dot[] = [], low = duck(p, z);
  p.pose.hop = (p.pose.hop ?? 0) + low;
  // The hand that catches it: the one on the waver's side.
  const hand = hands[0];
  if (k >= OFF && k < HOME && t >= .5) {
    if (k < BACK) {
      const to: V3 = hand ?? head, at: V3 = [to[0], to[1] - .1, to[2] + .05];
      if (k < CAUGHT) dots.push(...cap(s, mix(-GAP / 2, at[0], 2 * t - 1), at[1], arc(at[2], APEX - low, 2 - 2 * t), 3));
      else {
        const on = ease(k, ON - 10, ON);
        dots.push(...cap(s, mix(at[0], head[0], on), mix(at[1], 0, on), mix(at[2], head[2], on) + .3 * Math.sin(Math.PI * on), on > .5 ? p.face : 3));
      }
    } else dots.push(...cap(s, mix(-GAP / 2, head[0], 2 * t - 1), 0, arc(head[2], APEX - low, 2 - 2 * t), 3));
  } else if (k >= CAUGHT && k < BACK + 4) dots.push(...cap(s, head[0], 0, head[2], p.face));
  return dots;
};

// ---- The two. ----

const BLINKS = [[4, 40, 118, 119, 200], [30, 31, 112, 188, 189]];

function friend(k: number): Pose {
  const p: Pose = { dx: IN[FRIEND] * spot(k), dy: -.05, hold: friendHold(k), blink: BLINKS[0].includes(k) };
  if (k < 8 || k >= 238) return { ...p, face: 3 };
  if (k < 22 || (k >= 224 && k < 238)) return { ...p, face: k < 22 ? 1 : 3, step: Math.floor(k / 4) % 4 };
  // Hand over the eyes, peering up the track.
  if (k < CAR) return { ...p, face: 3, lean: -.06 * ease(k, 28, 36), arms: [[1, 0, .28, .3]] };
  // "38!"
  if (k < 72) return { ...p, face: 0, hop: k < CAR + 12 ? .18 * Math.sin(Math.PI * span(k, CAR + 4, CAR + 12)) : 0, arms: [[-1, .28, 0, .34], [1, .2, 0, -.3]] };
  if (k < ON - 10) {
    // Up goes a hand.
    const up = ease(k, 72, 80);
    return { ...p, face: 0, lean: -.07 * up, arms: [[-1, mix(.28, .2, up), 0, mix(.34, .5, up)]] };
  }
  if (k < ON) { const t = ease(k, ON - 10, ON); return { ...p, face: 0, arms: [[-1, mix(.2, .05, t), .05, mix(.5, .45, t)]] }; }
  if (k < BACK - 4) {
    // Very grand: chest out, a salute, and a look each way.
    const salute = k >= 108 && k < 126, face = k >= 128 && k < 137 ? 3 : k >= 137 && k < 145 ? 1 : 0;
    const bounce = k >= 110 && k < 126 ? .09 * Math.abs(Math.sin((k - 110) / 16 * 2 * Math.PI)) : 0;
    return { ...p, face, hop: bounce, arms: salute ? [[-1, .22, .1, .4], [1, .18, 0, -.28]] : [[-1, .26, 0, -.2], [1, .26, 0, -.2]] };
  }
  if (k < BACK + 10) {
    // Off it comes, and back it goes.
    const t = ease(k, BACK - 4, BACK + 4);
    return { ...p, face: 0, lean: .08 * (1 - t) - .08 * ease(k, BACK + 4, BACK + 10), arms: [[-1, mix(.12, .4, ease(k, BACK + 4, BACK + 10)), 0, mix(.3, .38, t)]] };
  }
  if (k < ROLL + 12) return { ...p, face: 3, hop: k >= HOME && k < HOME + 8 ? .1 * Math.sin(Math.PI * span(k, HOME, HOME + 8)) : 0 };
  // Goodbye.
  if (k < GONE - 10) return { ...p, face: 3, arms: [[1, .04, .24 + .12 * Math.sin((k - ROLL) / 3.2), .26]] };
  return { ...p, face: 3 };
}

function waver(k: number): Pose {
  const p: Pose = { dx: IN[WAVER] * spot(k), hold: waverHold(k), blink: BLINKS[1].includes(k) };
  if (k < 8 || k >= 238) return { ...p, face: 0 };
  if (k < 22 || (k >= 224 && k < 238)) return { ...p, face: k < 22 ? 1 : 3, step: Math.floor(k / 4) % 4 };
  if (k < OFF) {
    // Come on in: great slow circles of the arm, the whole body going with them.
    const a = circling(k), grow = ease(k, 22, 30);
    return { ...p, face: 0, lean: -.07 * Math.cos(a) * grow, arms: [[-1, mix(.12, .28 + .22 * Math.cos(a), grow), 0, mix(-.3, .1 + .42 * Math.sin(a), grow)], [1, .14, 0, -.3]] };
  }
  if (k < CAUGHT + 4) {
    // Whoosh: blown back, both arms flung up after the cap.
    const gust = ease(k, OFF, OFF + 5) - ease(k, CAUGHT - 10, CAUGHT);
    return { ...p, face: k < OFF + 8 ? 0 : 1, lean: .15 * gust, blink: k < OFF + 8, arms: [[-1, .34, 0, .3], [1, .34, 0, .3]] };
  }
  if (k < 136) {
    // Pats the bare head, looks at the friend, pats again.
    const pat = (k >= 90 && k < 108) || (k >= 122 && k < 134), dab = .07 * Math.max(0, Math.sin(k / 2.4));
    return { ...p, face: k >= 108 ? 1 : 0, arms: pat ? [[-1, .02, .08, .44 - dab], [1, .02, .08, .44 - dab]] : [] };
  }
  // Hands on hips, a slow shake of the head: well!
  if (k < BACK + 6) return { ...p, face: 1, lean: .08 * Math.sin((k - 136) / 3) * (1 - ease(k, BACK - 2, BACK + 6)), arms: [[-1, .28, 0, -.24], [1, .28, 0, -.24]] };
  if (k < HOME) return { ...p, face: 1, arms: [[-1, .28, 0, .34], [1, .28, 0, .34]] };
  if (k < ROLL + 8) {
    // Got it: tug it straight, and a nod.
    return { ...p, face: 0, hop: k >= ROLL ? .08 * Math.sin(Math.PI * span(k, ROLL, ROLL + 8)) : 0, blink: k >= HOME + 2 && k < ROLL + 6, arms: [[-1, .02, .08, .44], [1, .02, .08, .44]] };
  }
  if (k < GONE - 10) return { ...p, face: 3, arms: [[1, .04, .24 + .12 * Math.sin((k - ROLL) / 3.2 + 2), .26]] };
  return { ...p, face: 0 };
}

const pose = (i: number, k: number): Pose => (i === FRIEND ? friend(k) : waver(k));

// ---- The car, after building.py's own (car, rail), in the building's units. ----

const HALF = 3.8, LOW = 2.75, HIGH = 5.9, YELLOW = "#ffd414";
const bump = (x: number) => (1 + Math.cos(Math.PI * Math.min(1, Math.abs(x) / HALF))) / 2;
const rail = (x: number) => LOW + (HIGH - LOW) * bump(x);
/** Where car 37 stands, behind which this one waits, and where it pulls up. */
const HID = .8, STOP = 1.95;
function along(k: number): number {
  if (k < CAR + 16) return mix(HID, STOP + .12, Math.pow(span(k, CAR, CAR + 16), 1.5));
  if (k < ROLL) return mix(STOP + .12, STOP, ease(k, CAR + 16, CAR + 26));
  return mix(STOP, HID, ease(k, ROLL, GONE));
}
const out = (k: number) => k > CAR && k < GONE - 2;

/** Where the car's stand is: from the activity's middle, which is at (5, -.45, 2.3) of the building. */
const CX = -3.2, CY = .3;
function car(s: Solids, k: number): Dot[] | void {
  s.floor = [0, 0, 0, 0];
  if (!out(k)) return;
  const at = along(k), slope = (rail(at + .05) - rail(at - .05)) / .1, c = 1 / Math.hypot(slope, 1), sn = slope * c;
  const on = (a: number, up: number): [number, number] => [at + a * c - up * sn, rail(at) + a * sn + up * c];
  const X = (x: number) => x - 5 - CX, Y = (y: number) => y + .45 - CY, Z = (z: number) => z - 2.3, lift = (y: number) => -.22 - y;
  const ball = (m: string, a: number, up: number, y: number, r: number) => { const [x, z] = on(a, up); s.ball(m, X(x), Y(y), Z(z + lift(y)), r); };
  // A small low tub with its number straight on it, so that whoever waits for it stays in view.
  const [bx, bz] = on(-.6, 1.05), [tx, tz] = on(0, .95);
  s.disc("yellow", X(bx), Y(-.5), Z(bz + lift(-.5)), .34, .2);
  s.disc(YELLOW, X(tx), Y(-.75), Z(tz + lift(-.75)), .66, .3);
  for (let i = 0; i <= 20; i++) ball("red", mix(-.8, .8, i / 20), .42, -.85, .15);
  for (const a of [-.55, .55]) {
    const [wx, wz] = on(a, .25);
    s.disc("black", X(wx), Y(-.95), Z(wz + lift(-.95)), .28, .15);
    s.disc("white", X(wx), Y(-1.01), Z(wz + lift(-.95)), .12, .06);
  }
  const m: Dot[] = [], nz = tz + lift(-.99) + .06;
  for (const [n, d] of ["3", "8"].entries()) DIGITS[d].forEach((row, j) => [...row].forEach((ch, i) => ch === "#" && m.push([X(tx) + (-3 + n * 4 + i + .5) / 10, Y(-.99), Z(nz) + (2 - j + .5) / 7.07, "#10142b"])));
  // Lines of speed up the track behind it, while it is fast.
  if (k >= CAR + 8 && k < CAR + 20) {
    const fade = span(k, CAR + 14, CAR + 20);
    for (const [up, from, long] of [[.35, 1, .8], [.85, 1.15, 1], [1.35, .95, .6]]) for (let d = from + fade * long * .6; d < from + long; d += .07) {
      const [lx, lz] = on(-d, up);
      m.push([X(lx), Y(-.97), Z(lz + lift(-.97)), "#faf3e0"]);
    }
  }
  return m;
}

/** Car 37, copied pixel for pixel from building.png (each row: py, first px, its colours), so that 38 waits behind it. */
const INKS = ["#a57c5f", "#ffeea2", "#8b5846", "#724f40", "#e3b347", "#f9cc69", "#10142b", "#6f0f32", "#e16052", "#c34a48", "#9e3443", "#4c3d48", "#c8c1c8", "#4e0632", "#0d021e", "#745f99", "#faf3e0"];
const CAR37: [number, number, string][] = [
  [49, 157, "aa..."], [50, 153, "abbbbbcd"], [51, 152, "abeeeeefec."], [52, 150, "aafeeebbeeefcd"],
  [53, 149, "abbbbeeeeeebffecc"], [54, 149, "fbeeeeeeeeeeeeeffcd"], [55, 149, "feeeeeeeeeeeeeeeefed"], [56, 148, "aeeeggggggeeggggggfed"],
  [57, 148, "deeeggggggeeggggggeee"], [58, 147, "heeeeeeeeggeeeeeeggeee"], [59, 146, "hijeeeeeeeggeeeeeeggeee"], [60, 144, "ggikiijeggggggeeeeggeeeee"],
  [61, 142, "ggddlkkkiiggggggeeeeggeeeee"], [62, 142, "gdgggglkkkeeeeggeeeeggeeeee"], [63, 142, "ggggggggkkkieeggeeeeggeeee"], [64, 143, "ggmmgggnkkkkiggeeeeggeeee"],
  [65, 143, "gmmmggo.nnkkkkgeeeeggee"], [66, 143, "oggggo"], [66, 151, "p.nkkkkkijeeed"], [67, 144, "oooo"],
  [67, 153, "dddllkkihdd"], [68, 152, "gggggggk"], [69, 152, "oggqgggo"], [70, 152, "ogmmmggo"],
  [71, 152, "ogmmmgo"], [72, 152, "mooooo"],];
/** Its stand's place, and the pixels as dots about it: the layer's ground point is (140, 108), and `lift` is where the
 *  stand's own ground point falls, in pixels above the building's. */
const MX = -3.3, MY = .13, LIFT = Math.round((MY + 1.85) * 10 * Math.SQRT1_2);
function car37(_s: Solids, k: number): Dot[] | void {
  if (!out(k)) return;
  return CAR37.flatMap(([py, px, row]) => [...row].flatMap((c, i): Dot[] =>
    c === "." ? [] : [[(px + i + .5 - 140) / 10 - 5 - MX, 0, (108 - py - .5 - LIFT) / (10 * Math.SQRT1_2), INKS[c.charCodeAt(0) - 97]]]));
}

/** The front of station 40's shelter, copied pixel for pixel from roof-40.png as car 37 is: its roof and eave whole, and
 *  its two front posts. The people and car 38 are under it. */
const ROOF_INKS = ["#8b5846", "#8d7165", "#724f40", "#f9cc69", "#e3b347", "#6f0f32", "#e16052", "#c39d63", "#a57c5f", "#9e3443", "#4e0632", "#7c2938", "#c34a48", "#926e83", "#a48976", "#745f99", "#c8c1c8", "#230820", "#4e2c2f", "#30151b", "#3a2532"];
const ROOF: [number, number, string][] = [
  [53, 172, "............abac............"], [54, 172, "............bddc............"], [55, 172, "...........cdddec..........."], [56, 172, "............ceec............"],
  [57, 172, "...........fghijk..........."], [58, 172, "........fflgmggljkkk........"], [59, 172, "....flffgmgmggggljljkkkk...."], [60, 172, "nllfgggggmmgggggglljjjjjkkkn"],
  [61, 172, "nmmggggggmgggggggjljjjjjjlln"], [62, 172, "ngggggggmmgggggggglljjjjjjjn"], [63, 172, "ngggggmmgmggggggggmmlljjjjjn"], [64, 172, "nggggmggmmmmmmmmmmmmjjljjjjn"],
  [65, 172, "ngggmggggmggggggggmgjjjljjjn"], [66, 172, "nggmgggggmggggggggmggjjjljjn"], [67, 172, "ngmggggggmggggggggmgggjjjljn"], [68, 172, "nmgggggggmggggggggmgggjjjjln"],
  [69, 172, "nggggggggmggggggggmggggjjjjn"], [70, 172, "nggggggggmggggggggmgggggjjjn"], [71, 172, "nggggggggmggggggggmggggggjjn"], [72, 172, "nggggggggmggggggggmggggggjjn"],
  [73, 172, "nggggggggmggggggggmgggggggjn"], [74, 172, "nmmmmmmmmmmmmmmmmmmmmmmmmmmn"], [75, 172, "ommmmmmmmmmmmmmmmmmmmmmmmmmn"], [76, 172, "ppqqppppppppppppppppppppqqpp"],
  [77, 174, "rr"], [77, 196, "rr"], [78, 174, "rr"], [78, 196, "rr"],
  [79, 174, "rr"], [79, 196, "rr"], [80, 174, "rr"], [80, 196, "rr"],
  [81, 174, "rr"], [81, 196, "rr"], [82, 174, "rr"], [82, 196, "rr"],
  [83, 174, "rr"], [83, 196, "rr"], [84, 174, "rr"], [84, 196, "rr"],
  [85, 174, "sr"], [85, 196, "rr"], [86, 174, "tt"], [86, 196, "tr"],
  [87, 174, "ts"], [87, 196, "tr"], [88, 174, "ts"], [88, 196, "tr"],
  [89, 174, "ts"], [89, 196, "tr"], [90, 174, "ts"], [90, 196, "tr"],
  [91, 174, "ts"], [91, 196, "ts"], [92, 174, "tu"], [92, 196, "tu"],
  [93, 174, "tt"], [93, 196, "tt"],];
const RY = -.2, ROOF_LIFT = Math.round((RY + 1.85) * 10 * Math.SQRT1_2);
function roof(): Dot[] {
  return ROOF.flatMap(([py, px, row]) => [...row].flatMap((c, i): Dot[] =>
    c === "." ? [] : [[(px + i + .5 - 140) / 10 - 5, 0, (108 - py - .5 - ROOF_LIFT) / (10 * Math.SQRT1_2), ROOF_INKS[c.charCodeAt(0) - 97]]]));
}

export default {
  loop: LOOP,
  when: ["morning", "lunch", "evening"],
  seats: [{ x: 0, y: 0, face: 3 }, { x: -APART, y: 0, face: 0 }],
  least: 2,
  pose,
  stand: [
    { x: CX, y: CY, draw: car },
    { x: MX, y: MY, draw: car37 },
    { needs: "roof-40", x: 0, y: RY, draw: roof },
    // "38!", called out over the eave.
    { x: IN[FRIEND] + .15, y: -.3, draw: (_s: Solids, k: number) => (k >= CAR + 6 && k < CAR + 34 ? bubble(2.75) : []) },
  ],
} satisfies Act;
