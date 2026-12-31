/** A small moment at the toss house's prize booth: someone steps up under the pig, pushes their nose up with a finger and
 *  oinks. Waits, a hand cupped to an ear. Oinks louder, on tiptoe. The pig stares straight ahead. A shrug, and they turn to
 *  go; behind their back the snout swells, the cheeks fill, and out comes one enormous oink that lifts them off both feet.
 *  They spin round: the pig is quite still again, except for one wink. They back away. */
import type { Dot, Solids } from "../../../../../src/life/draw";
import type { Act, Arm, Body, Hold, Pose } from "../../../../../src/life/figure";
import { mod, span, swing } from "../../../../../src/life/motion";
import { px, stamp } from "../../../../../src/life/pixels";

const LOOP = 276;
const mix = (a: number, b: number, t: number) => a + (b - a) * t;
const ease = (k: number, a: number, b: number) => swing(span(k, a, b));

/** When things happen. */
const UP = 10, NOSE = 30, EAR = 58, LOUD = 82, STARE = 110, SHRUG = 134, GO = 150, SWELL = 162, BLAST = 182, LAND = 202, SPIN = 208, WINK = 222, BACK = 236, HOME = 254;
/** The two oinks of each try. */
const SOFT = [NOSE + 8, NOSE + 18], HARD = [LOUD + 8, LOUD + 18];

// A small step up to the window; off the other way; blown further; backing off; and, all quiet, back to their spot.
const X = (k: number) => .15 * ease(k, UP, NOSE - 2) - .65 * ease(k, GO, BLAST - 2) - .55 * ease(k, BLAST, BLAST + 8) - .15 * ease(k, BACK, BACK + 14) + (.15 - .65 - .55 - .15) * -ease(k, HOME, LOOP - 2);

// ---- What is theirs: the finger, the little snout, the cupped hand and their own oinks, fitted to each kind. ----

const PINK = "#eeada4", ROSE = "#d89898", MAUVE = "#b47a8f", RED = "#c34a48", DEEP = "#7c2938", CREAM = "#faf3e0", INK = "#10142b", DUSK = "#926e83";

/** Strokes fanning up toward the pig from (x, z), as a sound does. */
function marks(x: number, y: number, z: number, t: number, loud: boolean): Dot[] {
  if (t < 0 || t >= 1) return [];
  const from = (loud ? .3 : .22) + (loud ? .25 : .14) * swing(t), long = loud ? 5 : 3, m: Dot[] = [];
  for (const a of [.05, .65, 1.25]) for (let i = 0; i < long; i++) {
    const r = from + i * .1, dx = r * Math.cos(a), dz = r * Math.sin(a) * 1.41;
    m.push([x + dx, y, z + dz, i === long - 1 ? CREAM : PINK]);
    if (loud) m.push([x + dx + (a > 1 ? .1 : 0), y, z + dz - (a > 1 ? 0 : .14), RED]);
  }
  return m;
}

const fingering = (k: number) => (k >= NOSE && k < EAR - 2) || (k >= LOUD && k < STARE - 2);

const held = (k: number): Hold => (s: Solids, p: Body, hands) => {
  const top = Math.max(...s.list.map((q) => q.hi[2])), eyes = p.eyeline ?? top - .5;
  const level = s.list.filter((q) => q.hi[2] > eyes - .25 && q.lo[2] < eyes);
  const front = -Math.min(-.15, ...level.map((q) => q.lo[1])), side = Math.max(.15, ...level.map((q) => q.hi[0]));
  const dots: Dot[] = [];
  const arm = (tx: number, ty: number, tz: number) => {
    const [x, y, z] = hands[0];
    for (let i = 0; i <= 8; i++) s.ball("black", mix(x, tx, i / 8), mix(y, ty, i / 8), mix(z, tz, i / 8), .075);
    s.ball("black", tx, ty, tz, .1);
  };
  if (fingering(k) && hands.length) {
    // Turned to us to do it properly: a finger under the nose, and the nose pushed up into a little pink snout.
    const z = eyes - .17 + p.up, y = -front - .03;
    arm(-.14, y, z - .3);
    ["_mmm_", "mPPPm", "mnPnm", "_mmm_"].forEach((row, j) => [...row].forEach((q, i) => { if (q !== "_") dots.push([(i - 2) * .1, y, z - (j - .5) * .142, PIG[q]]); }));
    for (const at of k < EAR ? SOFT : HARD) dots.push(...marks(side, y, z, (k - at) / 9, k >= LOUD));
  }
  if (k >= EAR && k < LOUD - 2 && hands.length) {
    // A hand cupped behind the ear on the pig's side: fingers curled round, open to the pig.
    const x = side + .12, z = eyes + p.up;
    arm(x, -.12, z - .2);
    for (const [dx, dz] of [[0, -.14], [-.1, 0], [-.1, .14], [0, .28], [.1, .28]]) dots.push([x + dx, -front - .1, z + dz, INK]);
    dots.push([x, -front - .1, z, ROSE], [x, -front - .1, z + .14, ROSE]);
  }
  // Startled out of their skin: strokes under their feet.
  if (k >= BLAST + 3 && k < BLAST + 15) for (const dx of [-.3, 0, .3]) for (const dz of [0, .14]) dots.push([dx, -.3, -.02 - dz - (p.pose.hop ?? 0) * .55, CREAM]);
  return dots;
};

function pose(_i: number, k: number): Pose {
  const p: Pose = { dx: X(k), hold: held(k), blink: [6, 7, 72, 73, 122, 123, 255, 256].includes(k) };
  const reach: Arm[] = [[-1, 0, 0, 0]];
  if (k < UP) return p;
  if (k < NOSE - 2) return { ...p, step: Math.floor((k - UP) / 3) % 4 };
  if (fingering(k)) {
    const loud = k >= LOUD, calls = loud ? HARD : SOFT, calling = calls.some((at) => k >= at && k < at + 6);
    return { ...p, face: 0, arms: reach, blink: calling, lean: calling ? (loud ? -.07 : -.03) : 0, hop: loud ? (calling ? .22 : .1 * ease(k, LOUD, LOUD + 6)) : 0 };
  }
  // Is that an answer? Turned to us, an ear to the pig.
  if (k >= EAR && k < LOUD - 2) return { ...p, face: 0, arms: [[1, 0, 0, 0]], lean: .09 * ease(k, EAR, EAR + 6) };
  if (k < SHRUG) return p;
  if (k < GO) {
    const t = ease(k, SHRUG, SHRUG + 5) - ease(k, GO - 5, GO);
    return { ...p, face: 0, arms: [[-1, .12 + .28 * t, 0, -.32 + .36 * t], [1, .12 + .28 * t, 0, -.32 + .36 * t]], hop: .07 * t, blink: k >= SHRUG + 6 && k < SHRUG + 9 };
  }
  // Off they trudge, none the wiser.
  if (k < BLAST) return { ...p, face: 3, step: k < BLAST - 4 ? Math.floor((k - GO) / 4) % 4 : undefined };
  if (k < LAND) {
    const t = span(k, BLAST, LAND - 2), h = t < 1 ? Math.sin(Math.PI * Math.min(1, t) ** .8) : 0;
    return { ...p, face: 3, hop: 1.1 * h, lean: .1 * h, blink: k >= LAND - 3, arms: [[-1, .3, 0, .36], [1, .3, 0, .36]] };
  }
  if (k < SPIN) return { ...p, face: 3, blink: k < LAND + 4 };
  // Round they spin.
  if (k < SPIN + 8) return { ...p, face: k < SPIN + 4 ? 0 : 1, hop: .15 * Math.sin(Math.PI * span(k, SPIN, SPIN + 8)) };
  const wary: Arm[] = [[-1, .08, .22, -.12], [1, .08, .22, -.12]];
  if (k < BACK) return { ...p, arms: k >= WINK + 6 ? wary : [], lean: -.05 * ease(k, WINK + 4, WINK + 10) };
  if (k < BACK + 14) return { ...p, arms: wary, lean: -.05, step: 3 - Math.floor((k - BACK) / 4) % 4 };
  if (k < HOME) return p;
  return k < LOOP - 3 ? { ...p, step: Math.floor((k - HOME) / 3) % 4 } : p;
}

// ---- The pig, over its own picture (prize-pig.png). Columns count from the seat's stand, rows from the ground. ----

/** Both stands are this far right of the seat, at the pig's column 192. The pig's is so many screen rows up the yard from
 *  the ground line of the house's front, behind whoever oinks; its rings are as many down, so that they pass over them. */
const RIGHT = 1.3, ROWS = 9, BEHIND = ROWS / 7.0711 + .6, NEAR = -ROWS / 7.0711 + .6;
/** The middle of its snout. */
const SNOUT = { c: -1, r: 16 };
const PIG: Record<string, string> = { P: PINK, p: ROSE, m: MAUVE, d: DUSK, D: "#83364f", e: INK, n: "#5e3b32", w: CREAM, r: DEEP, t: RED };

/** Drawing breath: the snout out, the cheeks beginning to fill. 17 wide. */
const PUFF = [
  "..mm.........mm..",
  "..mPm.......mPm..",
  "...mPPPPPPPPPm...",
  "...PPPPPPPPPPP...",
  "..PPPePPPPPePPP..",
  ".PPPPPmmmmmPPPPP.",
  "PPPPPmPPPPPmPPPPP",
  "wPPPPmPnPnPmPPPPp",
  "PPPPpmPnPnPmpPPpp",
  ".ppppdmmmmmdpppp.",
  "...dddddddddd....",
];
/** Full to bursting. 21 wide. */
const FULL = [
  "...mm...........mm...",
  "...mPm.........mPm...",
  "....mPPPPPPPPPPPm....",
  "....PPPPPPPPPPPPP....",
  "...PPPeePPPPPeePPP...",
  "..PPPPPPmmmmmPPPPPP..",
  ".PPPPPPmPPPPPmPPPPPP.",
  "PPwwPPmPPPPPPPmPPPPPp",
  "PPwPPPmPnnPnnPmPPPPpp",
  "PPPPPPmPnnPnnPmPPPPpp",
  ".PPPPpdmPPPPPmdpPPpp.",
  "..ppppddmmmmmddpppp..",
  "....ddddddddddddd....",
];
/** OINK: eyes screwed up, mouth wide. 25 wide. */
const OINK = [
  "...mm.................mm...",
  "...mPPm.............mPPm...",
  "....mPPPPPPPPPPPPPPPPPm....",
  "....PPPPPPPPPPPPPPPPPPP....",
  "...PPPeePPPPPPPPPPPeePPP...",
  "..PPPPPPeePPPPPPPeePPPPPP..",
  ".PPPPPeePPmmmmmmmPPeePPPPP.",
  "PPwwPPPPPmPPPPPPPmPPPPPPPPp",
  "PPwPPPPPmPPnnPnnPPmPPPPPPpp",
  "PPPttPPPmPPnnPnnPPmPPPttPpp",
  "PPPttPPPPmPPPPPPPmPPPPttppp",
  ".PPPPPPPPPmmmmmmmPPPPPPPpp.",
  "..pPPPPPPrrrrrrrrrPPPPPpp..",
  "...ppPPPPrrtttttrrPPPPpp...",
  ".....pppppDrrrrrDppppp.....",
  "........ddddddddddd........",
];

const shape = (rows: string[], dy = 0): Dot[] =>
  stamp(rows, PIG, SNOUT.c - (rows[0].length >> 1), SNOUT.r - ROWS + (rows.length >> 1) + dy);

/** Rings of the oink, spreading from its mouth. */
function rings(k: number): Dot[] {
  const m: Dot[] = [];
  for (const at of [BLAST, BLAST + 6, BLAST + 12]) {
    const t = span(k, at, at + 18);
    if (t < 0 || t >= 1) continue;
    const R = 13 + 20 * Math.sin(t * Math.PI / 2);
    for (let i = 0; i < 180; i++) {
      // Broken in four places, and thinned away at the end.
      const a = i / 180 * 2 * Math.PI;
      if (mod(i + 8, 45) < 7 || (t > .65 && i % 4 < 2)) continue;
      for (const [d, c] of [[0, PINK], [-1, t < .5 ? RED : MAUVE]] as const)
        m.push(px(Math.round(SNOUT.c + (R + d) * Math.cos(a)), Math.round(SNOUT.r - 1 + ROWS + (R + d) * .9 * Math.sin(a)), c));
    }
  }
  return m;
}

/** One wink: the eye on their side shut in a merry arch, and a glint beside it. */
function wink(k: number): Dot[] {
  if (k < WINK || k >= WINK + 12) return [];
  const r = 18 - ROWS, m = [px(-3, r, PINK), px(-4, r, INK), px(-3, r + 1, INK), px(-2, r, INK)];
  if (k >= WINK + 2 && k < WINK + 10) {
    const big = k < WINK + 7;
    for (const [c, q] of big ? [[0, 0], [1, 0], [-1, 0], [0, 1], [0, -1], [2, 0], [-2, 0], [0, 2], [0, -2]] : [[0, 0], [1, 0], [-1, 0], [0, 1], [0, -1]])
      m.push(px(-9 + c, r + 3 + q, c || q ? "#ffeea2" : "#ffffff"));
  }
  return m;
}

function pig(_s: Solids, k: number): Dot[] {
  if (k >= SWELL && k < LAND + 6) {
    if (k < SWELL + 8) return shape(PUFF);
    // Holding it in, trembling; then out it all comes, in two shoves.
    if (k < BLAST) return shape(FULL, k >= BLAST - 6 ? (k >> 1) % 2 : 0);
    if (k < LAND - 4) return shape(OINK, k < BLAST + 3 || (k >= BLAST + 9 && k < BLAST + 12) ? -1 : 0);
    return shape(k < LAND + 1 ? FULL : PUFF);
  }
  return wink(k);
}

export default {
  loop: LOOP,
  when: [],
  seats: [{ x: 0, y: 0, face: 1 }],
  least: 1,
  pose,
  stand: [{ x: RIGHT, y: BEHIND, draw: pig }, { x: RIGHT, y: NEAR, draw: (_s, k) => rings(k) }],
} satisfies Act;
