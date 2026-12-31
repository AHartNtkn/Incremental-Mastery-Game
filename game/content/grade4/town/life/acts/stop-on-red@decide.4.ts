/** A small moment at the station decide.4: someone is a train. Elbows going round like the rods of wheels, puffs of steam
 *  from the top of the head, they chug along under the lamps from the left. The first glows green, on; the second, on. At
 *  the red one they brake, sparks at their feet, and stop in mid-step on one leg. The lamp glows on. A wobble, a longer
 *  wobble, eyes sliding up to the lamp, sweat... then on the very tips of their toes, holding their breath, they sneak
 *  past it backwards; and once past, a triumphant toot and off. They stroll back and look up at the lamp again. */
import type { Dot, Solids } from "../../../../../src/life/draw";
import type { Act, Arm, Body, Hold, Pose } from "../../../../../src/life/figure";
import { mod, span, swing } from "../../../../../src/life/motion";
import { C45, line, px, type Spot } from "../../../../../src/life/pixels";

const LOOP = 300;
/** The frames at which things happen. */
const SET = 6, OUT = 34, GO = 42, BRAKE = 90, STOP = 98, WOBBLE = 110, AGAIN = 132, SNEAK = 168, PAST = 216, TOOT = 228, OFF = 240, GONE = 256, HOME = 262, BACK = 286;

const mix = (a: number, b: number, t: number) => a + (b - a) * t;
const ease = (k: number, a: number, b: number) => swing(span(k, a, b));
const within = (k: number, a: number, b: number) => k >= a && k < b;

// Where they are along the front, in the building's units. The seat is building.json's `at`, [1.7, -1].
const SEAT = 1.7, LEFT = -3.2, RED = .85, PASSED = 2.9, END = 3.9;
/** How much nearer us than the seat they go, so that the lamps show over their heads. */
const FRONT = -.5;

function x(k: number) {
  if (k < SET) return SEAT;
  if (k < GO) return mix(SEAT, LEFT, ease(k, SET, OUT));
  // A gentle start, a steady chug, and the last of it in a skid.
  if (k < BRAKE) return mix(LEFT, RED - .35, .65 * span(k, GO, BRAKE) + .35 * ease(k, GO, BRAKE));
  if (k < SNEAK) return mix(RED - .35, RED, Math.sin(Math.PI / 2 * Math.min(1, span(k, BRAKE, STOP))));
  if (k < OFF) return mix(RED, PASSED, span(k, SNEAK, PAST));
  if (k < HOME) return mix(PASSED, END, ease(k, OFF, GONE));
  return mix(END, SEAT, ease(k, HOME, BACK));
}
const y = (k: number) => FRONT * (ease(k, SET, OUT) - ease(k, HOME, BACK));

// ---- Little things about them, in pixels from where their feet stand. ----

const WHITE = "#faf3e0", PALE = "#b0d3db", INK = "#2b2140", SPARK = "#ffeea2", HOT = "#f4964c", BLUE = "#7bb4e0", DEEP = "#3d6db5";

/** A round puff of steam, pale beneath. */
const puff = (c: number, r: number, size: number): Dot[] => {
  const dots: Dot[] = [];
  for (let i = -size; i <= size; i++) for (let j = -size; j <= size; j++)
    if (i * i + j * j <= size * size + (size > 1 ? 1 : 0)) dots.push(px(c + i, r + j, j < 0 || i === size ? PALE : WHITE));
  return dots;
};

/** The frames at which a puff of steam leaves their head. */
const PUFFS = [36, 44, 53, 62, 71, 80, 89, 242, 249];

function extras(k: number, hop: number): Hold {
  return (s: Solids, p: Body) => {
    const top = Math.round(Math.max(...s.list.map((q) => q.hi[2])) * 10 * C45) + 1;
    const eye = Math.round((p.eyeline ?? 1.4) * 10 * C45);
    const dots: Dot[] = [];
    // Steam, left behind where it came out, rising and thinning.
    for (const b of PUFFS) {
      const a = k - b;
      if (a < 0 || a >= 18) continue;
      dots.push(...puff(Math.round((x(b) - x(k)) * 10) - 1, top + 2 + Math.round(a * .3), a < 3 ? 1 : a < 11 ? 2 : a < 15 ? 1 : 0));
    }
    // Sparks from under their front foot as they brake.
    if (within(k, BRAKE, STOP + 3)) for (let i = 0; i < 5; i++) {
      const t = mod(k - BRAKE + i * 2, 6), c = 5 + t + (i % 2), r = Math.round((i % 3) * t * .5);
      dots.push(px(c, r, SPARK), px(c - 1, r, HOT), px(c - 9 - 2 * t, r, t < 3 ? SPARK : HOT));
    }
    // Sweat: drops that start beside their eyes and run down, one and then another, more as it goes on.
    for (const [from, side] of [[118, -1], [140, 1], [150, -1], [158, 1], [180, 1]] as const) {
      const t = k - from;
      if (t < 0 || t >= 14) continue;
      const c = side * (7 + (t > 8 ? 1 : 0)), r = eye + 4 - Math.round(t * t / 24);
      dots.push(px(c, r + 1, WHITE), px(c, r, BLUE), px(c + side, r, BLUE), px(c, r - 1, DEEP), px(c + side, r - 1, DEEP));
    }
    // Phew: the breath they held, all out at once.
    for (const late of [0, 4]) {
      const t = k - PAST - 2 - late;
      if (t >= 0 && t < 10) dots.push(...puff(-7 - t, eye - 3, t < 3 ? 1 : t < 7 ? 2 : 1));
    }
    // Toot! A tall burst of steam, and strokes of sound about it.
    if (within(k, TOOT, OFF)) {
      const t = k - TOOT;
      dots.push(...puff(0, top + 2, 1), ...(t > 1 ? puff(-1, top + 5, 2) : []), ...(t > 3 ? puff(1, top + 9, 3) : []));
      if (t > 2 && t < 11) for (const q of [-1, 1]) for (const [a, b] of [[[6, 0], [9, 0]], [[6, 4], [8, 6]], [[6, -4], [8, -6]]] as [Spot, Spot][]) {
        const at = line([q * a[0], top + a[1]], [q * b[0], top + b[1]]);
        dots.push(...at.map(([c, r]) => px(c, r - 1, INK)), ...at.map(([c, r]) => px(c, r, SPARK)));
      }
    }
    // On the very tips of their toes: two thin points from the lifted feet down to the ground.
    if (hop > .2 && Array.isArray(p.pose.legs)) {
      const low = Math.round(hop * 10 * C45);
      for (const [, forward, up] of p.pose.legs) if (!up) for (let r = -low; r <= 0; r++) dots.push(px(-Math.round(forward * 10) - 2, r, "#38343f"), ...(r > -low ? [px(-Math.round(forward * 10) - 1, r, "#38343f")] : []));
    }
    return dots;
  };
}

// ---- What they do. ----

/** Elbows like the rods of wheels: the hands go round and round, one a quarter turn behind the other. */
function rods(turn: number): Arm[] {
  return ([-1, 1] as const).map((q): Arm => {
    const a = turn + (q > 0 ? Math.PI / 2 : 0);
    return [q, .08, .24 + .18 * Math.cos(a), -.08 + .17 * Math.sin(a)];
  });
}
const hang: Arm[] = [[-1, .08, 0, -.34], [1, .08, 0, -.34]];

function doing(k: number): Pose {
  const blink = [2, 3, 37, 38, 104, 105, 292, 293].includes(k);
  if (k < SET) return { face: 2, arms: hang, blink };
  if (k < OUT) return { face: 3, step: Math.floor((k - SET) / 3) % 4, arms: hang };
  // Getting up steam.
  if (k < GO) return { face: 1, arms: rods(0), blink };
  if (k < BRAKE) return { face: 1, step: Math.floor((k - GO) / 4) % 4, arms: rods(-(k - GO) * Math.PI / 8) };
  // Brakes! Thrown back, front foot dug in.
  if (k < STOP) return { face: 1, lean: -.13, legs: [[0, .42, 0], [0, -.06, 0]], arms: [[-1, .15, -.2, .25], [1, .15, -.2, .25]] };
  if (k < SNEAK) {
    // Stopped dead in mid-step, turned to us, one leg in the air and the rods where they were.
    const stuck: Arm[] = [[-1, .3, .05, .1], [1, .3, .05, -.14]];
    const one = within(k, WOBBLE, WOBBLE + 16) ? Math.sin((k - WOBBLE) * Math.PI / 8) * .11 : 0;
    const two = within(k, AGAIN, SNEAK - 4) ? Math.sin((k - AGAIN) * Math.PI / 7) * .15 * Math.sin(Math.PI * span(k, AGAIN - 6, SNEAK - 2)) : 0;
    const w = one + two, wave = w * 2.2;
    const arms: Arm[] = w ? [[-1, .4, 0, .05 + wave], [1, .4, 0, .05 - wave]] : stuck;
    // The eyes slide to the lamp, up and to the right, come back, and go again to stay.
    const sly = within(k, 114, 124) || k >= 130;
    return { face: 0, lean: w, legs: [[0, 0, 0], [.3 + w, .1, .34]], arms, look: sly ? [1, 1] : [0, 0], blink: within(k, 104, 106) || within(k, 160, 163) };
  }
  // On tiptoe, facing where they came from, past it backwards: small slow steps, elbows tucked in, not a breath.
  if (k < PAST) {
    const beat = Math.floor((k - SNEAK) / 6) % 4;
    const legs: [number, number, number][] = beat === 0 ? [[0, .2, 0], [0, -.16, 0]] : beat === 1 ? [[0, .04, 0], [0, .06, .2]] : beat === 2 ? [[0, -.16, 0], [0, .2, 0]] : [[0, .06, .2], [0, .04, 0]];
    return { face: 3, hop: .42 + (beat % 2 ? .06 : 0), legs, arms: [[-1, .1, .2, .12], [1, .1, .2, .12]], look: [-1, 0] };
  }
  // Past! Let it all out, then pull the whistle.
  if (k < TOOT) return { face: 0, arms: hang, blink: k < TOOT - 3 };
  if (k < OFF) {
    const pull = ease(k, TOOT, TOOT + 3) - ease(k, TOOT + 7, OFF);
    return { face: 0, hop: .2 * Math.sin(Math.PI * span(k, TOOT, TOOT + 8)) * (k < TOOT + 8 ? 1 : 0), arms: [[-1, .12, 0, -.3], [1, .22, .05, .4 - .3 * pull]] };
  }
  if (k < GONE) return { face: 1, step: Math.floor((k - OFF) / 3) % 4, arms: rods(-(k - OFF) * Math.PI / 6) };
  if (k < HOME) return { face: 1, arms: hang };
  if (k < BACK) return { face: 3, step: Math.floor((k - HOME) / 3) % 4, arms: hang };
  return { face: 2, arms: hang };
}

function pose(_seat: number, k: number): Pose {
  const p = doing(k);
  return { ...p, dx: x(k) - SEAT, dy: y(k), hold: extras(k, p.hop ?? 0) };
}

// ---- The lamps, drawn over themselves (building.py, green-lights.py): their faces pixel for pixel. ----

/** The face of a lamp, a row from the top down: the first and last column from its middle. */
const FACE: [number, number][] = [[-2, 1], [-3, 3], [-4, 4], [-4, 4], [-4, 4], [-4, 3], [-3, 2]];
/** The face's top row, counted up from the building's front at the ground, and its middle's row. */
const TOP = 18, MID = 15;
/** Each lamp's middle column, from the red one's. */
const LAMPS = [-32, -16, 0];

/** A lamp alight: its face bright, with a shine. */
const lit = (at: number, main: string, shine: string, shade: string): Dot[] => [
  ...FACE.flatMap(([a, b], j) => Array.from({ length: b - a + 1 }, (_, i) => px(at + a + i, TOP - j, i === b - a && j > 1 ? shade : main))),
  ...([[-2, 1], [-1, 1], [-2, 2]] as Spot[]).map(([c, r]) => px(at + c, TOP - r, shine)),
];
/** Short strokes all round it, `far` pixels further out. */
const glow = (at: number, colour: string, far: number): Dot[] => [0, 45, 90, 135, 180].flatMap((a) => {
  const to = (d: number): Spot => [at + Math.round(d * Math.cos(a * Math.PI / 180)), MID + Math.round(d * Math.sin(a * Math.PI / 180))];
  return line(to(7 + far), to(8 + far)).map(([c, r]) => px(c, r, colour));
});

function lamps(_s: Solids, k: number): Dot[] {
  const dots: Dot[] = [], col = (x(k) - SEAT) * 10;
  // Each green one comes on as the train gets to it, and stays on until the train has left.
  for (const at of LAMPS.slice(0, 2)) {
    let on = GO;
    while (on < BRAKE && (x(on) - SEAT) * 10 < at - 9) on++;
    if (k < on || k >= GONE || col < at - 9) continue;
    dots.push(...lit(at, "#88ba5d", SPARK, "#72a759"), ...glow(at, SPARK, k < on + 4 ? 1 : 0));
  }
  // The red one glows on and on, swelling slowly.
  if (k >= BRAKE - 6 && k < GONE) {
    const swell = mod(k - BRAKE + 6, 18) < 9;
    dots.push(...lit(LAMPS[2], swell ? "#f4964c" : "#e16052", SPARK, "#c34a48"), ...glow(LAMPS[2], swell ? SPARK : "#f9cc69", swell ? 1 : 0));
  }
  return dots;
}

export default {
  loop: LOOP,
  when: [],
  seats: [{ x: 0, y: 0, face: 2 }],
  least: 1,
  pose,
  // On the building's front, behind them: the seat is one unit before it.
  stand: [{ x: 0, y: 1, draw: lamps }],
} satisfies Act;
