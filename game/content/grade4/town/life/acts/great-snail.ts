/** The great snail of perimeter.1, whose walk round the roof is the perimeter. It breathes, its eyes sway and look
 *  about, each at its own time, and once a petal lands on one, which it draws in until the petal is gone.
 *  `snail` draws it in any pose, for the activities that meet it. It faces right; snail(s, {}) is it at rest. */
import type { Dot, Solids, V3 } from "../../../../../src/life/draw";
import type { Act } from "../../../../../src/life/figure";
import { mod, span, swing } from "../../../../../src/life/motion";
import { C45, px, spot, stamp } from "../../../../../src/life/pixels";

/** One eye on its stalk. [0] of a pose's two is the one nearer the shell, [1] the one in front. */
export type Eye = {
  /** How far its top leans, in units, + to the right: -.45 to .45. */ lean?: number;
  /** Added to the stalk's height, in units: -.75 (drawn in) to .45 (craning). */ tall?: number;
  /** Where the pupil looks, each -1 to 1: right, then up. */ look?: [number, number];
  /** How far the lid is down: 0 open to 1 shut. */ shut?: number;
};
export type SnailPose = {
  eyes?: [Eye, Eye];
  /** Head and neck reaching right, in units: 0 to 2 (past 1.8 give `from` some room, see below). */ stretch?: number;
  /** Head lowered, in units: 0 to .8 (the chin on the grass). */ low?: number;
  /** 0 smiling to 1 wide open. To munch, go gently between 0 and .7. */ mouth?: number;
  /** 0 to 1, a breath in: the shell swells and the head rises. */ breath?: number;
  /** 0 to 1: a gleam on the shell, longer as it grows, and sparkles from .6. */ shine?: number;
};

const S = 1.34;
/** The snail about `from`, which is its own (0, 0, 0) as the picture being drawn sees it. A picture reaches 5 units to
 *  each side of its stand piece: for a long stretch put the piece .5 right of the snail and give from = [-.5, 0, 0]. */
export function snail(s: Solids, pose: SnailPose, from: V3 = [0, 0, 0]): Dot[] {
  const { eyes = [{}, {}], stretch = 0, low = 0, mouth = 0, breath = 0, shine = 0 } = pose;
  const [X, Y, Z] = from, dots: Dot[] = [];
  s.floor = [X - 3.75, X + 5.35, Y - 5.4, Y + .45];   // the roof it is on
  // Places in the small snail's measure, S times as large here.
  const at = (x: number, y: number, z: number): V3 => [X + S * x, Y + S * y, Z + S * z];
  const ball = (mat: string, x: number, y: number, z: number, r: number, tall = 1) => s.ball(mat, ...at(x, y, z), S * r, tall);
  const e = stretch / S, d = low / S - .03 * breath, hx = 1.62 + e, hz = 1.15 - d;

  for (let i = 0; i < 9; i++) ball("bread", -1.3 + i * .3 + .45 * e * (i / 8) ** 2, 0, .18, .3, .8);
  const nz = .55 - .4 * d, nx = 1.4 + .55 * e;
  ball("bread", nx, -.05, nz, .48 - .03 * e);
  // The neck, drawn out between the body and the head; at rest it is inside them.
  for (let i = 1; i < 6; i++) {
    const t = i / 6;
    ball("bread", 1.25 + (hx - 1.25) * t, -.05 - .08 * t, .45 + (hz - .45) * t * t, .4 + .06 * t);
  }
  ball("bread", hx, -.15, hz, .62);

  // The mouth: its smile, or an opening with a tongue in it.
  if (mouth < .12) {
    const [c, r] = spot(at(hx + .17, -.8, .92 - d));
    for (const [i, j] of [[-3, 1], [-2, 0], [-1, -1], [0, -1], [1, -1], [2, 0]]) dots.push(px(c + i, r + j, "#4e2c2f", Y));
  }
  else {
    // A round opening under the same upturned corners, with a tongue in the bottom of it.
    const open = Math.min(1, mouth), [c, r0] = spot(at(hx + .17, -.8, .92 - d)), h = 3 + Math.round(3 * open), r = r0 + 1 + Math.round(2 * open);
    dots.push(px(c - 4, r + 1, "#4e2c2f", Y), px(c + 3, r + 1, "#4e2c2f", Y));
    for (let j = 0; j < h; j++) {
      const narrow = j === h - 1 ? 2 : j === h - 2 || (j === 0 && h > 4) ? 1 : 0;
      for (let i = -3 + narrow; i <= 2 - narrow; i++) dots.push(px(c + i, r - j, j >= h - 2 && i > -3 + narrow && i < 2 - narrow ? "#d89898" : "#4e0632", Y));
    }
  }
  ball("pink", hx + .44, -.7, hz + .01, .15);

  [-.32, .4].forEach((dx, n) => {
    const { lean = 0, tall = 0, look = [0, 0], shut = 0 } = eyes[n];
    const x = hx + dx, h = .55 + tall / S, bend = lean / S;
    for (let i = 0; i < 6; i++) s.box("bread", ...at(x + bend * ((i + .5) / 6) ** 1.5, -.1, 1.55 - d + h * i / 6), S * .16, S * .16, S * h / 6 + .01);
    const ex = x + bend, ez = 2.3 - d + tall / S;
    ball("white", ex, -.15, ez, .33);
    // The pupil slides over the white of the eye.
    const v: V3 = [.06 + .2 * look[0], -.31, .12 + .17 * look[1]], far = .338 / Math.hypot(...v);
    ball("black", ex + v[0] * far, -.15 + v[1] * far, ez + v[2] * far, .16);
    if (shut > .05) dots.push(...lid(at(ex, -.15, ez), S * .33, Math.min(1, shut), Y));
  });

  // The shell, swelling upward from where it sits.
  const g = 1 + .035 * breath, sz = (dz: number) => .18 + (1.12 + dz) * g;
  s.disc("purple", ...at(-.22, -.35, sz(0)), S * 1.12 * g, S * .7);
  ([["pink", .86, .07, -.05], ["purple", .61, .14, -.09], ["pink", .38, .09, -.04], ["purple", .17, .05, 0]] as const)
    .forEach(([mat, r, dx, dz], j) => s.disc(mat, ...at(-.22 + dx, -.45 - .08 * j, sz(dz)), S * r * g, S * .2));
  if (shine > .02) dots.push(...gleam(at(-.22, -.45, sz(0)), S * g, Math.min(1, shine), Y));
  return dots;
}

/** A lid drawn down over an eye of radius r about p; shut, a lash line curves across it. */
function lid([x, y, z]: V3, r: number, shut: number, depth: number): Dot[] {
  const cx = x * 10, cy = (y + z) * C45 * 10, R = r * 10 + .15, edge = cy + R - 2 * R * shut, dots: Dot[] = [];
  for (let i = Math.floor(cx - R); i <= cx + R; i++) for (let j = Math.floor(cy - R); j <= cy + R; j++) {
    const u = i + .5 - cx, v = j + .5 - cy;
    if (u * u + v * v > R * R) continue;
    if (shut > .9) {
      const lash = j === Math.floor(cy - 1.2 + .14 * u * u) && Math.abs(u) < R - 1;
      dots.push(px(i, j, lash ? "#4e2c2f" : v > 1 && u < 0 ? "#e4bd83" : v < -2.2 ? "#b09078" : "#d7ae76", depth));
    } else if (j + .5 > edge) dots.push(px(i, j, j + .5 < edge + 1 ? "#8b5846" : "#d7ae76", depth));
  }
  return dots;
}

/** Light on a polished shell: a curve up its left shoulder, then little stars. p is the middle of its face. */
function gleam([x, y, z]: V3, size: number, shine: number, depth: number): Dot[] {
  const cx = x * 10, cy = (y + z) * C45 * 10, dots: Dot[] = [];
  const put = (u: number, v: number, colour: string) => dots.push(px(Math.floor(cx + u), Math.floor(cy + v), colour, depth));
  const R = .98 * size * 10, sweep = 20 + 55 * shine;
  for (let a = 138 - sweep / 2; a <= 138 + sweep / 2; a += 4) {
    const c = Math.cos(a * Math.PI / 180), q = Math.sin(a * Math.PI / 180);
    put(R * c, R * q, Math.abs(a - 138) < sweep / 4 ? "#faf3e0" : "#c8c1c8");
    if (shine > .45 && Math.abs(a - 138) < sweep / 5) put((R - 1) * c, (R - 1) * q, "#ac98c4");
  }
  const star = (u: number, v: number, arm: number) => {
    put(u, v, "#ffffff");
    for (let i = 1; i <= arm; i++) for (const [a, b] of [[i, 0], [-i, 0], [0, i], [0, -i]]) put(u + a, v + b, i === 1 ? "#faf3e0" : "#ffeea2");
  };
  if (shine > .6) star(-R * .75, R * .8, shine > .85 ? 3 : 2);
  if (shine > .75) star(R * .55, R * .25, shine > .9 ? 2 : 1);
  if (shine > .9) star(-R * .25, -R * .55, 1);
  return dots;
}

const LOOP = 192;
const ease = (k: number, a: number, b: number) => swing(span(k, a, b));
/** Up between a and b, held, and down again between c and d. */
const bump = (k: number, a: number, b: number, c: number, d: number) => ease(k, a, b) - ease(k, c, d);
const wave = (k: number, period: number) => Math.sin(2 * Math.PI * k / period);

/** The creature's own life: what it is doing at frame k. */
function idle(k: number): SnailPose {
  // The petal: watched coming by the back eye, felt by the front one, which ducks away and peeps up again.
  const watch = bump(k, 76, 90, 136, 152), feel = bump(k, 101, 107, 111, 116), duck = bump(k, 111, 118, 134, 144);
  const spring = bump(k, 140, 146, 146, 154), glad = bump(k, 152, 158, 166, 172);
  const blink = (at: number) => bump(k, at, at + 3, at + 4, at + 8);
  return {
    breath: .5 - .5 * Math.cos(2 * Math.PI * k / 48),
    mouth: .4 * bump(k, 112, 118, 126, 134),
    eyes: [{
      lean: .16 * wave(k, 96) * (1 - watch) + .24 * watch,
      tall: .07 * wave(k, 64) + .1 * watch,
      look: [-.9 * bump(k, 16, 24, 40, 48) + watch, .9 * bump(k, 72, 80, 90, 104) - .2 * duck],
      shut: Math.max(blink(54), glad, blink(180)),
    }, {
      lean: -.13 * wave(k, 64) * (1 - feel - duck),
      tall: .06 * wave(k, 96) - .72 * duck + .2 * spring,
      look: [.8 * bump(k, 30, 38, 56, 66) - .3 * feel, .7 * bump(k, 30, 38, 56, 66) + feel],
      shut: Math.max(blink(57), bump(k, 113, 118, 130, 138), glad, blink(183)),
    }],
  };
}

/** A pink petal: down on to the front eye, left in the air as the eye ducks, and away on the breeze. */
function petal(k: number): Dot[] {
  const t = mod(k, LOOP);
  if (t < 70 || t >= 158) return [];
  // Where the front eye's top is.
  const top: [number, number] = [S * 2.02, S * 2.3 + .44 + .5];
  let x = top[0], z = top[1], flat = true;
  if (t < 100) {
    const a = (t - 70) / 30;
    x += .9 * (1 - a) + .35 * Math.sin(a * Math.PI * 3) * (1 - a); z += 2.3 * (1 - a);
    flat = Math.floor(t / 6) % 2 === 0;
  } else if (t < 116) z += .03 * wave(idle(t).breath ?? 0, 4);
  else {
    const a = (t - 116) / 42;
    x += 2.1 * a + .25 * Math.sin(a * Math.PI * 4); z += -1.6 * a * a + .5 * Math.sin(a * Math.PI);
    flat = Math.floor(t / 6) % 2 === 0;
  }
  const [c, r] = spot([x, -.7, z]);
  return flat
    ? stamp(["..aabb..", "caaaaabb", "ccaaaaa.", "..cccc.."], PINK, c - 4, r + 2, -.7)
    : stamp(["....ab", "..aabb", ".aaaa.", "caaa..", "ccc..."], PINK, c - 3, r + 2, -.7);
}
const PINK = { a: "#eeada4", b: "#faf3e0", c: "#c34a48" };

export default {
  loop: LOOP,
  when: [],
  seats: [],
  least: 0,
  pose: () => ({}),
  stand: [{ x: 0, y: 0, draw: (s, k) => [...snail(s, idle(mod(k, LOOP))), ...petal(k)] }],
} satisfies Act;
