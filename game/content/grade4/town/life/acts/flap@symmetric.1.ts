/** A small moment on the lawn of the butterfly house symmetric.1: someone gazes up at its wings, has an idea, unfolds a
 *  pair of paper wings (the same on both sides), puts them on and flaps round a little circle. A hop; a bigger hop; and
 *  there they hang, far longer than anyone should. They look down, float softly down on to their seat, check one wing and
 *  then the other, try one tiny flap more, and, content, take them off and fold them away. */
import { draw, type Dot } from "../../../../../src/life/draw";
import { SIZE, type Act, type Arm, type Hold, type Pose } from "../../../../../src/life/figure";
import { mod, smooth, span, swing } from "../../../../../src/life/motion";
import { px, stamp } from "../../../../../src/life/pixels";

const LOOP = 288;
const ease = (k: number, a: number, b: number) => swing(span(k, a, b));
const bump = (k: number, a: number, b: number, c: number, d: number) => ease(k, a, b) - ease(k, c, d);
const within = (k: number, a: number, b: number) => k >= a && k < b;

/** The frames at which things happen. */
const LOOK = 10, IDEA = 40, OUT = 58, OPEN = 68, ON = 90, RUN = 108, ROUND = 172, HOP = 178, LEAP = 196, HANG = 206,
  DOWN = 234, LAND = 246, CHECK = 250, TINY = 264, OFF = 272;

// ---- The paper wings. ----

const BIG = 1.15;
const RIM = "#461c7a", ORANGE = "#f4964c", SUN = "#f9cc69", TEAL = "#54a89f", CREAM = "#faf3e0", FOLD = "#c34a48";

/** The colour of the right-hand wing u pixels out from its root and v above it, or none. */
function paper(x: number, y: number): string | undefined {
  const u = x / BIG, v = y / BIG;
  const upper = ((u - 4.6) / 5) ** 2 + ((v - 3.4 - .25 * (u - 4.6)) / 3.9) ** 2;
  const lower = ((u - 3.4) / 3.7) ** 2 + ((v + 2.6 + .2 * (u - 3.4)) / 3.1) ** 2;
  const root = u >= 0 && u < 2 && v > -3 && v < 3;
  if (u < 0 || (upper > 1 && lower > 1 && !root)) return;
  if ((u - 6) ** 2 + (v - 4.4) ** 2 < 3) return (u - 6) ** 2 + (v - 4.4) ** 2 < .8 ? CREAM : SUN;
  if ((u - 3.8) ** 2 + (v + 3) ** 2 < 1.7) return CREAM;
  return upper <= 1 ? ORANGE : TEAL;
}

/** One wing, its root at column c and row r, reaching toward `side`; `wide` squeezes it (a wing turned from us) and
 *  `flap` -1 to 1 lowers or raises its tip. */
function wing(c: number, r: number, side: -1 | 1, wide: number, flap: number): Map<string, [number, number, string]> {
  const at = new Map<string, [number, number, string]>(), across = Math.max(.18, wide * (1 - .2 * Math.abs(flap)));
  for (let i = 0; i < 14; i++) for (let j = -14; j < 19; j++) {
    const u = (i + .5) / across, col = side > 0 ? c + i : c - 1 - i;
    const colour = paper(u, j + .5 - flap * .5 * u);
    if (colour) at.set(`${col},${r + j}`, [col, r + j, colour]);
  }
  // Its cut edge.
  for (const q of at.values()) {
    const [x, y] = q;
    if ([[1, 0], [-1, 0], [0, 1], [0, -1]].some(([a, b]) => !at.has(`${x + a},${y + b}`))) q[2] = RIM;
  }
  return at;
}

type Wings = {
  /** Where: on their back, or held; and so many pixels up from the usual place for that. */ worn: boolean; dy?: number;
  /** 0 folded shut, 1 wide open. */ open?: number;
  /** The wings' tips, -1 to 1, left and right. */ flap: [number, number];
  /** A shine on one of them. */ shine?: -1 | 1;
};

/** What is drawn in the hands (or on the back) at frame k. */
function wings(k: number): Wings | undefined {
  if (k < OUT || k >= LOOP - 2) return;
  const beat = flapping(k);
  if (k < ON) {
    // Held up in front, folded; opened out; and swung up over their head.
    const over = ease(k, ON - 12, ON);
    return { worn: false, dy: Math.round(-5 * (1 - ease(k, OUT, OUT + 7)) + 12 * over), open: ease(k, OPEN, OPEN + 10), flap: [0, 0] };
  }
  if (k < OFF) {
    const settle = 1 - ease(k, ON, ON + 8);
    return { worn: true, dy: Math.round(9 * settle), flap: [beat[0], beat[1]], shine: within(k, CHECK + 2, CHECK + 7) ? -1 : within(k, CHECK + 9, CHECK + 14) ? 1 : undefined };
  }
  // Off over their head, folded in half, and tucked away.
  const down = ease(k, OFF, OFF + 5);
  return { worn: false, dy: Math.round(10 * (1 - down) - 6 * ease(k, OFF + 10, LOOP - 2)), open: 1 - ease(k, OFF + 4, OFF + 11), flap: [0, 0] };
}

/** How the wings beat at frame k: left and right. Arms go with them. */
function flapping(k: number): [number, number] {
  const wave = (from: number, period: number) => Math.sin(2 * Math.PI * (k - from) / period);
  let f = 0;
  if (within(k, ON + 8, RUN)) f = .9 * wave(ON + 8, 18);                                 // trying them out
  else if (within(k, RUN, ROUND)) f = .9 * wave(RUN, 16);
  else if (within(k, HOP, LEAP - 6)) f = .9 * wave(HOP, 14);
  else if (within(k, LEAP, HANG + 16)) f = .9 * wave(LEAP, 16) * (1 - ease(k, HANG + 8, HANG + 16));
  else if (within(k, HANG + 16, DOWN)) f = .5 * ease(k, HANG + 16, HANG + 22);
  else if (within(k, DOWN, LAND)) f = .7 - .2 * wave(DOWN, 12);                          // parachute
  else if (within(k, LAND, CHECK)) f = .7 * (1 - ease(k, LAND, CHECK));
  if (within(k, TINY, TINY + 8)) f = .6 * Math.sin(Math.PI * span(k, TINY, TINY + 8));
  return [f + .5 * bump(k, CHECK, CHECK + 2, CHECK + 6, CHECK + 8), f + .5 * bump(k, CHECK + 7, CHECK + 9, CHECK + 13, CHECK + 15)];
}

const worn = (k: number): Hold => (s, p) => {
  const dots: Dot[] = [];
  // Their own body, without their limbs, to fit the wings to it; and all of it, to draw the wings behind it.
  const body = s.list.filter((q) => q.colour !== "#38343f");
  const top = Math.max(...body.map((q) => q.hi[2])), half = Math.max(...body.map((q) => q.hi[0]));
  const head = Math.round((top) * 7), mid = Math.round(top * 7 * .5);
  const w = wings(k);
  if (w) {
    // In the hands they are held low (below the eyes, on whoever is tall enough), and come up from there on to the back.
    const low = Math.max(7, Math.min(mid, Math.round((p.eyeline ?? top * .7) * 7) - 8));
    const f = p.pose.face ?? 0, r = (w.worn ? mid : low) + (w.dy ?? 0), c = 0;
    let all: [number, number, string][] = [], behind = false;
    if (!w.worn) {
      const open = w.open ?? 1, shut = Math.round(-4 * (1 - open)), turn = -Math.cos(Math.PI * open);
      const right = wing(c + shut, r, 1, 1, 0);
      const left = Math.abs(turn) < .15 ? new Map<string, [number, number, string]>() : wing(c + shut, r, turn < 0 ? 1 : -1, Math.abs(turn), 0);
      // The back of the half being turned over is plain paper.
      if (turn < 0) for (const q of left.values()) if (q[2] !== RIM) q[2] = "#e9dabc";
      all = [...right.values(), ...left.values()];
      for (let j = -3; j <= 2; j++) all.push([c + shut, r + j, FOLD]);
    } else if (f === 0 || f === 2) {
      behind = f === 0;
      const out = f === 0 ? Math.max(1, Math.round(half * 10) - 2) : 0;
      // From the front, a wing on the body's right side of the picture is the one on the right.
      all = [...wing(c + out, r, 1, 1, w.flap[1]).values(), ...wing(c - out, r, -1, 1, w.flap[0]).values()];
      if (f === 2) for (let j = -3; j <= 2; j++) all.push([c, r + j, FOLD], [c - 1, r + j, RIM]);
    } else {
      // Sideways on: the near wing trails behind them.
      behind = true;
      const back = f === 1 ? -1 : 1;
      all = [...wing(c + back * Math.max(0, Math.round(half * 10) - 3), r, back, .95, w.flap[0]).values()];
    }
    const cover = behind ? draw((t) => { t.list = s.list; }, SIZE.w, SIZE.h, SIZE.foot) : undefined;
    for (const [x, y, colour] of all) {
      if (y < 0) continue;
      const i = x + SIZE.w / 2, j = SIZE.foot - 1 - y;
      if (cover && cover.data[(j * cover.w + i) * 4 + 3] === 255) continue;
      dots.push(px(x, y, colour));
    }
    if (w.shine) {
      const x = w.shine * (Math.max(1, Math.round(half * 10) - 2) + 9) - (w.shine < 0 ? 1 : 0), y = mid + 9;
      dots.push(...stamp([".w.", "www", ".w."], { w: "#ffffff" }, x - 1, y + 1));
    }
  }
  // The idea: a little lamp lights over their head.
  if (within(k, IDEA, OUT - 2)) {
    const y = head + 9 + (k < IDEA + 3 ? k - IDEA - 3 : 0);
    dots.push(...stamp([".ooo.", "oywyo", "oyyyo", "oyyyo", ".oyo.", ".kkk.", "..k.."], { o: "#c39d63", y: "#ffeea2", w: "#ffffff", k: "#745f99" }, -3, y));
    if (k >= IDEA + 4) for (const [a, b] of [[-5, -1], [-6, -1], [3, -1], [4, -1], [-5, -4], [3, -4]]) dots.push(px(a, y + b, "#e3b347"));
  }
  // Oh. There is nothing under their feet.
  if (within(k, HANG + 17, DOWN - 2)) dots.push(...stamp(["aaaa", "abca", "abca", "abca", "aaaa", "abca", "aaaa"], { a: "#ffffff", b: "#e16052", c: "#c34a48" }, -2, head + 10));
  // A little puff as they land (they are still a pixel or two up as it starts).
  if (within(k, LAND, LAND + 8)) {
    const d = Math.round(half * 10) + 2 + ((k - LAND) >> 1);
    for (const q of [-1, 1]) dots.push(...stamp(k < LAND + 4 ? [".aa.", "aaaa"] : ["a..a", ".a.."], { a: "#b4abc2" }, q * d - 2, 2));
  }
  return dots;
};

// ---- What they do. ----

/** The circle they run: right, round toward us, left and back to where they set off. */
const R = .65;

function pose(k: number): Pose {
  const p: Pose = { blink: within(k, 4, 6) || within(k, 100, 102) || within(k, 214, 216) || within(k, 219, 221) };
  const beat = flapping(k);
  /** Arms out like wings, going up and down with them. */
  const out = (l: number, r: number): Arm[] => [[-1, .4, 0, .06 + .24 * l], [1, .4, 0, .06 + .24 * r]];
  if (within(k, LOOK, IDEA - 4)) {
    // Up at the great wings, from one to the other, rising on their toes.
    p.face = 2;
    p.lean = .07 * Math.sin(2 * Math.PI * span(k, LOOK, IDEA - 4));
    p.hop = .08 * bump(k, 18, 22, 28, 32);
  }
  if (within(k, IDEA, IDEA + 8)) p.hop = .2 * Math.sin(Math.PI * span(k, IDEA, IDEA + 8));
  // Holding the paper, then up and over.
  if (within(k, OUT, ON - 12)) p.arms = [[-1, -.02, .3, -.08], [1, -.02, .3, -.08]];
  if (within(k, OPEN, OPEN + 14)) p.arms = [[-1, .22 * ease(k, OPEN, OPEN + 10), .26, -.06], [1, .22 * ease(k, OPEN, OPEN + 10), .26, -.06]];
  if (within(k, ON - 12, ON)) p.arms = [[-1, .24, .1, .34], [1, .24, .1, .34]];
  if (within(k, ON + 8, RUN)) p.arms = out(beat[0], beat[1]);
  if (within(k, RUN, ROUND)) {
    // Round the lawn.
    const t = span(k, RUN, ROUND), a = 2 * Math.PI * (.3 * t + .7 * smooth(t));
    p.dx = R * Math.sin(a);
    p.dy = -R * .8 * (1 - Math.cos(a));
    p.face = ([1, 0, 3, 2] as const)[Math.floor(mod(a / (Math.PI / 2) + .25, 4))];
    p.step = Math.floor(k / 3) % 4;
    p.hop = .07 * Math.max(0, -beat[0]);
    p.arms = p.face % 2 ? [[-1, .14, -.22, .02 + .18 * beat[0]], [1, .14, -.22, .02 + .18 * beat[0]]] : out(beat[0], beat[0]);
  }
  if (within(k, HOP, LEAP - 6)) {
    p.hop = .3 * Math.sin(Math.PI * span(k, HOP + 2, HOP + 12) * (within(k, HOP + 2, HOP + 12) ? 1 : 0));
    p.arms = out(beat[0], beat[1]);
  }
  // A crouch, and up.
  if (within(k, LEAP - 6, LEAP)) { p.sit = k >= LEAP - 4 && k < LEAP - 1; p.arms = out(-.8, -.8); }
  if (within(k, LEAP, HANG)) { p.hop = 1.3 * Math.sin(Math.PI / 2 * span(k, LEAP, HANG)); p.arms = out(beat[0], beat[1]); }
  if (within(k, HANG, DOWN)) {
    // Still up. A slow bob, the flapping dies away, and they peer down.
    p.hop = 1.3 + .06 * Math.sin(Math.PI * span(k, HANG, HANG + 18));
    p.lean = .13 * bump(k, HANG + 11, HANG + 16, DOWN - 3, DOWN);
    p.arms = out(beat[0], beat[1]);
  }
  if (within(k, DOWN, LAND)) {
    // Down like a leaf.
    const t = span(k, DOWN, LAND);
    p.hop = 1.3 * (1 - swing(t));
    p.dx = .18 * Math.sin(2 * Math.PI * t);
    p.lean = -.08 * Math.sin(2 * Math.PI * t);
    p.sit = t > .55;
    p.arms = out(.6, .6);
  }
  if (within(k, LAND, OFF - 4)) {
    p.sit = true;
    // One wing, a hand under it; then the other.
    const left = within(k, CHECK, CHECK + 7), right = within(k, CHECK + 7, CHECK + 14);
    p.lean = left ? -.1 : right ? .1 : 0;
    p.arms = left ? [[-1, .34, .1, .14], [1, .06, .2, -.2]] : right ? [[-1, .06, .2, -.2], [1, .34, .1, .14]] : [[-1, .14, .2, -.22], [1, .14, .2, -.22]];
    if (within(k, TINY, TINY + 8)) { p.arms = out(beat[0], beat[1]); p.hop = .08 * Math.sin(Math.PI * span(k, TINY, TINY + 8)); }
    // Yes. That will do.
    if (within(k, TINY + 8, OFF)) p.blink = true;
  }
  if (within(k, OFF - 4, OFF + 4)) p.arms = [[-1, .24, .1, .34], [1, .24, .1, .34]];
  if (within(k, OFF + 4, LOOP - 4)) p.arms = [[-1, .2 * (1 - ease(k, OFF + 4, OFF + 11)), .28, -.08], [1, .2 * (1 - ease(k, OFF + 4, OFF + 11)), .28, -.08]];
  p.hold = worn(k);
  return p;
}

export default {
  loop: LOOP,
  when: [],
  seats: [{ x: 0, y: 0, face: 0 }],
  least: 1,
  pose: (_, k) => pose(mod(k, LOOP)),
} satisfies Act;
