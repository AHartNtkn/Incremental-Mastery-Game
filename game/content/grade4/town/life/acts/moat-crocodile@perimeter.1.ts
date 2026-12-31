// The moat crocodile of perimeter.1, the flowerpot castle. Snails rule that castle, so even its crocodile has a snail's
// eyes: two stalks with big round white eyeballs. It lives in the right half of the moat, facing the drawbridge.
//
// It is placed pixel by pixel, not built of solids: what is under the water is simply left out, and nothing of it casts
// a shadow on the water. An activity that meets it (`instead: "moat-crocodile@perimeter.1"`) draws it with `crocodile`, from a
// `stand` piece at the place its building.json gives it (at [3.4, -1.33, .1]).
import type { Dot, Solids } from "../../../../../src/life/draw";
import type { Act } from "../../../../../src/life/figure";

type Both<T> = T | [T, T];
/** Where a pupil looks: [-1 left .. 1 right, -1 down (toward us) .. 1 up]. */
type Look = [number, number];
export type Croc = {
  /** The eyes: 0 under water, .5 just the two eyeballs out (resting), 1 up on their stalks. */ eyes?: Both<number>;
  /** 0 under water to 1 out. */ back?: number;
  /** Snout and head, 0 under water to 1 out. */ snout?: number;
  /** Each stalk's tip, -1 to the left to 1 to the right. */ lean?: Both<number>;
  look?: Look | [Look, Look];
  /** Eyelids, 0 open to 1 shut. */ lids?: Both<number>;
  /** 0 shut to 1 a wide yawn (needs the snout out). */ mouth?: number;
  /** 0 a calm mouth to 1 beaming, with pink cheeks and happy eyes (needs the snout out). */ grin?: number;
  /** Glided so far from its place, in units, -.5 to .4. */ dx?: number;
  /** A ring spreading from where it went down: 0 none, then up to 1. */ ring?: number;
  /** The frame, for the ripples. */ t?: number;
};

const SKIN = "#72a759", TOP = "#98ca6c", JAW = "#a5da74", DEEP = "#54924f", EDGE = "#2d514a";
const WHITE = "#faf3e0", SHADE = "#c8c1c8", PUPIL = "#230820", PINK = "#eeada4", GUM = "#9e3443";
const RIPPLE = "#7bb4e0", FAINT = "#5596c4";

// How high each column stands above the water, fully out: the snout's knob of a nose, the head, the back, the tail.
const FRONT: Record<number, number> = {};
[3, 5, 5, 5, 3, 3, 3, 3, 3, 3, 4, 5, 6, 6, 6, 6, 6, 6, 6, 5].forEach((h, i) => (FRONT[i - 18] = h));
const REAR: Record<number, number> = {};
[4, 4, 5, 6, 5, 4, 6, 5, 3, 4, 3, 2].forEach((h, i) => (REAR[i + 2] = h));
[1, 2, 3, 5].forEach((h, i) => (REAR[i + 15] = h));

/** The columns the two stalks grow from. */
const EYE = [-7, 1];
const two = <T>(v: T | [T, T]): [T, T] => (Array.isArray(v) ? (v as [T, T]) : [v, v]);
const clamp = (v: number, a: number, b: number) => Math.max(a, Math.min(b, v));

export function crocodile(_s: Solids, pose: Croc = {}): Dot[] {
  const { back = 0, snout = 0, mouth = 0, grin = 0, dx = 0, ring = 0, t = 0 } = pose;
  const eyes = two(pose.eyes ?? .5), lean = two(pose.lean ?? 0), lids = two(pose.lids ?? 0);
  const seeing = pose.look ?? [-.3, 0], look = (Array.isArray(seeing[0]) ? seeing : [seeing, seeing]) as [Look, Look];
  // Pixels by column (from its middle) and height (0 is the lowest row out of the water, one above the moat's near edge).
  const cells = new Map<string, [number, number, string]>(), off = Math.round(dx * 10);
  const put = (u: number, h: number, c: string) => { if (h >= 0) cells.set(`${u},${h}`, [u, h, c]); };
  const has = (u: number, h: number) => cells.has(`${u},${h}`);

  const stalk = (i: 0 | 1): [number, number] => {
    const out = clamp(eyes[i], 0, 1);
    return [EYE[i] + Math.round(clamp(lean[i], -1, 1) * 3), Math.round(out < .5 ? -4 + out * 14 : 3 + (out - .5) * 12)];
  };
  // The stalks first, so that the head hides where they grow from.
  for (const i of [1, 0] as const) {
    const x = EYE[i], [tip, y] = stalk(i);
    for (let h = 0; h < y - 2; h++) {
      const u = Math.round(x + (tip - x) * (h / Math.max(1, y - 2)) ** 1.5);
      put(u - 1, h, EDGE); put(u, h, TOP); put(u + 1, h, SKIN); put(u + 2, h, EDGE);
    }
  }

  // The body. A part not all the way out is lowered, and what goes under is gone.
  const downF = Math.round((1 - snout) * 8), downR = Math.round((1 - back) * 8), body = new Map<string, [number, number, string]>();
  const fill = (u: number, h: number, c: string) => { if (h >= 0) body.set(`${u},${h}`, [u, h, c]); };
  // The yawn: the upper jaw swings up about its corner.
  const lift = (u: number) => (u < -6 ? Math.round(mouth * 6 * Math.min(1, (-6 - u) / 10)) : 0);
  for (const [key, top] of Object.entries(FRONT)) {
    const u = +key, up = lift(u);
    for (let h = 0; h <= top; h++) fill(u, h + (h >= 2 ? up : 0) - downF, h === top ? TOP : h < 2 && u < -5 ? JAW : SKIN);
    for (let h = 2; h < 2 + up; h++) fill(u, h - downF, h === 2 && u > -16 ? PINK : GUM);
  }
  for (const [key, top] of Object.entries(REAR)) {
    const u = +key;
    for (let h = 0; h <= top; h++) fill(u, h - downR, h === top ? TOP : SKIN);
    if (u === 5 || u === 8 || u === 11) fill(u, top - 2 - downR, DEEP);
  }
  // A dark line about it, so that it reads against the bank.
  for (const [u, h] of body.values()) for (const [a, b] of [[u - 1, h], [u + 1, h], [u, h + 1]]) if (!body.has(`${a},${b}`)) put(a, b, EDGE);
  for (const [u, h, c] of body.values()) put(u, h, c);
  const face = (u: number, h: number, c: string) => { if (body.has(`${u},${h - downF}`)) put(u, h - downF, c); };
  face(-16, 4 + lift(-16), EDGE);   // its nostril
  // The mouth: a calm line along the snout; grinning, it opens into a wide curve that turns up at the corner.
  if (mouth >= .15) face(-13, lift(-13), WHITE);
  else if (grin <= .5) {
    for (let u = -17; u <= -7; u++) face(u, 2, EDGE);
    face(-6, grin > .15 ? 3 : 2, EDGE);
    face(-13, 1, WHITE);   // its one little tooth
  } else {
    face(-18, 3, EDGE); face(-17, 2, EDGE);
    for (let u = -16; u <= -7; u++) { face(u, 2, GUM); face(u, 1, u > -13 && u < -8 ? PINK : GUM); face(u, 0, EDGE); }
    face(-6, 1, EDGE); face(-6, 2, GUM); face(-6, 3, EDGE); face(-7, 3, EDGE); face(-5, 2, EDGE); face(-5, 3, EDGE); face(-4, 4, EDGE);
    face(-13, 2, WHITE);
  }
  if (grin > .4) for (const u of [-3, -2, -1]) face(u, 2, PINK);

  // The eyes, the far one first.
  for (const i of [1, 0] as const) {
    const [tip, y] = stalk(i);
    // A round eyeball five pixels across, in its ring.
    const inside = (a: number, b: number) => Math.abs(a) <= 2 && Math.abs(b) <= 2 && Math.abs(a) + Math.abs(b) < 4;
    for (let b = -3; b <= 3; b++) for (let a = -3; a <= 3; a++)
      if (!inside(a, b) && (inside(a - 1, b) || inside(a + 1, b) || inside(a, b - 1) || inside(a, b + 1))) put(tip + a, y + b, EDGE);
    const shut = Math.round(clamp(lids[i], 0, 1) * 5), happy = grin > .6 ? 1 : 0;
    for (let b = -2; b <= 2; b++) for (let a = -2; a <= 2; a++) {
      if (!inside(a, b)) continue;
      put(tip + a, y + b, b > 2 - shut || b < -2 + happy ? (b === 2 - shut + 1 ? DEEP : SKIN) : a === 2 || b === -2 ? SHADE : WHITE);
    }
    if (shut >= 4) { for (const a of [-2, -1, 0, 1, 2]) put(tip + a, y - (Math.abs(a) < 2 ? 1 : 0), EDGE); continue; }
    // The pupil, two by two, kept inside the white.
    const [lx, ly] = look[i];
    let a = clamp(Math.round(lx * 1.6 - .5), -2, 1), b = clamp(Math.round(ly * 1.6 - .5), -2, 1);
    if ((a === -2 || a === 1) && (b === -2 || b === 1)) b += b < 0 ? 1 : -1;
    for (const p of [0, 1]) for (const q of [0, 1]) if (b + q <= 2 - shut && b + q >= -2 + happy) put(tip + a + p, y + b + q, PUPIL);
  }

  // Soft ripples where it breaks the surface, a pixel or two either side, swelling and settling.
  const water: [number, number, string][] = [];
  const beat = Math.floor(t / 16) % 2;
  for (const [u, h] of cells.values()) {
    if (h !== 0) continue;
    for (const s of [-1, 1]) {
      if (has(u + s, 0)) continue;
      for (let n = 1; n <= 2 + beat; n++) if (!has(u + s * n, 0)) water.push([u + s * n, n === 1 ? -1 : 0, n === 1 ? RIPPLE : FAINT]);
    }
  }
  const dots: Dot[] = [], dot = (u: number, h: number, c: string) => { if (u >= -23 && u <= 23) dots.push([(u + .5) / 10, 0, (h - .5) / (10 * Math.SQRT1_2), c]); };
  if (ring > 0 && ring < 1) {
    const rx = 4 + ring * 12, ry = 1 + ring * 1.6, c = ring < .55 ? RIPPLE : FAINT;
    for (let a = 0; a < 48; a++) {
      const angle = (a / 48) * 2 * Math.PI;
      if (ring > .75 && a % 4 > 1) continue;
      dot(Math.round(-3 + Math.cos(angle) * rx), Math.round(1 + Math.sin(angle) * ry), c);
    }
  }
  for (const [u, h, c] of water) dot(u + off, h, c);
  for (const [u, h, c] of cells.values()) dot(u + off, h, c);
  return dots;
}

const ease = (v: number) => { const x = clamp(v, 0, 1); return x * x * (3 - 2 * x); };
/** A value that rests between moves: each [frame, value] is reached by easing from the one before, starting at its frame. */
const track = (k: number, start: number, moves: [from: number, to: number, value: number][]) => {
  let v = start;
  for (const [a, b, to] of moves) if (k > a) v += (to - v) * ease((k - a) / (b - a));
  return v;
};
const blink = (k: number, at: number) => (k >= at && k < at + 4 ? [.6, 1, 1, .6][k - at] : 0);

/** Its own day: the eyes come up and look about, then the back and snout; a little glide, a yawn, a grin at us, and
 *  down again until only the eyes are left; then those go too, a ring spreads, and there they are where they began. */
function own(k: number): Croc {
  // Under, between the ring and coming up again, it swims back to its place unseen.
  const dx = k < 358 ? track(k, 0, [[180, 250, -.4]]) : 0;
  const eye = (late: number) => track(k - late, .5, [[40, 68, 1], [320, 348, .5], [350, 358, 0], [363, 379, .5]]);
  const lx = (late: number) => track(k - late, -.3, [[70, 76, -1], [92, 100, 1], [118, 126, -1], [176, 184, -.6], [280, 288, -.3]]);
  const ly = (late: number) => track(k - late, 0, [[92, 100, .5], [118, 126, 0], [286, 294, -1], [316, 324, 0]]);
  const sway = (late: number) => track(k - late, 0, [[72, 88, -.7], [94, 112, .7], [120, 140, 0], [182, 200, .5], [250, 268, 0]]);
  const yawn = track(k, 0, [[226, 244, 1], [258, 274, 0]]), sleepy = track(k, 0, [[226, 238, 1], [266, 276, 0]]);
  return {
    eyes: [eye(0), eye(3)], lean: [sway(0), sway(6)], look: [[lx(0), ly(0)], [lx(5), ly(3)]],
    lids: [Math.max(sleepy, blink(k, 20), blink(k, 148), blink(k, 330)), Math.max(sleepy, blink(k, 22), blink(k, 160), blink(k, 330))],
    back: track(k, 0, [[126, 154, 1], [318, 344, 0]]),
    snout: track(k, 0, [[146, 176, 1], [322, 348, 0]]),
    mouth: yawn, grin: track(k, 0, [[282, 294, 1], [312, 320, 0]]),
    dx, ring: k > 356 && k < 382 ? (k - 356) / 26 : 0, t: k,
  };
}

export default {
  loop: 384, when: [], seats: [], least: 0, pose: () => ({}),
  stand: [{ x: 0, y: 0, draw: (s, k) => crocodile(s, own(k)) }],
} satisfies Act;
