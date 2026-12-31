/** A small moment on the toy-block coaster (buildings/round.1): up to the very top, sit, arms up, and whee! off the crest,
 *  over car 37, down onto the 40 side on their bottom, and in under the station's roof to a bump. They creep out, rub it,
 *  and trudge back very slowly, up and over the car, with a sit-down on its roof to get their breath. */
import type { Dot, Solids } from "../../../../../src/life/draw";
import type { Act, Arm, Pose } from "../../../../../src/life/figure";
import { span, swing } from "../../../../../src/life/motion";

const LOOP = 240;
const PIXEL = .1414;
const ease = (k: number, a: number, b: number) => swing(span(k, a, b));
const mix = (a: number, b: number, t: number) => a + (b - a) * t;

/** Places are in pixels of the building's picture (building.png, 280 wide): across from its middle in units, and down to
 *  the row someone's feet are on. */
type At = [x: number, row: number];
/** The seat, as building.json has it. */
const SEAT_X = .6, SEAT: At = [SEAT_X, 67];
/** The top row of the track at x, from building.py: rail(x), and the .4 its cream rail stands above that. */
const track = (x: number): number => 108 - 7.07 * (2.75 + 3.15 * (1 + Math.cos(Math.PI * Math.min(1, Math.abs(x) / 3.8))) / 2 + .4);
const on = (x: number): At => [x, track(x)];

// The frames at which things happen.
const UP = 14, SIT = 22, GO = 38, LAND = 62, BUMP = 82, STAND = 102, RUB = 130, CLIMB = 162, ROOF = 186, ON = 198, DOWN = 214, HOME = 226;

/** Off the crest, clearing the roof of car 37 (row 49), and down past it, short of station 40's roof. */
const CREST = -.2, TOUCH = 2.6, END = 4.6;
function flight(q: number): At {
  const t = q * (.7 + .3 * q), from = track(CREST), drop = track(TOUCH) - from, v = 110;
  return [mix(CREST, TOUCH, t), from - v * t + (drop + v) * t * t];
}
/** Climbing: from a to b with a heave of `high` pixels on the way. */
const heave = (a: At, b: At, t: number, high: number): At => [mix(a[0], b[0], swing(t)), mix(a[1], b[1], swing(t)) - high * Math.sin(Math.PI * t)];

/** Clear of the roof again, where they can be seen to rub it. */
const OUT = 2.7, ROOF_R: At = [2.1, 50], ROOF_L: At = [1.1, 49];

function where(k: number): At {
  if (k < UP) return on(mix(SEAT_X, CREST, ease(k, 2, UP)));
  if (k < GO) return on(CREST - .12 * ease(k, SIT + 6, GO - 4));      // rocks back
  if (k < GO + 4) return on(mix(CREST - .12, CREST, span(k, GO, GO + 4)));
  if (k < LAND) return flight(span(k, GO + 4, LAND));
  if (k < BUMP) { const t = span(k, LAND, BUMP); return on(mix(TOUCH, END, t * (1.5 - .5 * t))); }
  if (k < STAND + 4) return on(END);
  if (k < CLIMB) return on(mix(END, OUT, span(k, STAND + 4, RUB)));
  if (k < ROOF) return heave(on(OUT), ROOF_R, span(k, CLIMB + 6, ROOF), 5);
  if (k < ON) return ROOF_R;
  if (k < DOWN) return [mix(ROOF_R[0], ROOF_L[0], span(k, ON, DOWN)), mix(ROOF_R[1], ROOF_L[1], span(k, ON, DOWN))];
  if (k < HOME) return heave(ROOF_L, SEAT, span(k, DOWN, HOME), 3);
  return SEAT;
}

/** Off the roof of the building their shadow would hang in the air: they are held a little up, and cut off a pixel below. */
const LIFT = .6;
const moved = (k: number) => { const [x, row] = where(k); return { dx: x - SEAT_X, dy: (SEAT[1] - row) / 7.07 }; };

const HANG: Arm[] = [[-1, .05, 0, -.32], [1, .05, 0, -.32]];
const up = (wave = 0): Arm[] => [[-1, .24 + wave, .06, .42], [1, .24 - wave, .06, .42]];
const lap: Arm[] = [[-1, .14, .12, -.22], [1, .14, .12, -.22]];

function doing(k: number): Pose {
  const blink = [8, 9, 96, 97, 101, 192, 193, 232, 233].includes(k);
  // Up to the very top.
  if (k < UP) return { face: k < 2 ? 0 : 3, step: k < 2 ? undefined : Math.floor(k / 3) % 4, blink };
  if (k < SIT) return { face: k < 18 ? 0 : 1, blink: k === 15 };
  // Sits, rocks back, and up go the arms.
  if (k < GO) return { face: 1, sit: true, arms: k < 30 ? lap : up(), lean: -.1 * ease(k, SIT + 6, GO - 4) };
  if (k < LAND) return { face: 1, sit: true, lean: .06, arms: up(.05 * Math.sin((k - GO) * .8)) };
  if (k < BUMP) return { face: 1, sit: true, arms: up(.05 * Math.sin((k - GO) * .8)) };
  if (k < STAND) {
    // Bump! A bounce off the end, arms flung; then very still.
    const t = span(k, BUMP, BUMP + 8), bounce = t < 1 ? .5 * Math.sin(Math.PI * t) : 0;
    return { face: k < 93 ? 1 : 0, sit: true, hop: bounce, blink: blink || (k >= BUMP && k < BUMP + 11), arms: t < 1 ? up(.12) : lap };
  }
  // One hand stays where it hurts.
  const sore: Arm[] = [[-1, .05, -.28, -.22], [1, .05, 0, -.32]];
  if (k < STAND + 4) return { face: 3, blink: true };
  if (k < RUB) return { face: 3, step: Math.floor((k - STAND) / 5) % 4, arms: sore, blink: k % 14 < 4 };
  if (k < CLIMB) {
    // Ow. Both hands behind, rubbing round and round.
    const a = (k - RUB) * .7;
    return { face: 1, lean: .05 * Math.sin(a), hop: .06 * Math.abs(Math.sin(a)), blink: k % 14 < 9, arms: [[-1, .06, -.3 - .08 * Math.cos(a), -.22 + .08 * Math.sin(a)], [1, .06, -.3 + .08 * Math.cos(a), -.22 - .08 * Math.sin(a)]] };
  }
  if (k < CLIMB + 6) return { face: 3, arms: sore, blink: true };
  if (k < ROOF) return { face: 3, step: k % 8 < 4 ? 1 : 3, arms: [[-1, .06, .34, .12], [1, .1, .3, .2]] };
  if (k < ON) return { face: 0, sit: true, arms: lap, blink: k >= ROOF + 3 && k < ROOF + 8 };
  if (k < DOWN) return { face: 3, step: Math.floor((k - ON) / 5) % 4, arms: sore };
  if (k < HOME) return { face: 3, arms: [[-1, .28, 0, .08], [1, .28, 0, .08]] };
  return { face: k < 230 ? 0 : 1, arms: HANG, blink };
}

function pose(_seat: number, k: number): Pose {
  const p = doing(k), { dx, dy } = moved(k), hop = LIFT + (p.hop ?? 0);
  return { ...p, dx, dy: dy - LIFT + PIXEL, hop, sunk: PIXEL };
}

/** The front of station 40's roof, its eave and posts: roof-40.png's own pixels, x 172 to 199, rows 53 to 93. */
const SHELTER = ["............abac............",
  "............bddc............",
  "...........cdddec...........",
  "............ceec............",
  "...........fghijk...........",
  "........fflgmggljkkk........",
  "....flffgmgmggggljljkkkk....",
  "nllfgggggmmgggggglljjjjjkkkn",
  "nmmggggggmgggggggjljjjjjjlln",
  "ngggggggmmgggggggglljjjjjjjn",
  "ngggggmmgmggggggggmmlljjjjjn",
  "nggggmggmmmmmmmmmmmmjjljjjjn",
  "ngggmggggmggggggggmgjjjljjjn",
  "nggmgggggmggggggggmggjjjljjn",
  "ngmggggggmggggggggmgggjjjljn",
  "nmgggggggmggggggggmgggjjjjln",
  "nggggggggmggggggggmggggjjjjn",
  "nggggggggmggggggggmgggggjjjn",
  "nggggggggmggggggggmggggggjjn",
  "nggggggggmggggggggmggggggjjn",
  "nggggggggmggggggggmgggggggjn",
  "nmmmmmmmmmmmmmmmmmmmmmmmmmmn",
  "ommmmmmmmmmmmmmmmmmmmmmmmmmn",
  "ppqqppppppppppppppppppppqqpp",
  "..rr....................rr..",
  "..rr....................rr..",
  "..rr....................rr..",
  "..rr....................rr..",
  "..rr....................rr..",
  "..rr....................rr..",
  "..rr....................rr..",
  "..rr....................rr..",
  "..sr....................rr..",
  "..tt....................tr..",
  "..ts....................tr..",
  "..ts....................tr..",
  "..ts....................tr..",
  "..ts....................tr..",
  "..ts....................ts..",
  "..tu....................tu..",
  "..tt....................tt.."];
const INK: Record<string, string> = { a: "#8b5846", b: "#8d7165", c: "#724f40", d: "#f9cc69", e: "#e3b347", f: "#6f0f32", g: "#e16052", h: "#c39d63", i: "#a57c5f", j: "#9e3443", k: "#4e0632", l: "#7c2938", m: "#c34a48", n: "#926e83", o: "#a48976", p: "#745f99", q: "#c8c1c8", r: "#230820", s: "#4e2c2f", t: "#30151b", u: "#3a2532" };

/** Where that stand is from the seat (nearer us than anyone sliding), and the row of the picture its foot comes to. */
const NEAR = -5, NEAR_X = 4, NEAR_ROW = 102;
function shelter(): Dot[] {
  return SHELTER.flatMap((line, j) => [...line].flatMap((c, i): Dot[] => (c === "." ? [] : [[(i - 13.5) * .1, 0, (NEAR_ROW - 53 - j - .5) * PIXEL, INK[c]]])));
}

const WHITE = "#faf3e0", PALE = "#b0d3db";
function strokes(_s: Solids, k: number): Dot[] {
  const m: Dot[] = [], here = moved(k);
  // A dot so many pixels right of and above the feet of frame j, as seen from where they are now.
  const dot = (j: number, i: number, h: number, c: string) => { const p = moved(j); m.push([p.dx - here.dx + i * .1, 0, p.dy - here.dy + h * PIXEL, c]); };
  // Speed: three soft strokes that trail along the way they have come.
  if (k >= GO + 9 && k < BUMP - 3) for (const [h, from, long, side] of [[4, 2, 4, -7], [9, 3, 5, -9], [14, 2, 3, -7]]) for (let i = 0; i < long * 2; i++) {
    const j = k - from - i / 2;
    dot(Math.max(GO + 4, j), side, h, i < 3 ? WHITE : PALE);
  }
  // The bump: a puff to each side.
  const t = span(k, BUMP, BUMP + 10);
  if (t >= 0 && t < 1) for (const q of [-1, 1]) {
    const i = Math.round(q * (6 + 4 * swing(t)));
    dot(k, i, 0, WHITE); dot(k, i + q, 2 + Math.round(2 * t), PALE); dot(k, i - q, 4 + Math.round(3 * t), WHITE);
    if (t < .6) { dot(k, i + q, 0, WHITE); dot(k, i, 1, WHITE); }
  }
  return m;
}

export default {
  loop: LOOP,
  when: [],
  seats: [{ x: 0, y: 0, face: 1 }],
  least: 1,
  pose,
  stand: [{ x: (k: number) => moved(k).dx, y: (k: number) => moved(k).dy - .05, draw: strokes }, { needs: "roof-40", x: NEAR_X, y: NEAR, draw: shelter }],
} satisfies Act;
