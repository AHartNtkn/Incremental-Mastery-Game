/** Knock and run at the castle of a snail (buildings/perimeter.1): a look both ways, three knocks on the snail-shell
 *  knocker, a scamper, and hiding with hands over the eyes, as if that did it. A peek, a wait, another peek. Nobody
 *  comes: the only one at home is the snail, and it is still on its way. So: a puzzled look at the house, a shrug, and
 *  back to where they came in. */
import { MATERIALS, type Dot, type Solids, type V3 } from "../../../../../src/life/draw";
import type { Act, Arm, Body, Face, Hold, Pose } from "../../../../../src/life/figure";
import { span, swing } from "../../../../../src/life/motion";
import { px, spot, stamp } from "../../../../../src/life/pixels";

const LOOP = 264;
const ease = (k: number, a: number, b: number) => swing(span(k, a, b));
const mix = (a: number, b: number, t: number) => a + (b - a) * t;
const within = (k: number, a: number, b: number) => k >= a && k < b;

/** The frames at which the knocker is struck. */
const KNOCKS = [62, 76, 90];
/** Where they knock from, and where they hide. Both keep to the doorstep and the grass or the bridge. */
const BY_DOOR = -.72, HIDE: [number, number] = [.12, -1.12];
/** How far they squat: three pixels. */
const SQUAT = .424;

// ---- Arms of their own, since each kind has its shoulders and eyes somewhere else. ----

function limb(s: Solids, a: V3, b: V3) {
  for (let i = 0; i < 7; i++) s.ball("black", mix(a[0], b[0], i / 6), mix(a[1], b[1], i / 6), mix(a[2], b[2], i / 6), .075);
}
/** No reach at all: what the hold is then given as hands are the two shoulders. */
const SHOULDERS: Arm[] = [[-1, 0, 0, 0], [1, 0, 0, 0]];

/** The knocking arm: drawn back, then forward to the shell. */
const knocking = (reach: number): Hold => (s, _p, hands) => {
  const [x, y, z] = hands[0];
  const to: V3 = [x + mix(.18, .5, reach), y - .06, Math.min(z + .46, Math.max(z - .05, 1.55 - y))];
  limb(s, [x, y, z], to);
  s.ball("black", ...to, .12);
};

/** A hand over the eyes, fingers up. */
const MITT = ["h.h",
              "hdh",
              "hhh",
              ".dd"];
const SKIN = { h: "#8b7cac", d: "#4c3d48" };
const flip = (rows: string[]) => rows.map((r) => [...r].reverse().join(""));

/** Squatting with their hands over their eyes. `down` is how far down they are, 0 to 1; `up` how far the hands have
 *  come up to the face; `left` and `right` how far each hand has been taken aside to peek. */
const hiding = (down: number, up: number, left: number, right: number): Hold => (s, p: Body, hands) => {
  const solid = s.list.filter((q) => !(q.colour === MATERIALS.black && q.lo[2] < .1));
  const front = -Math.min(...solid.filter((q) => q.colour !== MATERIALS.black).map((q) => q.lo[1]));
  const half = Math.abs(hands[0][0] - hands[1][0]) / 2;
  const d = SQUAT * down, eyes = p.eyeline ?? Math.max(...solid.map((q) => q.hi[2])) - .2;
  if (d > .05) {
    // Bent legs in place of straight ones: two feet turned out, under the body.
    s.list = solid;
    for (const q of [-1, 1]) {
      s.ball("black", q * .27, -.14, d + .09, .14, .75);
      s.ball("black", q * .25, -.02, d + .2, .09);
    }
  }
  const dots: Dot[] = [], y = -front - .06, [, row] = spot([0, -front, eyes]);
  for (const [n, q, aside] of [[0, -1, left], [1, 1, right]] as const) {
    const shoulder = hands[n];
    // Where the hand is: hanging by the side, then over the eye, or slid down and out to peek past it.
    const c = Math.round(mix(q * (half * 10 + 1), q < 0 ? -4 : 1, up) + q * 2.4 * aside);
    const r = Math.round(mix(spot([0, -front, shoulder[2] - .35])[1], row + 2, up) - 3.4 * aside);
    const wrist: V3 = [(c + 1.5) / 10, y + .08, (r - 2.5) / (10 * Math.SQRT1_2) - y - .08];
    const elbow: V3 = [q * (half + .16), -front * .55, mix(shoulder[2] - .25, Math.min(shoulder[2], eyes) - .3, up)];
    limb(s, shoulder, elbow);
    limb(s, elbow, wrist);
    dots.push(...stamp(q < 0 ? MITT : flip(MITT), SKIN, c, r, y));
  }
  p.pose.hop = (p.pose.hop ?? 0) - d;
  return dots;
};

/** A question mark over their head. */
const ASK = [".aaa.",
             "a...a",
             "...a.",
             "..a..",
             ".....",
             "..a.."];
const asking = (rise: number): Hold => (s) => {
  const top = Math.max(...s.list.map((q) => q.hi[2])), [, row] = spot([0, 0, top]);
  const at = row + 5 + Math.round(rise * 2);
  return [...stamp(ASK, { a: "#230820" }, 4, at - 1, -.5), ...stamp(ASK, { a: "#ffeea2" }, 3, at, -.5)];
};

/** Empty hands, turned up. */
const palms: Hold = (s, _p, hands) => { for (const [x, y, z] of hands) s.ball("black", x, y, z + .06, .13, .8); };

function pose(_seat: number, k: number): Pose {
  const blink = [8, 9, 34, 35, 100, 101, 170, 171, 196, 197, 214, 215, 250, 251].includes(k);
  // At the door, back to us; a look over one shoulder and the other, and at us: the coast is clear.
  if (k < 40) {
    const face: Face = within(k, 12, 22) ? 3 : within(k, 22, 30) ? 1 : within(k, 30, 40) ? 0 : 2;
    return { face, blink, lean: within(k, 14, 22) ? -.04 : within(k, 24, 30) ? .04 : 0 };
  }
  // A tiptoe to the side of the knocker.
  if (k < 52) return { face: 3, dx: BY_DOOR * ease(k, 40, 52), step: Math.floor(k / 3) % 4, hop: k % 6 < 3 ? .08 : 0 };
  // Knock. Knock. Knock.
  if (k < 98) {
    const reach = Math.max(...KNOCKS.map((at) => ease(k, at - 6, at) - ease(k, at + 2, at + 8)));
    return { face: 1, dx: BY_DOOR, blink, arms: SHOULDERS, hold: knocking(reach) };
  }
  // Eek! A start, and off.
  if (k < 106) return { face: 0, dx: BY_DOOR, hop: .28 * Math.sin(Math.PI * span(k, 98, 106)), arms: [[-1, .34, 0, .3], [1, .34, 0, .3]] };
  if (k < 124) {
    const t = ease(k, 106, 124), bob = Math.floor((k - 106) / 3) % 2;
    return {
      face: 0, dx: mix(BY_DOOR, HIDE[0], t), dy: HIDE[1] * t, step: Math.floor((k - 106) / 3) % 4, hop: bob ? .14 : 0,
      arms: [[-1, .36, 0, bob ? .1 : -.08], [1, .36, 0, bob ? -.08 : .1]],
    };
  }
  const here = { face: 0 as Face, dx: HIDE[0], dy: HIDE[1] };
  // Hide! One peek with one eye, a long wait, a longer peek with the other, and then with both.
  if (k < 204) {
    const down = ease(k, 124, 131) - ease(k, 196, 204), up = ease(k, 125, 133) - ease(k, 196, 204);
    const left = ease(k, 150, 158) - ease(k, 166, 172) + ease(k, 188, 194), right = ease(k, 176, 182) * (1 - ease(k, 196, 204));
    const shiver = within(k, 134, 148) && Math.floor(k / 4) % 2 ? .025 : 0;
    return { ...here, blink: [162, 163, 192, 193].includes(k), lean: shiver + .05 * (ease(k, 152, 158) - ease(k, 166, 172)), arms: SHOULDERS, hold: hiding(down, up, left * (1 - ease(k, 196, 204)), right) };
  }
  // Nobody? They look up at the house...
  if (k < 226) {
    const scratch = .06 * Math.sin((k - 204) / 1.8);
    return { ...here, face: 2, lean: -.07 * ease(k, 204, 210), arms: k >= 210 ? [[1, .2 + scratch, 0, .46]] : [], hold: k >= 209 ? asking(ease(k, 209, 216)) : undefined };
  }
  // ...then at us, and shrug.
  if (k < 244) {
    const s = ease(k, 228, 233) - ease(k, 238, 243);
    const arms: Arm[] = [-1, 1].map((q): Arm => [q as -1 | 1, .12 + .3 * s, 0, -.32 + .48 * s]);
    return { ...here, blink: within(k, 232, 238), hop: .14 * s, arms, hold: s > .5 ? palms : undefined };
  }
  // Back to where they came in.
  if (k < 258) {
    const t = ease(k, 244, 258);
    return { face: 2, dx: HIDE[0] * (1 - t), dy: HIDE[1] * (1 - t), step: Math.floor(k / 3) % 4 };
  }
  return { face: 2, blink };
}

// ---- The knocker and its sound. ----

/** The shell as building.png has it, its left column and top row from the foot of the door, and the door behind it. */
const SHELL = [".saas.",
               "aaaaaa",
               "aabbba",
               "aabbba",
               ".aaaa."];
const PINK = { s: "#eeada4", a: "#b47a8f", b: "#5e448b" }, DOOR = "#437454";
/** The stand's place, so that its picture's foot is the foot of the door. */
const AT_DOOR = .4;

/** It swings up off the door before each knock and comes down on it. */
function knocker(_s: Solids, k: number): Dot[] | void {
  const lift = Math.max(...KNOCKS.map((at) => (within(k, at - 5, at) ? 2 : within(k, at + 3, at + 6) ? 1 : 0)));
  if (!lift) return;
  return [...stamp(SHELL, Object.fromEntries(Object.keys(PINK).map((c) => [c, DOOR])), -3, 9), ...stamp(SHELL, PINK, -3, 9 + lift)];
}

/** Small soft rings going out from the shell, on the side away from whoever knocks. */
function rings(_s: Solids, k: number): Dot[] {
  return KNOCKS.flatMap((at) => {
    const t = span(k, at, at + 13);
    if (t < 0 || t >= 1) return [];
    const r = 4.5 + 4.5 * swing(t), colour = t < .5 ? "#faf3e0" : "#b0d3db";
    const seen = new Map<string, Dot>();
    for (let a = -40; a <= 130; a += 6) {
      if (t > .65 && Math.floor((a + 40) / 24) % 2) continue;
      const c = Math.floor(r * Math.cos((a * Math.PI) / 180)), q = 7 + Math.round(r * .9 * Math.sin((a * Math.PI) / 180));
      seen.set(`${c},${q}`, px(c, q, colour));
    }
    return [...seen.values()];
  });
}

export default {
  loop: LOOP,
  when: [],
  seats: [{ x: 0, y: 0, face: 2 }],
  least: 1,
  pose,
  stand: [{ x: 0, y: AT_DOOR, draw: knocker }, { x: 0, y: AT_DOOR - .01, draw: rings }],
} satisfies Act;
