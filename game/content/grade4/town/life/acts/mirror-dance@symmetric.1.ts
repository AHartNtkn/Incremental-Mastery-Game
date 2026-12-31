/** The mirror dance in front of the butterfly house. Two take a spot each, the same way from the fold, and dance as
 *  mirror images: in until their hands meet on the line, arms up, a turn each the opposite way, a kick, a hop. Then one
 *  scratches their nose, so does the other, and the mirror gets a tickle: the leader has to sneeze the very same sneeze,
 *  and both are blown back on to their spots, sitting and laughing.
 *  Only the leader's dance is written here; the mirror's is made from it (`mirrored`, and `m` = -1 in what is drawn). */
import type { Dot, Solids, V3 } from "../../../../../src/life/draw";
import type { Act, Arm, Face, Pose } from "../../../../../src/life/figure";
import { mod, smooth, span } from "../../../../../src/life/motion";
import { px } from "../../../../../src/life/pixels";

const LOOP = 480;
/** The spots are this far from the fold (dance-spots.py, a hair in, so that both stand on whole pixels). */
const SPOT = 3.3;
/** This far from the fold their hands can just meet on it, and this far they dance. */
const TOUCH = 1.1, DANCE = 2.2;

/** The leader's distance from the fold: [frame, distance], walked from each to the next. */
const WAY: [number, number][] = [
  [0, SPOT], [22, SPOT], [36, 3.9], [52, 3.9], [66, SPOT], [70, SPOT], [100, TOUCH], [134, TOUCH], [152, DANCE],
  [398, DANCE], [412, SPOT], [LOOP, SPOT],
];
function distance(k: number): [number, boolean] {
  const i = WAY.findIndex(([f]) => f > k), [a, from] = WAY[i - 1], [b, to] = WAY[i];
  return [Math.round((from + (to - from) * smooth(span(k, a, b))) * 10) / 10, from !== to];
}

const HITS = 398;   // the sneeze goes off
const rise = (k: number, a: number, b: number, c = 6) => smooth(span(k, a, a + c)) * (1 - smooth(span(k, b - c, b)));
const blinks = (k: number) => mod(k - 9, 53) < 2;
const out = (side: -1 | 1, much: number): Arm => [side, .2 + .22 * much, 0, -.3 + .34 * much];
const raised = (side: -1 | 1, u: number): Arm => [side, .22 + .1 * u, 0, -.3 + .78 * u];
const down: Arm[] = [out(-1, 0), out(1, 0)];

type Extra = "meet" | "kick" | "scratch" | "mouth" | "laugh";
type Move = Pose & { extra?: Extra; u?: number };

/** What the leader does, facing 1 (toward the fold) or to us; their outer side is -1, their inner side 1. */
function leader(k: number): Move {
  const [d, walking] = distance(k), a: Move = { face: 1, blink: blinks(k), arms: down };
  if (walking && k < HITS) {
    a.step = Math.floor(k / 4) % 4;
    a.arms = [out(-1, .3), out(1, .3)];
  }
  if (k >= 36 && k < 52) return { ...a, face: 0, arms: [out(-1, rise(k, 36, 52)), out(1, rise(k, 36, 52))] };
  if (k >= 98 && k < 134) return { ...a, step: undefined, arms: [], extra: "meet", u: Math.sin(Math.PI * 2 * span(k, 104, 128)) * rise(k, 104, 128) };
  if (k >= 154 && k < 212) {   // outer arm up, then the inner one, then both, swaying
    const first = rise(k, 154, 174), next = rise(k, 174, 192), both = rise(k, 192, 212, 8), sway = Math.sin(2 * Math.PI * span(k, 192, 212)) * both;
    return { ...a, face: 0, lean: -.1 * first + .1 * next + .12 * sway, arms: [raised(-1, Math.max(first, both)), raised(1, Math.max(next, both))] };
  }
  if (k >= 214 && k < 246) {   // all the way round, a quarter at a time: the mirror goes the other way
    const face = ([1, 0, 3, 2, 1] as const)[Math.floor((k - 214) / 7)], side = face % 2 === 1;
    return { ...a, face, arms: side ? [out(-1, .2), out(1, .2)] : [out(-1, 1), out(1, 1)] };
  }
  if (k >= 250 && k < 286) {   // two kicks, outward
    const u = Math.sin(Math.PI * mod(span(k, 250, 268), 1));
    return { ...a, face: 0, lean: .1 * u, hop: .16 * u, arms: [raised(-1, .9 * u), raised(1, .9 * u)], extra: "kick", u };
  }
  if (k >= 288 && k < 312) {
    const u = Math.max(0, Math.sin(Math.PI * mod(span(k, 290, 300), 1))) * (k >= 290 && k < 310 ? 1 : 0);
    return { ...a, face: 0, hop: .5 * u, arms: [raised(-1, .6 * u), raised(1, .6 * u)] };
  }
  if (k >= 316 && k < 362) return { ...a, face: 0, arms: [out(-1, 0)], extra: "scratch", u: k < 340 ? Math.floor(k / 3) % 2 : 0, blink: a.blink || k >= 352 };
  if (k >= 362 && k < HITS) {   // ah... ah... AH...
    const t = k - 362, stage = Math.min(2, Math.floor(t / 12)), u = (stage + smooth((t % 12) / 7)) / 3;
    return { ...a, hop: .14 * Math.max(0, u - .66) * 3, blink: stage > 0, arms: [raised(-1, .75 * u), raised(1, .75 * u)], extra: "mouth", u: stage };
  }
  if (k >= HITS && k < 414) {   // ...CHOO: off their feet, backward
    const t = span(k, HITS, 414);
    return { ...a, face: k < 406 ? 1 : 0, hop: .75 * Math.sin(Math.PI * Math.min(1, t * 1.15)), sit: k >= 406, blink: true, arms: [raised(-1, 1), raised(1, 1)] };
  }
  if (k >= 414 && k < 456) {   // sitting on the spot, laughing
    const u = Math.floor((k - 414) / 4) % 2, hearty = k < 450;
    return {
      ...a, face: 0, sit: true, blink: hearty, hop: hearty ? .09 * u : 0, lean: hearty ? .06 * Math.sin(2 * Math.PI * (k - 414) / 21) : 0,
      arms: hearty ? [raised(-1, .45 + .35 * u), [1, -.12, .15, -.2]] : down, extra: hearty ? "laugh" : undefined, u,
    };
  }
  return { ...a, face: d === SPOT || walking ? 1 : a.face };
}

/** The leader's move as it looks in the fold's mirror: left for right. A step's other foot leads. */
function mirrored(p: Pose): Pose {
  return {
    ...p,
    face: ([0, 3, 2, 1] as const)[p.face as Face],
    dx: -(p.dx ?? 0),
    lean: -(p.lean ?? 0),
    step: p.step === undefined ? undefined : (p.step + 2) % 4,
    arms: p.arms?.map(([side, o, f, u]): Arm => [side === 1 ? -1 : 1, o, f, u]),
  };
}

/** An arm or a leg of our own, between two points. */
const limb = (s: Solids, a: V3, b: V3, mat = "black", r = .075) => {
  for (let i = 0; i <= 10; i++) s.ball(mat, a[0] + (b[0] - a[0]) * i / 10, a[1] + (b[1] - a[1]) * i / 10, a[2] + (b[2] - a[2]) * i / 10, r);
};

/** One dancer: the leader (`m` = 1), or the mirror (-1), in whom everything drawn here is flipped. */
function pose(seat: number, k: number): Pose {
  const m = seat ? -1 : 1, { extra, u = 0, ...move } = leader(k), [d] = distance(k);
  // Up on the floor's boards they come a little toward us, clear of the doorstep.
  const p: Pose = { ...move, dx: .05 + SPOT - d, dy: -.3 * smooth((SPOT - d) / .8) };
  const q: Pose = seat ? mirrored(p) : p;
  if (!extra) return q;
  const inner = (m === 1 ? 1 : -1) as -1 | 1, own = q.arms ?? [];
  // Two hidden hands, at the shoulder and straight ahead of it, tell where this kind's shoulder and front are.
  q.arms = [...own, [inner, 0, 0, 0], [inner, 0, .001, 0]];
  q.hold = (s, body, hands) => {
    const [sh, ahead] = hands.slice(own.length), deep = Math.hypot(ahead[0] - sh[0], ahead[1] - sh[1]);
    const eye = body.eyeline ?? 1.38 + body.up, dots: Dot[] = [];
    if (extra === "meet") {   // an arm out to the very line, at one height for every kind, so that the hands meet
      const at: V3 = [m * (d - .12), sh[1], .95 + .12 * u];
      limb(s, sh, at, "#8b7cac");   // lighter than their arms, to show before the dark door
      s.ball("white", ...at, .17);
    }
    if (extra === "kick") {
      const hip: V3 = [-m * .12, -.2, .4], foot: V3 = [-m * (.3 + .65 * u), -.3, .1 + .6 * u];
      limb(s, hip, foot, "black", .1);
      s.ball("black", ...foot, .2, .75);
    }
    if (extra === "scratch") {   // elbow out, a finger to the nose, rubbing
      const at: V3 = [m * (.04 + .12 * u), -deep - .18, eye - .04], elbow: V3 = [m * (deep + .28), -deep, eye - .4];
      limb(s, sh, elbow);
      limb(s, elbow, at);
      s.ball("white", ...at, .15);
      const col = Math.floor(at[0] * 10 * m), row = Math.floor((at[2] + at[1]) * 7.07);
      for (const [i, j] of [[-3, 1], [-4, 2], [-3, -1], [-4, -1]]) dots.push(px(m === 1 ? col + i : -1 - col - i, row + j, "#461c7a", at[1]));
    }
    if (extra === "mouth") {   // opening wider with each "ah"
      const col = Math.round(deep * 10) - 2, row = Math.floor((eye - deep - .2) * 7.07), size = 1 + u;
      for (let i = 0; i < size; i++) for (let j = 0; j < size; j++) {
        const c = col - i;
        dots.push(px(m === 1 ? c : -1 - c, row - j, size > 1 && j === size - 1 && i > 0 && i < size - 1 ? "#e16052" : "#4e0632", -deep));
      }
    }
    if (extra === "laugh") {
      const col = -7, row = Math.round((eye + .15) * 7.07) + u;
      // three strokes of laughter off the outer side of the head
      for (const [i, j] of [[0, 0], [-1, 0], [-2, 0], [1, 3], [0, 4], [-1, 5], [3, 5], [3, 6], [3, 7]]) {
        const c = m === 1 ? col + i - 1 : -col - i;
        dots.push(px(c, row + j - 1, "#461c7a"), px(c, row + j, "#ffffff"));
      }
    }
    return dots;
  };
  return q;
}

// ---- what is drawn about the fold
/** The fold, from seat 0. */
const FOLD = SPOT + .05;
const pair = (c: number, r: number, colour: string): Dot[] => [px(c, r, colour), px(-1 - c, r, colour)];

/** The footlights, a matching pair at a time, over stage-lights.png: a stand at (FOLD, -1.37), so that its pixel (c, r) is
 *  the building's (140 + c, 118 - r). The bulbs' middles are 7, 17, 26 and 35 columns from the fold. */
const BULBS = [6, 16, 25, 34];
function lit(k: number): number[] {
  if (k >= HITS && k < HITS + 24) return mod(k - HITS, 8) < 4 ? [0, 1, 2, 3] : [];
  if (k >= 100 && k < 134) return [0];
  if (k >= 36 && k < 52) return [3];
  if (k >= 154 && k < 362) return [Math.floor((k - 154) / 12) % 4];
  if (k >= 414 && k < 456) return [Math.floor((k - 414) / 8) % 4];
  return [];
}
const lights = (_s: Solids, k: number): Dot[] => lit(k).flatMap((i) => {
  const c = BULBS[i], dots: Dot[] = [];
  for (const [e, r, colour] of [[-1, 2, "#ffeea2"], [0, 2, "#ffffff"], [1, 2, "#ffeea2"], [-1, 1, "#ffffff"], [0, 1, "#ffffff"], [1, 1, "#ffeea2"], [-1, 0, "#ffeea2"], [0, 0, "#ffeea2"], [1, 0, "#f9cc69"],
    [0, 4, "#f4964c"], [0, 5, "#f4964c"], [-3, 3, "#f4964c"], [3, 3, "#f4964c"]] as const) dots.push(...pair(c + e, r, colour));
  return dots;
});

/** A four-pointed twinkle on the fold, its arms `n` long. */
function star(row: number, n: number, colour: string, heart: string): Dot[] {
  const dots = [...pair(0, row, heart)];
  for (let i = 1; i <= n; i++) dots.push(...pair(i, row, colour), ...pair(0, row + i, colour), ...pair(0, row - i, colour));
  return dots;
}

/** A round puff of breath `r` pixels about (c, row), and its mirror. */
function puff(c: number, row: number, r: number): Dot[] {
  const dots: Dot[] = [];
  for (let i = -r; i <= r; i++) for (let j = -r; j <= r; j++) if (i * i + j * j <= r * (r + .6))
    dots.push(...pair(c + i, row + j, i * i + j * j > (r - 1) * (r - .4) ? "#8b7cac" : "#ffffff"));
  return dots;
}

/** Over their heads and between them: the twinkle of the hands meeting, the mirror's tickle, and the sneeze. */
function marks(_s: Solids, k: number): Dot[] {
  const dots: Dot[] = [];
  // A stand at (FOLD, -.62): row 0 is the ground of the floor they dance on, and a unit up is 7 rows.
  if (k >= 106 && k < 128) dots.push(...star(16, 2 + (Math.floor(k / 4) % 2), "#ffeea2", "#ffffff"), ...pair(0, 16, "#ffffff"));
  if (k >= 340 && k < 362) {   // a tickle by the mirror's nose alone: a wriggle that comes and goes
    const col = Math.round((DANCE + .65) * 10), row = 11 + (Math.floor(k / 3) % 2);
    for (const [i, j] of [[0, 0], [1, 1], [2, 0], [3, 1], [4, 2], [0, 4], [1, 5], [2, 4], [3, 5]]) dots.push(px(col + i, row + j, "#c34a48"), px(col + i, row + j - 1, "#c34a48"));
  }
  if (k >= HITS && k < HITS + 18) {   // the two sneezes meet on the line, burst, and drift off each to its own side
    const t = (k - HITS) / 18, c = Math.round(2 + 12 * smooth(t)), r = t < .5 ? 3 : t < .8 ? 2 : 1;
    if (t < .5) {   // a burst of short strokes where they collide
      const out = 3 + Math.round(8 * t);
      for (let i = out; i < out + 3; i++) dots.push(...pair(0, 9 + i + 2, "#e16052"), ...pair(i, 9 + i, "#e16052"), ...pair(i, 9 - i, "#e16052"), ...pair(0, 9 - i - 2, "#e16052"));
    }
    dots.push(...puff(c, 9, r), ...puff(c + 3, 14, Math.max(1, r - 1)), ...puff(c + 2, 4, Math.max(1, r - 1)));
  }
  return dots;
}

export default {
  loop: LOOP,
  when: ["recess", "clubs", "evening"],
  seats: [{ x: 0, y: 0, face: 1 }, { x: 2 * FOLD, y: 0, face: 3 }],
  least: 2,
  pose,
  stand: [
    { x: FOLD, y: -1.37, draw: lights },
    { x: FOLD, y: -.62, draw: marks },
  ],
} satisfies Act;
