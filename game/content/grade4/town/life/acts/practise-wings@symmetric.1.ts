/** The small green caterpillar of symmetric.1's right-hand flower pot, who means to be a butterfly like the house. It
 *  munches, gazes up, puts two leaves on its back and flaps them, hopefully; caught looking, it hides under them.
 *  `caterpillar` draws it in any pose, for the activities that meet it; caterpillar(s, {}) is it at rest. It faces us,
 *  its head toward the house (left). It is all pixels placed by hand, standing on the pot, whose middle at height 1.2 is
 *  its (0, 0, 0): so it casts no shadow. */
import type { Dot, Solids, V3 } from "../../../../../src/life/draw";
import type { Act } from "../../../../../src/life/figure";
import { mod, smooth, span } from "../../../../../src/life/motion";
import { px, spot, stamp, type Spot } from "../../../../../src/life/pixels";

export type CaterpillarPose = {
  /** Where the eyes look, each -1, 0 or 1: right, then up. */ look?: [number, number];
  /** Eyes: open, shut, squeezed happy or with effort, or wide (caught). */ eyes?: "open" | "shut" | "happy" | "wide";
  /** 0 smiling, 1 wide open. */ mouth?: number;
  /** 0 to 1, the head down on to the leaf to take a bite. */ dip?: number;
  /** 0 to 1, a hump passing up its back, and where (0 tail to 1 neck). */ hump?: [number, number];
  /** Pixels off the leaves. */ hop?: number;
  /** Each leaf, from 0 lying beside it to 1 on its back as a wing: the left one, the right one. */ wear?: [number, number];
  /** The wings: -1 drooped, 0 held out, 1 raised high. */ flap?: number;
  /** 0 to 1, the leaves drawn down over it; only its bobbles and feet show. */ hide?: number;
  /** 0 to 1 of hiding, one edge lifted to peep out. */ peek?: number;
  /** -1 to 1, its bobbles swaying. */ sway?: number;
  /** Little marks of hope or surprise over its head. */ mark?: "spark" | "!";
};

const SKIN = "#a5da74", LIGHT = "#ffeea2", SHADE = "#88ba5d", EDGE = "#2d514a", INK = "#2b2140", WHITE = "#ffffff";
const ORANGE = "#f4964c", CHEEK = "#eeada4", LEAF = "#54924f", LEAF_LIGHT = "#72a759", RIB = "#98ca6c";

/** A round body part w by h with its foot's left corner at (c, r), lit from the upper left, its rim dark. */
function blob(c: number, r: number, w: number, h: number): Dot[] {
  const inside = (i: number, j: number) => ((i + .5 - w / 2) / (w / 2)) ** 2 + ((j + .5 - h / 2) / (h / 2)) ** 2 <= 1.08;
  const dots: Dot[] = [];
  for (let i = 0; i < w; i++) for (let j = 0; j < h; j++) if (inside(i, j)) {
    const rim = !inside(i - 1, j) || !inside(i + 1, j) || !inside(i, j - 1) || !inside(i, j + 1);
    const u = (i + .5) / w - .5, v = (j + .5) / h - .5;
    dots.push(px(c + i, r + j, rim ? EDGE : v - u > .4 ? LIGHT : u - v > .35 ? SHADE : SKIN));
  }
  return dots;
}

/** A leaf from its stalk at `root`, pointing `angle` degrees (0 right, 90 up), `long` pixels long and `wide` to a side. */
function leaf([x, y]: Spot, angle: number, long: number, wide: number): Dot[] {
  const a = angle * Math.PI / 180, ux = Math.cos(a), uy = Math.sin(a);
  const where = (c: number, r: number): [number, number] => [(c + .5 - x) * ux + (r + .5 - y) * uy, (r + .5 - y) * ux - (c + .5 - x) * uy];
  const inside = (c: number, r: number) => {
    const [u, v] = where(c, r), t = u / long;
    return t >= 0 && t <= 1 && Math.abs(v) <= Math.max(.6, wide * Math.sin(Math.PI * t ** .8));
  };
  const dots: Dot[] = [], R = Math.ceil(long) + 1;
  for (let c = Math.floor(x) - R; c <= x + R; c++) for (let r = Math.floor(y) - R; r <= y + R; r++) if (inside(c, r)) {
    const [u, v] = where(c, r), rim = !inside(c - 1, r) || !inside(c + 1, r) || !inside(c, r - 1) || !inside(c, r + 1);
    dots.push(px(c, r, rim ? EDGE : Math.abs(v) < .55 && u < long * .8 ? RIB : v * ux > 0 ? LEAF_LIGHT : LEAF));
  }
  return dots;
}

type Lay = [x: number, y: number, angle: number, long: number, wide: number];
/** Lying on the pot's rim to its right; on its back, held out; and drawn down over it. */
const REST: [Lay, Lay] = [[5, -5, 16, 9, 2.4], [7, -6, -8, 9, 2.4]];
const WING: [Lay, Lay] = [[-1, 1, 127, 16, 4.6], [3, -1, 37, 16, 4.6]];
const ROOF: [Lay, Lay] = [[0, 5, 219, 15, 5.6], [-1, 5, -30, 16, 5.6]];
const blend = (a: Lay, b: Lay, t: number) => a.map((v, i) => v + (b[i] - v) * t) as Lay;

/** The caterpillar about `from`, which is its own (0, 0, 0) as the picture being drawn sees it. */
export function caterpillar(_s: Solids, pose: CaterpillarPose, from: V3 = [0, 0, 0]): Dot[] {
  const { look = [0, 0], eyes = "open", mouth = 0, dip = 0, hump = [0, 0], hop = 0, wear = [0, 0], flap = 0, hide = 0, peek = 0, sway = 0, mark } = pose;
  const [x0, R] = spot(from), C = x0 - 1, up = Math.round(hop), floor = -6;   // the row its feet are on: the front of the pot's rim
  const down = Math.round(2 * dip) + (hide > .5 ? 1 : 0);
  const behind: Dot[] = [], body: Dot[] = [], front: Dot[] = [], bobbles: Dot[] = [];

  // The leaves: beside it, on its back, or over it. The right one is swung to the other side of the roof.
  [0, 1].forEach((n) => {
    const q = n ? -1 : 1, worn = Math.min(1, wear[n]);
    let l = blend(REST[n], WING[n], smooth(worn));
    l[1] += 5 * Math.sin(Math.PI * worn) + up * worn;                 // lifted over, not slid
    l[2] += q * worn * (flap > 0 ? -26 : -34) * flap;
    if (hide > 0) {
      l = blend(l, ROOF[n], smooth(hide));
      if (n === 0) l = blend(l, [l[0], l[1] + 3, 196, l[3], l[4]], smooth(peek));
    }
    (hide > .45 ? front : behind).push(...leaf([C + l[0], R + l[1]], l[2], l[3], l[4]));
  });

  // Three round segments, tail first, each with an orange foot; a hump lifts them one after another.
  for (let i = 0; i < 3; i++) {
    const lift = Math.round(2 * hump[0] * Math.max(0, 1 - Math.abs(hump[1] * 2 - i)));
    const c = C + 3 - 3 * i, r = R + floor + up + lift + (i === 0 ? 0 : 1);
    body.push(px(c + 2, r - 1, ORANGE), px(c + 3, r - 1, ORANGE), ...blob(c, r, 6, i === 0 ? 6 : 7));
    body.push(px(c + 3, r + (i === 0 ? 4 : 5), LIGHT));
  }

  // The head: two big eyes, rosy cheeks, its mouth, and two bobbles.
  const hx = C - 10, hy = R + floor + up - down;
  const head: Dot[] = [px(hx + 2, hy - 1, ORANGE), px(hx + 3, hy - 1, ORANGE), px(hx + 6, hy - 1, ORANGE), px(hx + 7, hy - 1, ORANGE)];
  const tip = Math.round(sway);
  for (const [c, q] of [[3, -1], [7, 1]] as const) {
    bobbles.push(px(hx + c, hy + 10, EDGE), px(hx + c + q * (tip === q ? 1 : 0), hy + 11, EDGE));
    // Pink, like the house's own, and rimmed dark to show against the orange flower. They poke up out of hiding.
    const bx = hx + c + (q < 0 ? -2 : -1) + q * 1 + tip, by = hy + 11;
    for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) {
      const edge = i === 0 || i === 3 || j === 0 || j === 3;
      if (!edge || !((i === 0 || i === 3) && (j === 0 || j === 3))) bobbles.push(px(bx + i, by + j, edge ? EDGE : i === 1 && j === 2 ? WHITE : CHEEK));
    }
  }
  head.push(...blob(hx, hy, 11, 10));
  for (const e of [1, 6]) {
    const x = hx + e, y = hy + 4;
    if (eyes === "open" || eyes === "wide") {
      for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) if (!((i === 0 || i === 3) && (j === 0 || j === 3))) head.push(px(x + i, y + j, WHITE));
      if (eyes === "wide") head.push(px(x + 1, y + 1, INK), px(x + 2, y + 1, INK), px(x + 1, y + 2, INK), px(x + 2, y + 2, INK));
      else {
        const i = 1 + look[0], j = 1 + look[1];
        head.push(px(x + i, y + j, INK), px(x + i + 1, y + j, INK), px(x + i, y + j + 1, INK), px(x + i + 1, y + j + 1, WHITE));
      }
    } else if (eyes === "happy") head.push(px(x, y + 1, INK), px(x + 1, y + 2, INK), px(x + 2, y + 2, INK), px(x + 3, y + 1, INK));
    else head.push(px(x, y + 2, INK), px(x + 1, y + 1, INK), px(x + 2, y + 1, INK), px(x + 3, y + 2, INK));
  }
  head.push(px(hx + 1, hy + 3, CHEEK), px(hx + 9, hy + 3, CHEEK));
  if (mouth < .3) head.push(px(hx + 4, hy + 3, INK), px(hx + 5, hy + 2, INK), px(hx + 6, hy + 3, INK));
  else {
    head.push(px(hx + 4, hy + 2, "#4e0632"), px(hx + 5, hy + 2, "#4e0632"), px(hx + 6, hy + 2, "#4e0632"), px(hx + 5, hy + 1, "#c34a48"));
    if (mouth > .7) head.push(px(hx + 4, hy + 1, "#4e0632"), px(hx + 6, hy + 1, "#4e0632"), px(hx + 5, hy + 3, "#4e0632"));
  }

  if (mark === "!") front.push(...stamp(["aaaa", "abca", "abca", "abca", "aaaa", "abca", "aaaa"], { a: WHITE, b: "#e16052", c: "#c34a48" }, hx - 5, hy + 14));
  if (mark === "spark") for (const [i, j] of [[-2, 12], [-3, 13], [-2, 13], [-1, 13], [-2, 14]]) front.push(px(hx + i, hy + j, i === -2 && j === 13 ? WHITE : "#e3b347"));
  return hide > .5 ? [...behind, ...body, ...head, ...front, ...bobbles] : [...behind, ...body, ...bobbles, ...head, ...front];
}

const LOOP = 384;
const ease = (k: number, a: number, b: number) => smooth(span(k, a, b));
const bump = (k: number, a: number, b: number, c: number, d: number) => ease(k, a, b) - ease(k, c, d);
const within = (k: number, a: number, b: number) => k >= a && k < b;

/** The creature's own life: what it is doing at frame k. */
function idle(k: number): CaterpillarPose {
  const pose: CaterpillarPose = { sway: Math.sin(2 * Math.PI * k / 64) > .5 ? 1 : Math.sin(2 * Math.PI * k / 64) < -.5 ? -1 : 0 };
  if ([20, 100, 150, 262, 352].some((at) => within(k, at, at + 4))) pose.eyes = "shut";
  // A stretch of its back.
  if (within(k, 26, 50)) pose.hump = [Math.sin(Math.PI * span(k, 26, 50)), span(k, 26, 50)];
  // Munching: down on to the leaf, then chewing with its eyes shut for joy.
  if (within(k, 52, 112)) {
    pose.dip = bump(k, 52, 60, 68, 76);
    if (within(k, 56, 68)) pose.mouth = 1;
    if (within(k, 68, 100)) { pose.mouth = mod(k, 10) < 5 ? .5 : 0; pose.eyes = "happy"; }
    pose.look = [-1, -1];
  }
  // Up at the great butterfly: oh.
  if (within(k, 114, 166)) {
    pose.look = [-1, 1];
    if (within(k, 122, 146)) pose.mark = "spark";
  }
  // The wings go on, one and then the other, and come off again at the end.
  pose.wear = [ease(k, 164, 184) - ease(k, 350, 370), ease(k, 180, 200) - ease(k, 360, 380)];
  if (within(k, 164, 202)) { pose.look = [1, pose.wear[1] > .5 ? 1 : 0]; }
  // Three hopeful flaps, each bigger: up, then a push down that lifts it a little.
  if (within(k, 202, 270)) {
    const flaps: [number, number, number][] = [[206, .6, 1], [224, .8, 2], [242, 1, 4]];
    for (const [a, high, hop] of flaps) if (within(k, a, a + 18)) {
      pose.flap = high * (bump(k, a, a + 7, a + 7, a + 12) - .8 * bump(k, a + 7, a + 12, a + 12, a + 18));
      pose.hop = hop * bump(k, a + 8, a + 12, a + 12, a + 17);
      pose.eyes = "happy";
      pose.mouth = hop > 2 ? .5 : 0;
    }
    if (within(k, 260, 270)) pose.look = [-1, 1];
  }
  // Someone is looking! It freezes, pulls the leaves over itself, peeps out, and ducks again.
  if (within(k, 272, 284)) { pose.eyes = "wide"; pose.mark = "!"; }
  pose.hide = bump(k, 282, 290, 340, 350);
  if (pose.hide > .7) pose.eyes = "shut";
  pose.peek = bump(k, 304, 312, 318, 322) + bump(k, 328, 334, 340, 346);
  if (pose.peek > .5) { pose.eyes = "open"; pose.look = within(k, 310, 315) ? [-1, 0] : within(k, 315, 319) ? [1, 0] : [0, 0]; }
  if (within(k, 368, 380)) pose.look = [-1, 1];
  return pose;
}

/** Bits of leaf that fall as it chews. */
function crumbs(k: number): Dot[] {
  return [70, 80, 90].flatMap((at, n): Dot[] => {
    const t = k - at;
    return t >= 0 && t < 10 ? [px(-12 - (t >> 2) + (n % 2), -4 - (t >> 1), n % 2 ? RIB : LEAF_LIGHT), px(-5 + (t >> 2), -5 - (t >> 1), LEAF_LIGHT)] : [];
  });
}

export default {
  loop: LOOP,
  when: [],
  seats: [],
  least: 0,
  pose: () => ({}),
  stand: [{ x: 0, y: 0, draw: (s, k) => [...caterpillar(s, idle(mod(k, LOOP))), ...crumbs(mod(k, LOOP))] }],
} satisfies Act;
