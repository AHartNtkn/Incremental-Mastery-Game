/** March the round: a flag bearer and a drummer march the snail's silver trail the whole way round the roof, long side,
 *  short side, long side, short side. At every tower they turn to us and tell how long that side was, a hop and a boom to
 *  each count: two gold pips for a long side, one blue for a short one, and after each short side the two together. On
 *  the far side the snail is in the way, so they shuffle past sideways on tiptoe, fingers to lips, flag laid low; the
 *  drum goes bonk, they freeze, and creep on. Back where they began, they cheer twice. */
import type { Dot, Solids, V3 } from "../../../../../src/life/draw";
import type { Act, Arm, Face, Hold, Pose } from "../../../../../src/life/figure";
import { mod, span, swing } from "../../../../../src/life/motion";
import { line, px, spot, stamp, type Spot } from "../../../../../src/life/pixels";

// ---- the trail (TRAIL in building.py), the activity's middle being the middle of it
const X = 4.06, Y = 2.175, LONG = 2 * X, SHORT = 2 * Y, ROUND = 2 * (LONG + SHORT);
const APART = 1.5;
/** Where on the far side the snail is in the way. */
const SNAIL: [number, number] = [-2.5, 2.3];

/** A point s along the trail from its near left corner, and the way one faces going on from it. */
function trail(s: number): { x: number; y: number; face: Face } {
  const u = mod(s, ROUND);
  if (u < LONG - 1e-6) return { x: -X + u, y: -Y, face: 1 };
  if (u < LONG + SHORT - 1e-6) return { x: X, y: -Y + (u - LONG), face: 2 };
  if (u < 2 * LONG + SHORT - 1e-6) return { x: X - (u - LONG - SHORT), y: Y, face: 3 };
  return { x: -X, y: Y - (u - 2 * LONG - SHORT), face: 0 };
}
const squeezing = (s: number) => { const q = trail(s); return q.y === Y && q.x > SNAIL[0] && q.x < SNAIL[1]; };

// ---- the whole round, frame by frame
type Count = "gold" | "blue";
type Now = { s: number; walking: boolean; call?: { pips: Count[]; t: number }; cheer?: number; bonk?: number };
const BEAT = 10, AFTER = 8, BEFORE = 5;
const TIME: Now[] = [];
let at = 0;
const stay = (n: number, extra: (t: number) => Partial<Now> = () => ({})) => {
  for (let t = 0; t < n; t++) TIME.push({ s: at, walking: false, ...extra(t) });
};
/** March to `to`: off gently, slower where the snail is, and to a gentle stop. */
function march(to: number) {
  const from = at, way: number[] = [];
  for (let s = from; s < to - .02;) {
    const top = squeezing(s) || squeezing(s - APART) ? .08 : .112;
    s += Math.min(top, .025 + .11 * (s - from), .025 + .11 * (to - s));
    way.push(Math.min(s, to));
  }
  way[way.length - 1] = to;
  for (const s of way) TIME.push({ s, walking: true });
  at = to;
}
const call = (...pips: Count[]) => stay(BEFORE + BEAT * pips.length + AFTER, (t) => ({ call: { pips, t: t - BEFORE } }));

stay(6);
march(LONG); call("gold", "gold");
march(LONG + SHORT); call("blue"); call("gold", "gold", "blue");
march(LONG + SHORT + 4.45); stay(20, (t) => ({ bonk: t }));
march(2 * LONG + SHORT); call("gold", "gold");
march(ROUND); call("blue"); call("gold", "gold", "blue");
stay(40, (t) => ({ cheer: t }));
stay(8);
const LOOP = TIME.length;
/** Up and down the sides one hides the other, so while they stand there the drummer steps in from the edge: how far,
 *  0 to 1, at each frame. */
const STEP_IN = 1.25;
const aside = TIME.map((now) => { const q = trail(now.s - APART); return !now.walking && now.bonk === undefined && q.x !== 0 && (q.face === 0 || q.face === 2) ? 1 : 0; });
const ASIDE = aside.map((_, k) => { let n = 0; for (let d = -5; d <= 5; d++) n += aside[mod(k + d, LOOP)]; return Math.round(n / 11 * STEP_IN * 10) / 10; });

/** How high in the hop and how hard the strike of a count, 0 to 1: a hop to each beat of a call. */
function beat(now: Now): number {
  const c = now.call;
  if (!c || c.t < 0 || c.t >= BEAT * c.pips.length) return 0;
  const d = c.t % BEAT;
  return d < 7 ? Math.sin(Math.PI * d / 7) : 0;
}
const cheering = (now: Now) => {
  const t = now.cheer;
  if (t === undefined) return { up: 0, hop: 0 };
  const d = (t - 4) % 17, on = t >= 4 && t < 36;
  return { up: swing(span(t, 0, 5)) - swing(span(t, 33, 39)), hop: on && d < 11 ? Math.sin(Math.PI * d / 11) : 0 };
};

// ---- what they carry
/** A pip of the count: a fat bead with a dark rim. */
const PIP = [".oooo.", "oLLBBo", "oLBBBo", "oBBBDo", "oBBDDo", ".oooo."];
const PIPS = { gold: { o: "#5e3b32", L: "#faf3e0", B: "#f9cc69", D: "#d57c47" }, blue: { o: "#171976", L: "#faf3e0", B: "#7bb4e0", D: "#3d6db5" } };
function pips(now: Now, z: number, hop: number): Dot[] {
  const c = now.call;
  if (!c || c.t < 0) return [];
  const [col, row] = spot([0, 0, z - hop]);
  const n = c.pips.length, shown = Math.min(n, Math.floor(c.t / BEAT) + 1);
  return c.pips.slice(0, shown).flatMap((q, i) => stamp(PIP, PIPS[q], col - Math.round((n * 7 - 1) / 2) + 7 * i, row + (i === shown - 1 && c.t % BEAT < 3 ? 1 : 0)));
}
/** The finger laid to the lips, from the hand to under the eyes: pale, dark rimmed, so that it shows on anyone. */
const FINGER = [".o.", "oPo", "oPo", "oPo", "oPPo", "oooo"];
function finger(p: { eyeline?: number }, hand: V3, forward: number): Dot[] {
  const front = -hand[1] - forward, z = p.eyeline ?? hand[2] + .25;
  const [c, r] = spot([0, -front, z - .16]);
  return [...line(spot(hand), [c, r - 5]).map(([a, b]) => px(a, b, "#38343f", -front)), ...stamp(FINGER, { o: "#4e2c2f", P: "#eeada4" }, c - 1, r, -front - .01)];
}
/** The flag, its pole leaning `tilt` (radians from upright) toward `side` on screen, the cloth flying behind. */
function flag(hand: V3, side: number, tilt: number, fly: number, k: number): Dot[] {
  const [x, y, z] = hand, along = (d: number): V3 => [x + side * Math.sin(tilt) * d, y, z + Math.cos(tilt) * d];
  const foot = spot(along(-.25)), head = spot(along(2.15));
  const m: Dot[] = line(foot, head).map(([c, r]) => px(c, r, "#5e3b32", y));
  // Seven pixels of yellow cloth, five deep, a red band across it and a dark hem, rippling.
  for (let i = 1; i <= 7; i++) {
    const wave = i < 3 ? 0 : Math.round(Math.sin(2 * Math.PI * (i / 7 - k / 16)) * .9);
    const deep = i === 7 ? 3 : 5, r0 = head[1] - (i === 7 ? 1 : 0) + wave - Math.round(Math.max(0, tilt - .6) * i * .5), c = head[0] + fly * i;
    for (let j = -1; j <= deep; j++) m.push(px(c, r0 - j, j < 0 || j === deep ? "#5e3b32" : j === 2 ? "#c34a48" : j === 4 ? "#e3b347" : "#f9cc69", y));
    if (i === 7) for (let j = 0; j < deep; j++) m.push(px(c + fly, r0 - j, "#5e3b32", y));
  }
  m.push(px(head[0], head[1] + 1, "#f9cc69", y), px(head[0], head[1], "#e3b347", y));
  return m;
}

/** The drum on its strap, and the sticks; `u` is how high each stick is. */
const drum = (now: Now, k: number, up: [number, number], u: [number, number], shush: boolean, hop: number): Hold => (s: Solids, p, hands) => {
  const fwd = (h: V3) => h[0] * p.fx + h[1] * p.fy;
  // Before the body's middle as far as the hands are, wherever they go; hung below them.
  const f = fwd(hands[0]) - .02, z = hands[0][2] - up[0] - .55;
  const side = p.face === 2 ? .34 : 0;   // walking away, it is slung round where it can be seen
  const x = p.fx * f + side, y = p.fy * f * (p.face === 2 ? .5 : 1);
  s.cyl("#e0ab3e", x, y, z, .37, .09); s.cyl("#d9483f", x, y, z + .09, .35, .27); s.cyl("#e0ab3e", x, y, z + .36, .37, .08); s.cyl("#f8efd8", x, y, z + .41, .3, .05);
  const m: Dot[] = [], top = z + .46;
  if (p.face === 0) for (const i of [-2, 0, 2]) m.push(px(Math.floor(x * 10) + i, spot([x, y - .36, z + (i ? .2 : .28)])[1], "#faf3e0", y - .36));
  const stick = (a: V3, b: V3) => m.push(...line(spot(a), spot(b)).map(([c, r]) => px(c, r, "#5e3b32", a[1])), px(spot(b)[0], spot(b)[1], "#faf3e0", a[1]));
  if (shush) {
    stick(hands[0], [hands[0][0] - .05, hands[0][1], hands[0][2] - .35]);
    m.push(...finger(p, hands[1], .1));
  } else {
    ([-1, 1] as const).forEach((q, i) => {
      const h = hands[i], tip: V3 = p.face % 2 ? [x + p.fx * (.06 - .2 * i), y - .04, top + .55 * u[i]] : [x + q * (.1 + .25 * u[i]), y, top + .6 * u[i]];
      stick(h, tip);
    });
  }
  // The strike rings out.
  if ((now.call && beat(now) > 0 && now.call.t % BEAT >= 4) || (now.bonk !== undefined && now.bonk < 6)) {
    const [c, r] = spot([x, y, top - .2]);
    for (const q of [-1, 1]) m.push(px(c + q * 5, r + 1, "#faf3e0", y), px(c + q * 6, r + 2, "#faf3e0", y), px(c + q * 5, r - 1, "#faf3e0", y), px(c + q * 6, r - 1, "#faf3e0", y));
  }
  return [...m, ...pips(now, hands[0][2] - up[0] + 2.35, hop)];
};

function pose(i: number, k: number): Pose {
  const now = TIME[mod(k, LOOP)], s = now.s - i * APART, here = trail(s), home = trail(-i * APART);
  const tiptoe = squeezing(s), bonk = now.bonk;
  const b = beat(now), c = cheering(now);
  // Turned to us to call out and to cheer; at rest, as they are.
  let face = here.face;
  if (now.call || now.cheer !== undefined && c.up > .05) face = 0;
  if (tiptoe) face = 0;
  const step = now.walking && !tiptoe ? (Math.floor(mod(s, ROUND) / .28) % 4) as 0 | 1 | 2 | 3 : undefined;
  const creep = now.walking && tiptoe ? Math.floor(mod(s, ROUND) / .24) % 2 : 0;
  let hop = .3 * b + .5 * c.hop, lean = 0;
  if (tiptoe) {
    hop = now.walking ? .12 + .07 * creep : .1;
    lean = now.walking ? (creep ? .07 : -.02) : 0;
    if (bonk !== undefined && bonk >= 2 && bonk < 15) { hop = 0; lean = .1 * (i ? -1 : 1); }
  }
  const startled = bonk !== undefined && bonk >= 3 && bonk < 15;
  const blink = mod(k + 29 * i, 47) < 2 || startled && bonk! >= 9 || c.hop > .6;
  const inward = i ? -Math.sign(here.x) * ASIDE[mod(k, LOOP)] : 0;
  const p: Pose = { dx: here.x - home.x + inward, dy: here.y - home.y, face, step, hop, lean, blink };
  if (i === 0) {
    // The pole is on our side, and coming down the left side on the outer side, clear of the drummer.
    const outer = face === 0 && here.x < 0 && here.y < Y - 1e-6;
    const near = face === 1 || face === 2 || outer ? -1 : 1;
    const dip = now.call ? b : 0, lift = c.up;
    const arms: Arm[] = [[near, .16, face % 2 ? .16 : .08, -.2 + .12 * dip + .3 * lift]];
    if (tiptoe) arms.push([near === 1 ? -1 : 1, -.28, .1, .02]);
    else if (lift > 0) arms.push([near === 1 ? -1 : 1, .4, 0, -.2 + .65 * lift]);
    p.arms = arms;
    // Which way on screen the pole leans, and the cloth flies.
    const fly = face === 1 || outer ? -1 : 1;
    p.hold = (_s, body, hands) => {
      const forward = face === 3 || outer ? -1 : 1;
      const tilt = tiptoe ? -1.25 : dip * ((now.call?.pips.length ?? 0) > 2 ? .9 : .7) + (lift ? .22 * Math.sin(2 * Math.PI * (now.cheer! - 4) / 17) * lift : 0);
      return [...flag(hands[0], tiptoe ? 1 : forward, tilt, tiptoe ? 1 : fly, k), ...(tiptoe ? finger(body, hands[1], .1) : [])];
    };
  } else {
    const u: [number, number] = [0, 0];
    if (now.walking) { const d = mod(k, 12); u[Math.floor(mod(k, 24) / 12)] = d < 7 ? swing(d / 7) * .5 : .5 * (1 - swing(span(d, 7, 10))); }
    else if (now.call && now.call.t >= -BEFORE && now.call.t < BEAT * now.call.pips.length) u[0] = u[1] = 1 - b;
    else if (c.up > 0) u[0] = u[1] = c.up;
    const low = face % 2 === 1;
    const up: [number, number] = [-.16 + (low ? .1 : .34) * u[0], -.16 + (low ? .1 : .34) * u[1]];
    p.arms = tiptoe ? [[-1, .02, .2, -.18], [1, -.28, .1, .02]] : [[-1, .08 + .12 * c.up, .22, up[0]], [1, .08 + .12 * c.up, .22, up[1]]];
    p.hold = drum(now, k, tiptoe ? [-.18, 0] : up, u, tiptoe, hop);
  }
  return p;
}

export default {
  loop: LOOP,
  when: ["morning", "clubs"],
  seats: [0, 1].map((i) => { const q = trail(-i * APART); return { x: q.x, y: q.y, face: q.face }; }),
  least: 2,
  pose,
} satisfies Act;
