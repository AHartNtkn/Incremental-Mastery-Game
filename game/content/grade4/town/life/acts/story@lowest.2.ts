/** A story on the pencil tower's Story Floor, told to the right of the door. The tale is pictured in a little cloud
 *  above the teller: a long yellow pencil goes into a red sharpener, and at every turn of the teller's fist it gets
 *  shorter, curls of shaving dropping to the floor. The listeners edge in. At the stub everyone grabs their own head.
 *  "But!" A new point grows, long and shining, and they flop back with relief and clap.
 *
 *  Seat 0 is building.json's `at`; the teller takes a few steps right to leave the door clear, and back at the end. */
import type { Dot, Solids } from "../../../../../src/life/draw";
import type { Act, Arm, Body, Face, Hold, Pose } from "../../../../../src/life/figure";
import { mod, smooth, span } from "../../../../../src/life/motion";
import { line, px, spot, type Spot } from "../../../../../src/life/pixels";

const LOOP = 384;
const STEP = 1.2;   // how far right the teller goes
const SEATS: { x: number; y: number; face: Face }[] = [{ x: 0, y: 0, face: 0 }, { x: -1.8, y: -.7, face: 1 }, { x: -2.55, y: .85, face: 1 }, { x: -3.3, y: -.7, face: 1 }];
/** The four turns of the sharpener, and how long the pencil is, in pixels, before the first and after each. */
const TURNS = [[62, 90], [100, 128], [138, 166], [180, 212]], LENGTH = [20, 16, 12, 8, 4];
const GASP = 222, GROW = 270, RELIEF = 296, CLAP = 322, END = 354;

const ease = (k: number, a: number, b: number) => smooth(span(k, a, b));
const mix = (a: number, b: number, t: number) => a + (b - a) * t;
const within = (k: number, a: number, b: number) => k >= a && k < b;
const turning = (k: number) => TURNS.some(([a, b]) => within(k, a, b));

// ---- the cloud and what is in it, by column (from its middle) and row (up from its foot)
const EDGE = "#8b7cac", CLOUD = "#faf3e0", INK = "#3a2532", CURL = "#e4bd83", RED = "#c34a48";
/** Above the teller's feet: clear of the tallest head. */
const FOOT = 21;
function cloud(cx: number, cy: number, rx: number, ry: number): Dot[] {
  // An oval with a scalloped rim.
  const bumps: [number, number][] = Array.from({ length: 11 }, (_, i) => [rx * .82 * Math.cos(i / 11 * 2 * Math.PI), ry * .7 * Math.sin(i / 11 * 2 * Math.PI)]);
  const br = ry * .42;
  const inside = (x: number, y: number) => (x / (rx * .86)) ** 2 + (y / (ry * .76)) ** 2 <= 1 || bumps.some(([a, b]) => (x - a) ** 2 + (y - b) ** 2 <= br * br);
  const dots: Dot[] = [];
  for (let x = -rx - 3; x <= rx + 3; x++) for (let y = -ry - 3; y <= ry + 3; y++) {
    if (!inside(x, y)) continue;
    const rim = !(inside(x - 1, y) && inside(x + 1, y) && inside(x, y - 1) && inside(x, y + 1));
    dots.push(px(cx + x, cy + y, rim ? EDGE : CLOUD));
  }
  return dots;
}

/** A pencil lying level from its left end x0 to its right end x1, five high: eraser and band at the right, and at the
 *  left a sharp point where it has one. */
function pencil(x0: number, x1: number, y: number, point: boolean): Dot[] {
  const dots: Dot[] = [], put = (x: number, r: number, c: string) => dots.push(px(x, y + r, c));
  for (let x = x0; x <= x1; x++) {
    const i = x - x0, end = x1 - x;
    const h = point && i < 6 ? [0, 0, 1, 1, 2, 2][i] : 2;   // half the height inside the outline
    for (let r = -h; r <= h; r++) {
      let c = r > 0 ? "#ffeea2" : r < 0 ? "#e3b347" : "#f9cc69";
      if (end < 3) c = r > 0 ? "#eeada4" : "#e16052";
      else if (end < 5) c = r > 0 ? "#e6e3e3" : "#8b7cac";
      else if (point && i < 6) c = i < 2 ? INK : r > 0 ? "#e9dabc" : "#d7ae76";
      put(x, r, c);
    }
    put(x, h + 1, INK); put(x, -h - 1, INK);
  }
  for (let r = -2; r <= 2; r++) { put(x1 + 1, r, INK); if (!point) put(x0 - 1, r, INK); }
  if (point) put(x0 - 1, 0, INK);
  return dots;
}

/** The sharpener, its right side at x: a red block with a steel blade, whose glint goes round as it turns. */
function sharpener(x: number, y: number, k: number): Dot[] {
  const dots: Dot[] = [], twist = turning(k) ? mod(Math.floor(k / 4), 4) : 0;
  for (let i = 0; i < 7; i++) for (let j = -5; j <= 5; j++) {
    if ((i === 0 || i === 6) && Math.abs(j) === 5) continue;
    const rim = i === 0 || i === 6 || Math.abs(j) === 5;
    let c = rim ? "#4e0632" : mod(j - twist * 2 + i, 8) < 2 ? "#eeada4" : j > 1 ? "#e16052" : RED;
    if (!rim && i >= 2 && i <= 4 && Math.abs(j) <= 1) c = j === 0 ? "#8b7cac" : "#e6e3e3";
    dots.push(px(x - 6 + i, y + j, c));
  }
  return dots;
}

/** A curl of shaving: a little ring with a red edge, seen turning as it drops. */
const CURLS = [[".rr.", "w..r", "w...", ".ww."], [".ww.", "w..w", "r..w", ".rr."]];
const curl = (x: number, y: number, which: number): Dot[] => CURLS[which].flatMap((row, j) => [...row].flatMap((q, i): Dot[] => (q === "." ? [] : [px(x + i, y + 3 - j, q === "r" ? RED : "#c39d63")])));
/** When each curl leaves the sharpener. */
const DROPS = TURNS.flatMap(([a]) => [a + 4, a + 14, a + 24]);

const SPARK = (x: number, y: number, r: number): Dot[] => [px(x, y, "#ffffff"), ...[[1, 0], [-1, 0], [0, 1], [0, -1]].flatMap(([a, b]) => Array.from({ length: r }, (_, i) => px(x + a * (i + 1), y + b * (i + 1), "#e3b347")))];

function tale(_s: Solids, k: number): Dot[] {
  if (k < 30 || k >= END + 8) return [];
  const size = k < 34 || k >= END + 4 ? .35 : k < 38 || k >= END ? .7 : 1, mid = FOOT + 10;
  const dots: Dot[] = [];
  // Two puffs lead up to it from the teller.
  for (const [c, r, s] of [[-17, FOOT - 1, 1], [-14, FOOT + 1, 2]] as const) if (k >= 28 + 3 * s && k < END + 4) dots.push(...cloud(c, r, s, s));
  dots.push(...cloud(0, mid, Math.round(17 * size), Math.round(10 * size)));
  if (size === 1) {
    // The pencil: it loses a bit at every turn.
    let long = LENGTH[0];
    TURNS.forEach(([a, b], i) => { if (k >= a) long = Math.round(mix(LENGTH[i], LENGTH[i + 1], span(Math.min(k, b), a, b))); });
    const shake = within(k, GASP, GROW - 12) && mod(Math.floor(k / 4), 2) ? 1 : 0;
    if (k < GROW) {
      const x0 = k < TURNS[0][0] - 8 ? -10 : -5, x1 = x0 + long;
      // The stub is left alone in the middle of the cloud.
      const slide = Math.round(ease(k, TURNS[3][1], TURNS[3][1] + 10) * 4);
      dots.push(...pencil(x0 - (k >= TURNS[3][1] ? slide : 0) + shake, x1 - (k >= TURNS[3][1] ? slide : 0) + shake, mid, k < TURNS[0][0] - 8));
      if (within(k, 46, TURNS[3][1] + 8)) {
        const away = Math.round(8 * (1 - ease(k, 46, 56)) + 5 * ease(k, TURNS[3][1], TURNS[3][1] + 8));
        dots.push(...sharpener(x0 - (k < TURNS[0][0] - 8 ? 1 : -1) - away, mid, k));
      }
    } else {
      const g = ease(k, GROW, GROW + 24), x0 = Math.round(mix(-9, -14, g)), x1 = Math.round(mix(-5, 13, g));
      dots.push(...pencil(x0, x1, mid, g > .25));
      for (const [at, x, y, last] of [[GROW + 22, -14, 4, 16], [GROW + 30, -2, 3, 14], [GROW + 38, 10, -4, 14], [CLAP + 6, -12, -4, 16]] as const) {
        const t = k - at;
        if (t >= 0 && t < last) dots.push(...SPARK(x, mid + y, t < 4 || t >= last - 4 ? 1 : 2));
      }
    }
  }
  // Curls drop from the sharpener to the floor and lie there until the story is put away.
  DROPS.forEach((at, i) => {
    const t = k - at;
    if (t < 0 || k >= END) return;
    const fall = Math.min(1, t / 28), x = -11 + Math.round([-3, 3, 0][i % 3] * fall + 1.5 * Math.sin(fall * 7 + i) * (1 - fall));
    const y = Math.round(mix(mid - 9, [0, 0, 1][i % 3] + (i > 8 ? 1 : 0), fall * fall * .4 + fall * .6));
    dots.push(...curl(x, y, fall < 1 ? mod(Math.floor(t / 5) + i, 2) : i % 2));
  });
  return dots;
}

// ---- the people
const DOWN: Arm = [-1, .12, 0, -.32], DOWN2: Arm = [1, .12, 0, -.32];
const move = (a: Arm, b: Arm, t: number): Arm => [b[0], mix(a[1], b[1], t), mix(a[2], b[2], t), mix(a[3], b[3], t)];
const BOTH = (out: number, forward: number, up: number): Arm[] => [[-1, out, forward, up], [1, out, forward, up]];
/** No arm to be seen, only where its shoulder is, for the arms drawn by hand. */
const BARE = BOTH(0, 0, 0);
/** Both hands to one's own head, elbows stuck well out and mouth open: `t` of the way up there. */
const grab = (t: number): Hold => (_s: Solids, p: Body, hands) => {
  const dots: Dot[] = [], eye = p.eyeline;
  if (eye === undefined) return dots;
  const [mid, row] = spot([0, 0, eye + (p.pose.hop ?? 0)]);
  if (t > .5) for (const [a, b] of [[-1, -3], [0, -3], [-1, -4], [0, -4]]) dots.push(px(mid + a, row + b, INK, -.6));
  hands.forEach((at, i) => {
    const q = i ? 1 : -1, [c, r] = spot([at[0], at[1], at[2] + (p.pose.hop ?? 0)]);
    const elbow: Spot = [c + q * Math.round(mix(2, 5, t)), Math.round(mix(r - 2, (r + row) / 2, t))];
    const end: Spot = [Math.round(mix(c + q * 2, mid + (q < 0 ? -4 : 3), t)), Math.round(mix(r - 4, row + 4, t))];
    for (const [a, b] of [...line([c, r], elbow), ...line(elbow, end)]) dots.push(px(a, b, INK, -.6));
    for (const [a, b] of [[0, 0], [1, 0], [0, 1], [1, 1]]) dots.push(px(end[0] + a, end[1] + b, "#38343f", -.6));
  });
  return dots;
};
/** A little puff of "phew" drifting off a head. */
const PUFF = [".ee.", "ewwe", ".ee."];
const phew = (age: number): Hold => (_s, p) => {
  if (age < 0 || age >= 20 || p.eyeline === undefined) return [];
  const [c, r] = spot([0, 0, p.eyeline]), x = c - 9 - Math.floor(age / 6), y = r + 5 + Math.floor(age / 4);
  return PUFF.flatMap((row, j) => [...row].flatMap((q, i): Dot[] => (q === "." ? [] : [px(x + i, y - j, q === "e" ? EDGE : CLOUD, -.6)])));
};
const clap = (k: number): Arm[] => BOTH(mod(k, 8) < 4 ? -.3 : -.06, .3, .02);

function teller(k: number): Pose {
  const p: Pose = { face: 0, arms: [DOWN, DOWN2], blink: within(k, 24, 26) || within(k, 96, 98) || within(k, 172, 174) || within(k, 376, 378) };
  p.dx = STEP * (ease(k, 2, 22) - ease(k, 360, 380));
  if (within(k, 2, 22) || within(k, 360, 380)) return { ...p, face: k < 100 ? 1 : 3, step: Math.floor(k / 3) % 4 };
  if (k < 44) {
    // "Once there was a pencil..."
    p.arms = [DOWN, move(DOWN2, [1, .3, .05, .4], ease(k, 26, 34))];
  } else if (k < TURNS[3][1] + 6) {
    // One fist holds it, the other goes round and round.
    const t = ease(k, 46, 56), a = 2 * Math.PI * TURNS.reduce((n, [from, to]) => n + Math.min(Math.max(k - from, 0), to - from), 0) / 14;
    p.arms = [move(DOWN, [-1, -.22, .3, -.02], t), move(DOWN2, [1, -.12 + .16 * Math.cos(a), .32, .04 + .16 * Math.sin(a)], t)];
    if (turning(k)) p.lean = .03 * Math.sin(a);
    if (k >= TURNS[3][0]) p.blink = true;   // eyes screwed up for the worst of it
  } else if (k < 260) {
    if (k >= GASP - 6) Object.assign(p, { arms: BARE, hold: grab(ease(k, GASP - 6, GASP + 2)) });
    p.hop = within(k, GASP, GASP + 8) ? .15 * Math.sin(Math.PI * span(k, GASP, GASP + 8)) : 0;
  } else if (k < GROW + 30) {
    // "But then!" and up goes a hand with the growing point.
    const t = ease(k, 260, 268);
    p.arms = [DOWN, move(DOWN2, [1, .25, .05, .46], t)];
    p.hop = within(k, GROW, GROW + 10) ? .2 * Math.sin(Math.PI * span(k, GROW, GROW + 10)) : 0;
  } else if (k < 338) {
    // ...and lived happily.
    const t = ease(k, GROW + 30, GROW + 38);
    p.arms = [move(DOWN, [-1, -.3, .22, -.08], t), move([1, .25, .05, .46], [1, .3, 0, .1], t)];
    p.blink = within(k, 308, 318);
  } else {
    const t = ease(k, 338, 344) * (1 - ease(k, 350, 358));
    p.arms = [move(DOWN, [-1, .3, .1, 0], t), move(DOWN2, [1, .3, .1, 0], t)];
    p.sunk = .18 * t; p.blink = t > .5;   // a small bow
  }
  return p;
}

function listener(i: number, k: number): Pose {
  const lag = 3 * (i - 1), blink = mod(k + [0, 0, 17, 31][i], 56);
  const p: Pose = { face: 1, arms: [DOWN, DOWN2], blink: blink < 2 };
  if (k < 14 + lag || k >= 366 + lag) return { ...p, face: k < 100 ? 1 : 0 };
  p.sit = true;
  // Edging in, turn by turn.
  const near = TURNS.reduce((n, [a]) => n + ease(k, a + lag, a + 14 + lag), 0) / 4;
  p.dx = .3 * near;
  const worry = ease(k, TURNS[2][0] + lag, TURNS[2][0] + 10 + lag);
  p.arms = [move(DOWN, [-1, -.2, .26, .12], worry), move(DOWN2, [1, -.2, .26, .12], worry)];
  const gasp = GASP - 4 + lag;
  if (k >= gasp) {
    p.face = 0;
    Object.assign(p, { arms: BARE, hold: grab(ease(k, gasp, gasp + 7)) });
    p.hop = within(k, gasp, gasp + 9) ? .2 * Math.sin(Math.PI * span(k, gasp, gasp + 9)) : 0;
    p.blink = within(k, 250, 253);
  }
  // Peeking up at the cloud as it grows.
  if (within(k, GROW + 4 + lag, RELIEF + lag)) p.blink = false;
  if (k >= RELIEF + lag) {
    // Phew: over they flop, eyes shut, arms anyhow.
    const t = ease(k, RELIEF + lag, RELIEF + 10 + lag), back = 1 - ease(k, CLAP - 2 + lag, CLAP + 8 + lag);
    p.arms = BOTH(mix(.12, .5, t), 0, mix(-.32, .1, t));
    p.hold = phew(k - RELIEF - 6 - lag);

    p.lean = -.15 * t * back;
    p.dx = .3 - .55 * t * back - .3 * (1 - back);
    // Rocked right back, with a little bounce as they land.
    p.dy = .4 * t * back;
    p.hop = within(k, RELIEF + 6 + lag, RELIEF + 14 + lag) ? .15 * Math.sin(Math.PI * span(k, RELIEF + 6 + lag, RELIEF + 14 + lag)) : 0;
    p.blink = t > .5 && back > .5;
  }
  if (k >= CLAP + 6 + lag) {
    p.dx = 0;
    p.arms = k < 350 ? clap(k + lag) : [DOWN, DOWN2];
    p.blink = within(k, 334 + lag, 340 + lag);
  } else if (k >= RELIEF + lag) p.dx = (p.dx ?? 0) * (1 - ease(k, CLAP - 2 + lag, CLAP + 6 + lag));
  return p;
}

export default {
  loop: LOOP,
  when: ["lunch", "evening"],
  seats: SEATS,
  least: 2,
  pose: (i, k) => (i === 0 ? teller(k) : listener(i, k)),
  stand: [{ x: STEP + 1.9, y: -.3, draw: tale }],
} satisfies Act;
