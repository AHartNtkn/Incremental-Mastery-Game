/** A friend calls, and the two chat at the door, all of it told with their bodies. The caller has something big to tell,
 *  hands drawing slowly apart; the other leans in, nods, looks round at us ("did you hear that?") and laughs. Then the
 *  other's turn: something tiny, made small themselves to show it, and the caller gives one soft hop of surprise. They
 *  stand a while looking about, and a quiet wave closes it. Only one of them is ever doing much. */
import type { Act, Arm, Face, Hold, Pose } from "../../../../../src/life/figure";
import { smooth, span } from "../../../../../src/life/motion";
import { px, round, stamp } from "../../../../../src/life/pixels";

const LOOP = 192;
const ease = (k: number, a: number, b: number) => smooth(span(k, a, b));
/** 0, eased up from a to b, held, and back down from c to d. */
const bump = (k: number, a: number, b: number, c: number, d: number) => ease(k, a, b) - ease(k, c, d);
const within = (k: number, ...spells: [number, number][]) => spells.some(([a, b]) => a <= k && k < b);
/** A dip of one pixel: a nod. */
const DIP = -.14;

type Hand = [out: number, forward: number, up: number];
/** Where a hand starts from and goes back to. At rest there are no arms at all, so that faces stay clear. */
const REST: Hand = [-.02, .14, -.2];
const mix = (a: Hand, b: Hand, t: number): Hand => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t];
/** The hand on our side and the far one, as whoever faces `face` (1 or 3) has them. */
const arms = (face: 1 | 3, near: Hand, far: Hand): Arm[] => {
  const q = face === 1 ? -1 : 1;
  return [[q === 1 ? -1 : 1, ...far], [q, ...near]];
};
/** Both hands alike, as seen from in front. */
const both = ([out, forward, up]: Hand): Arm[] => [[-1, out, forward, up], [1, out, forward, up]];

/** One small heart, up once from the top of the caller's head as the big news lands. */
const heart: (k: number) => Hold = (k) => (s) => {
  const t = span(k, 40, 62);
  if (t < 0 || t >= 1) return [];
  const top = Math.max(...s.list.map((q) => q.hi[2]));
  const row = Math.floor(top * 7.07) + 5 + round(6 * t), col = -1 + round(Math.sin(t * 5));
  return t > .85 ? [px(col - 1, row, "#e8637a"), px(col + 1, row, "#e8637a")]
    : stamp([".a.a.", "alaaa", ".aaa.", "..a.."], { a: "#d9483f", l: "#ffb0b8" }, col - 2, row + 2);
};

/** The caller, on the left. */
function caller(k: number): Pose {
  let face: Face = 1, hop = 0, dx = 0, shown: Arm[] | undefined;

  // "It was THIS big": turned our way, hands together, then drawn slowly wide apart, up on the toes.
  if (within(k, [14, 64])) {
    face = 0;
    const ready = bump(k, 13, 19, 58, 65), wide = bump(k, 20, 42, 54, 62);
    shown = both(mix(mix(REST, [-.2, .3, -.16], ready), [.53, 0, .14], wide));
    hop = .15 * bump(k, 32, 40, 52, 58);
  }

  // Listening: comes a little closer to see the tiny thing...
  dx += .2 * bump(k, 112, 122, 142, 150);
  // ...and hops, once and softly, hands flung a little apart.
  if (k >= 132 && k < 141) {
    const u = Math.sin(Math.PI * (k - 131) / 10);
    hop = .42 * u;
    shown = arms(1, mix(REST, [.14, -.34, -.04], u), mix(REST, [.1, .4, -.02], u));
  } else if (k === 131 || k === 141) hop = DIP;

  // Looks about.
  if (within(k, [150, 161])) face = 2;

  // The quiet wave: round to us, the hand on the friend's side raised high and rocking twice.
  if (within(k, [170, 189])) {
    face = 0;
    const up = bump(k, 169, 175, 184, 189), rock = .1 * Math.sin((k - 175) * Math.PI / 4) * bump(k, 173, 176, 182, 185);
    shown = [[1, ...mix([.02, 0, -.1], [.3 + rock, 0, .44], up)]];
  }

  return { face, dx, hop, arms: shown, hold: heart(k), blink: within(k, [5, 7], [66, 68], [106, 108], [134, 137], [156, 158], [179, 181]) };
}

/** The friend at home, on the right. */
function friend(k: number): Pose {
  let face: Face = 3, hop = 0, shown: Arm[] | undefined;
  // Leans in to hear it, and nods twice.
  let dx = -.2 * bump(k, 22, 34, 54, 62);
  if (within(k, [42, 45], [49, 52])) hop = DIP;

  // Round to us, and a slow double blink: did you hear that?
  if (within(k, [64, 82])) face = 0;

  // Back again, and laughs: a small shake, in two goes.
  const laughing = within(k, [85, 95], [98, 104]);
  if (laughing) {
    const beat = Math.floor((k - 85) / 2) % 2;
    hop = beat ? 0 : DIP;
    dx += beat ? 0 : .1;
  }

  // Their turn: "it was only THIS big". Both hands come close, a hair apart, and they shrink down over them.
  const small = bump(k, 108, 117, 142, 149);
  if (small > .05) shown = arms(3, mix(REST, [-.25, .45, -.13], small), mix(REST, [-.25, .45, -.17], small));
  if (k >= 116 && k < 144) hop = DIP;
  dx -= .1 * bump(k, 118, 124, 140, 146);

  // Looks away up the street.
  if (within(k, [157, 168])) face = 1;
  // Nods goodbye to the wave.
  if (within(k, [181, 184])) hop = DIP;

  return { face, dx, hop, arms: shown, blink: laughing || within(k, [18, 20], [68, 71], [75, 78], [124, 126], [163, 165], [188, 190]) };
}

export default {
  loop: LOOP,
  when: ["morning", "recess", "lunch", "clubs", "evening"],
  seats: [{ x: -.9, y: 0, face: 1 }, { x: .9, y: 0, face: 3 }],
  least: 2,
  pose: (seat, k) => (seat ? friend : caller)(k),
} satisfies Act;
