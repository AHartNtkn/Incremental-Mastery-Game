/** Stargazing with a cardboard-tube telescope. The city's sun never sets, so the stars are home-made: paper ones hung on
 *  threads from a bent wire, in the shape of a fish. One swings the telescope slowly across them, stops, goes up on
 *  tiptoe, very still, then steps back, turns to us and beckons. Company joins the dots on a sheet of paper and holds up
 *  the fish; another points straight up until the arm sinks and they nod off, and starts awake. */
import type { Dot, Solids } from "../../../../../src/life/draw";
import { type Act, type Arm, type Face, type Hold, type Pose, type Thing } from "../../../../../src/life/figure";
import { mod, smooth, span } from "../../../../../src/life/motion";
import { C45, line, px, round, stamp, type Spot } from "../../../../../src/life/pixels";

const LOOP = 192;
const SEATS: { x: number; y: number; face: Face }[] = [{ x: -1.7, y: .1, face: 1 }, { x: -.3, y: -1.8, face: 0 }, { x: 3.1, y: -.6, face: 0 }];
const ease = (k: number, a: number, b: number) => smooth(span(k, a, b));
const bump = (k: number, a: number, b: number, c: number, d: number) => ease(k, a, b) - ease(k, c, d);
const within = (k: number, list: [number, number][]) => list.some(([a, b]) => a <= k && k < b);
const mix = (a: number, b: number, t: number) => a + (b - a) * t;

/** The top of whoever this is, arms apart. */
const topOf = (s: Solids) => Math.max(...s.list.filter((q) => q.hi[0] - q.lo[0] > .155).map((q) => q.hi[2]));

// ---- the telescope: a cardboard tube on three legs, pixel by pixel
const LONG = 15;
/** The elevation of the tube, in degrees: a slow look about, and then there it is. */
const AIM: [number, number][] = [[0, 16], [14, 16], [34, 36], [42, 36], [56, 22], [60, 22], [76, 40], [160, 40], [186, 16], [192, 16]];
function aim(k: number) {
  const i = AIM.findIndex(([at]) => at > k), [a, p] = AIM[i - 1], [b, q] = AIM[i];
  return mix(p, q, ease(k, a, b)) * Math.PI / 180;
}
const TUBE = { o: "#4e2c2f", l: "#f4d9a4", m: "#d7ae76", d: "#a57c5f", r: "#d9483f", R: "#9e3443", g: "#b0d3db", w: "#faf3e0" };
/** The tube from its eyepiece at (c, r), rising by angle a: narrow for the eye, then wider, a red band at its far end. */
function tube(c: number, r: number, a: number): Map<string, [number, number, string]> {
  const m = new Map<string, [number, number, string]>(), cos = Math.cos(a), sin = Math.sin(a);
  const half = (t: number) => (t < 3 ? 1.3 : t < LONG - 3 ? 2 : 2.6);
  const inside = (x: number, y: number) => {
    const t = x * cos + y * sin, n = y * cos - x * sin;
    return t >= -.3 && t <= LONG && Math.abs(n) <= half(t) ? [t, n] : undefined;
  };
  for (let x = -3; x <= LONG + 3; x++) for (let y = -4; y <= LONG + 3; y++) {
    const at = inside(x, y);
    if (!at) continue;
    const [t, n] = at, h = half(t);
    let colour = n > h * .3 ? TUBE.l : n > -h * .35 ? TUBE.m : TUBE.d;
    if (t > LONG - 3) colour = n > -h * .35 ? TUBE.r : TUBE.R;
    else if (t < 3) colour = n > 0 ? "#8b7cac" : "#4c3d48";
    if (t > LONG - 1.1) colour = n > 0 ? TUBE.w : TUBE.g;
    if (![[1, 0], [-1, 0], [0, 1], [0, -1]].every(([i, j]) => inside(x + i, y + j))) colour = t > LONG - 1.1 && n > -1 ? TUBE.g : TUBE.o;
    m.set(`${x},${y}`, [c + x, r + y, colour]);
  }
  return m;
}
/** Three wooden legs from a little head at (c, r). */
function tripod(c: number, r: number): Dot[] {
  const m: Dot[] = [];
  const leg = (to: Spot, light: string, dark: string) => {
    for (const [a, b] of line([c, r], to)) m.push(px(a, b, light), px(a + 1, b, dark));
    m.push(px(to[0] - 1, to[1], "#4e2c2f"), px(to[0], to[1], "#4e2c2f"), px(to[0] + 1, to[1], "#4e2c2f"));
  };
  leg([c, -2], "#724f40", "#5e3b32");
  leg([c - 5, -5], "#c39d63", "#8b5846");
  leg([c + 5, -5], "#c39d63", "#8b5846");
  for (let i = -1; i <= 2; i++) m.push(px(c + i, r, "#4c4a5c"), px(c + i, r - 1, "#38343f"));
  return m;
}
const scope = (k: number, dx: number, hop: number, thing?: Thing): Hold => (s, p) => {
  const eye = p.eyeline ?? topOf(s) - .35, a = aim(k);
  // It stays where it stands while its owner steps back and goes up on tiptoe; only the eyepiece follows the tiptoe.
  const shift = -round(dx * 10), c = 2 + shift;
  const r = Math.max(2, Math.floor((eye + p.up - .4) * C45 * 10) + 1) + round(hop * 9);
  const head: Spot = [c + 7, r + round(7 * Math.tan(a)) - 3];
  const m = tripod(...head);
  if (thing) m.push(...(thing(s, head[0] / 10, -.2, (head[1] + .5) / 10 / C45 + .2 - hop, k) ?? []));
  else m.push(...[...tube(c, r, a).values()].map(([x, y, colour]) => px(x, y, colour)));
  // Undo the hop that will be added to everything.
  return m.map(([x, y, z, colour]): Dot => [x, y, z - hop, colour]);
};

// ---- the sky of their own: six paper stars on threads, a fish if you join them
const STAR = ["...o...",
              "..olo..",
              "ooyyyoo",
              ".oyyyo.",
              "..yyy..",
              ".oyoyo.",
              ".oo.oo."];
const STARS = { o: "#8b5846", y: "#f9cc69", l: "#ffeea2" };
/** [column of its thread, row of its middle, how it sways] */
const HUNG: [number, number, number][] = [[-14, 33, 0], [-14, 20, 1], [-7, 27, 2], [1, 34, 3], [1, 19, 4], [9, 27, 5]];
function sky(s: Solids, k: number): Dot[] {
  const m: Dot[] = [], wire = (a: Spot, b: Spot) => { for (const [c, r] of line(a, b)) m.push(px(c, r, "#4c3d48")); };
  s.cyl("darkwood", 1.55, 0, 0, .3, .16);
  for (let r = 1; r <= 36; r++) m.push(px(15, r, "#4c4a5c"), px(16, r, "#8b7cac"));
  wire([15, 36], [13, 39]); wire([13, 39], [9, 40]); wire([9, 40], [-12, 40]); wire([-12, 40], [-15, 38]);
  const sway = HUNG.map(([, , n]) => round(.9 * Math.sin(2 * Math.PI * (k / 96 + n * .17))));
  // Threads first, so that a lower star's thread passes behind the one above it.
  HUNG.forEach(([c, r], i) => { for (const [x, y] of line([c, 40], [c + sway[i], r + 3])) m.push(px(x, y, "#8d7165")); });
  HUNG.forEach(([c, r], i) => m.push(...stamp(STAR, STARS, c + sway[i] - 3, r + 3)));
  // The one that is found gleams, once.
  if (within(k, [[82, 106]])) {
    const [c, r] = [HUNG[1][0] + sway[1], HUNG[1][1]], far = within(k, [[88, 100]]) ? 6 : 5;
    for (const [i, j] of [[1, 0], [-1, 0], [0, -1], [-1, 1], [1, 1], [-1, -1], [1, -1]]) m.push(px(c + i * far, r + j * (far - 1), "#faf3e0"), px(c + i * (far + 1), r + j * far, "#faf3e0"));
  }
  return m;
}

// ---- the one with the paper
/** The fish's stars on the sheet, from its lower left, in the order they are drawn and joined. */
const DOTS: Spot[] = [[12, 5], [8, 8], [4, 5], [1, 8], [1, 2], [8, 2]];
const WIDE = 15;
const PATH = [0, 1, 2, 3, 4, 2, 5, 0];
const DOTTED = (i: number) => 14 + 11 * i;
const JOIN = 82, EACH = 6, JOINED = JOIN + EACH * (PATH.length - 1);
const shown = (k: number) => bump(k, JOINED + 2, JOINED + 14, 168, 180);
const paper = (k: number): Hold => (_s, _p, hands) => {
  const up = shown(k), m: Dot[] = [];
  // On the ground beside them, or held up there beside the head. Never in front, or a short one would be hidden.
  const [hx, hy, hz] = hands[1], hand: Spot = [Math.floor(hx * 10), Math.floor((hy + hz) * C45 * 10)];
  const c = 6, r = round(mix(-9, Math.max(-4, hand[1] - 2), up));
  // Afterwards the sheet is turned over to a clean side: it narrows to its edge and opens again.
  const turn = bump(k, 181, 186, 186, 191), w = Math.max(1, round(WIDE * (1 - turn))), left = c + round((WIDE - w) / 2);
  for (let i = -1; i <= w; i++) for (let j = -1; j <= 11; j++) {
    const edge = i < 0 || i === w || j < 0 || j === 11;
    if (edge && (i < 0 || i === w) && (j < 0 || j === 11)) continue;
    m.push(px(left + i, r + j, edge ? "#8d7165" : j === 0 || i === w - 1 ? "#e9dabc" : "#faf3e0"));
  }
  const fresh = k >= 186, ink = "#2f4f98";
  const on = ([a, b]: Spot, colour = ink) => m.push(px(c + 1 + a, r + b, colour));
  if (!fresh && w === WIDE) {
    PATH.slice(1).forEach((to, i) => {
      const t = Math.min(1, span(k, JOIN + EACH * i, JOIN + EACH * (i + 1)));
      if (t <= 0) return;
      const pts = line(DOTS[PATH[i]], DOTS[to]);
      for (const q of pts.slice(0, Math.ceil(pts.length * t))) on(q, "#3d6db5");
    });
    DOTS.forEach((q, i) => { if (k >= DOTTED(i)) for (const [a, b] of [[0, 0], [1, 0], [0, 1], [1, 1]]) on([q[0] + a - (q[0] > 6 ? 1 : 0), q[1] + b - (q[1] > 5 ? 1 : 0)], "#171976"); });
    if (k >= JOINED) on([10, 6], "#171976");
  }
  // The pencil: from the hand to wherever it is drawing, put by while the sheet is up.
  if (k >= 6 && k < JOINED + 2) {
    let at: Spot;
    if (k < JOIN) {
      const i = DOTS.findIndex((_q, n) => k < DOTTED(n) + 3), n = i < 0 ? DOTS.length - 1 : i;
      const from = n ? DOTS[n - 1] : DOTS[0], t = ease(k, DOTTED(n) - 7, DOTTED(n));
      at = i < 0 ? DOTS[n] : [round(mix(from[0], DOTS[n][0], t)), round(mix(from[1], DOTS[n][1], t))];
    } else {
      const i = Math.min(PATH.length - 2, Math.floor((k - JOIN) / EACH)), t = Math.min(1, span(k, JOIN + EACH * i, JOIN + EACH * (i + 1))), pts = line(DOTS[PATH[i]], DOTS[PATH[i + 1]]);
      at = pts[Math.max(0, Math.ceil(pts.length * t) - 1)];
    }
    // A long one, straight from the hand.
    const tip: Spot = [c + 1 + at[0], r + at[1]];
    for (const [a, b] of line(hand, tip)) m.push(px(a, b, "#f4964c"), px(a, b - 1, "#9e3443"));
    m.push(px(tip[0], tip[1], "#38343f"));
  }
  else {   // the hand reaches to the sheet's corner
    for (const [a, b] of line(hand, [left - 1, r + 1])) m.push(px(a, b, "#38343f"));
    for (const [a, b] of [[0, 0], [1, 0], [0, 1], [1, 1]]) m.push(px(left - 1 + a, r + b, "#38343f"));
  }
  return m;
};

function pose(i: number, k: number, thing?: Thing): Pose {
  k = mod(k, LOOP);
  if (i === 0) {
    const tiptoe = bump(k, 80, 90, 104, 112), out = bump(k, 106, 116, 154, 164);
    const hop = .14 * tiptoe, dx = -.55 * out, turned = k >= 111 && k < 159;
    const q: Pose = { dx, hop, blink: within(k, [[24, 26], [62, 64], [176, 178]]), hold: scope(k, dx, hop, thing) };
    if (out > 0 && out < 1) q.step = Math.floor(k / 3) % 4;
    if (!turned) {
      // One hand on the tube, the other behind them.
      q.arms = [[-1, 0, .4, -.04 + .1 * tiptoe], [1, .05, -.1, -.3]];
      return q;
    }
    q.face = 0;
    // Come and see! The hand goes out, then scoops in toward them, three times.
    const lift = bump(k, 114, 121, 149, 156), scoop = k >= 120 && k < 150 ? .5 - .5 * Math.cos(2 * Math.PI * (k - 120) / 10) : 0;
    q.arms = [[-1, mix(.15, .46 - .4 * scoop, lift), 0, mix(-.3, .18 + .26 * scoop, lift)], [1, .2, .05, -.28]];
    q.lean = -.04 * scoop * lift;
    return q;
  }
  if (i === 1) {
    const up = shown(k);
    const scratch = k >= 14 && k < JOINED ? .03 * Math.sin(2 * Math.PI * k / 6) : 0;
    // The near hand draws; when it is done it holds the sheet up.
    const arms: Arm[] = [[-1, -.05, .2, -.3], [1, mix(.06 + scratch, .32, up), mix(.2, 0, up), mix(-.28, .26, up)]];
    return { sit: true, arms, hold: paper(k), blink: within(k, [[30, 32], [74, 76], [128, 130], [158, 160], [172, 174]]), lean: -.05 * up };
  }
  // Points straight up; slower and lower, eyes closing... and wakes with a start.
  const doze = bump(k, 62, 122, 134, 138), woke = k >= 134 && k < 142 ? Math.sin(Math.PI * (k - 134) / 8) : 0;
  const trace = (1 - doze) * Math.sin(2 * Math.PI * k / 48);
  return {
    sit: true, hop: .16 * woke, lean: .15 * bump(k, 84, 126, 134, 138),
    arms: [[-1, .26 + .1 * trace + .12 * doze, 0, .45 - .72 * doze + .06 * woke], [1, .12, .08, -.3]],
    blink: within(k, [[28, 30], [72, 76], [84, 90], [96, 135], [146, 148], [152, 154]]),
  };
}

export default {
  loop: LOOP,
  when: ["evening"],
  seats: SEATS,
  least: 1,
  pose,
  stand: [{ x: .3, y: .8, draw: sky }],
} satisfies Act;
