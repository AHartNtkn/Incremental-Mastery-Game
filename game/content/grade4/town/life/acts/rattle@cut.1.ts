/** A small moment at the ribbon shop (buildings/cut.1). Somebody looks left and right, puts an ear to the red present and
 *  knocks twice. The present knocks back, three times. They leap away, creep up again; the lid rises by itself, two eyes
 *  look out, blink, and it shuts. Two very gentle pats on the lid, off on tiptoe, and a tune whistled at the sky.
 *
 *  The present that moves is presents.png's own, drawn again over itself. */
import type { Dot, Solids } from "../../../../../src/life/draw";
import type { Act, Arm, Pose } from "../../../../../src/life/figure";
import { span, swing } from "../../../../../src/life/motion";
import { px, stamp } from "../../../../../src/life/pixels";

/** The frames at which things happen. */
const LOOK = 8, EAR = 30, KNOCK = 50, LISTEN = 68, BACK = 92, LEAP = 126, CREEP = 148, LID = 172, PAT = 204, AWAY = 228, TURN = 248, TUNE = 254, HOME = 280;
const LOOP = 292;
/** When each knock is heard: theirs, and the ones from inside. */
const MINE = [55, 62], THEIRS = [94, 104, 114];
/** How far they jump back, and how close they put their ear. */
const FAR = -.7, CLOSE = .17;

const ease = (k: number, a: number, b: number) => swing(span(k, a, b));
const mix = (a: number, b: number, t: number) => a + (b - a) * t;
const walk = (k: number, n = 3) => Math.floor(k / n) % 4;

/** Listening: tipped to the box, the hand on that side cupped up behind the ear, the eyes turned to it. */
const listen = (t: number): Pose => ({ face: 0, dx: CLOSE * t, lean: .15 * t, look: t > .5 ? [1, 0] : undefined,
  arms: [[-1, .08, .05, -.3], [1, mix(.08, .25, t), 0, mix(-.3, .36, t)]] });

function pose(_: number, k: number): Pose {
  if (k < LOOK) return { blink: k === 4 };
  if (k < EAR) return { face: 0, look: k < LOOK + 11 ? [-1, 0] : [1, 0], lean: k < LOOK + 11 ? -.05 : .05, blink: k === LOOK + 11 };
  if (k < KNOCK) return { ...listen(ease(k, EAR, EAR + 9)), blink: k === KNOCK - 6 };
  if (k < LISTEN) {
    const hit = MINE.some((m) => k >= m && k < m + 3), drawn = MINE.some((m) => k >= m - 3 && k < m);
    const reach: Arm = [-1, -.05, hit ? .45 : drawn ? .2 : .32, hit ? 0 : .08];
    return { face: 1, dx: CLOSE, lean: hit ? .05 : 0, arms: [reach, [1, .06, .05, -.3]] };
  }
  if (k < BACK) return { ...listen(ease(k, LISTEN, LISTEN + 8)), blink: k >= LISTEN + 12 && k < LISTEN + 20 };
  if (k < LEAP) {
    // Still listening at the first; at the second, upright; staring by the third.
    if (k < THEIRS[0] + 5) return { ...listen(1), look: undefined };
    if (k < THEIRS[2]) return { face: 1, dx: CLOSE, lean: -.05, arms: [[-1, .1, .1, -.25], [1, .1, .1, -.25]] };
    return { face: 1, dx: CLOSE, lean: -.1, arms: [[-1, .25, .15, 0], [1, .25, .15, 0]] };
  }
  if (k < CREEP) {
    const t = span(k, LEAP, LEAP + 10), up = Math.sin(Math.PI * Math.min(1, t));
    return { face: 1, dx: mix(CLOSE, FAR, swing(t)), hop: .55 * up, lean: -.14 * (1 - ease(k, CREEP - 8, CREEP)),
      blink: k === CREEP - 6, arms: [[-1, .3, .05, .32], [1, .3, .05, .32]] };
  }
  if (k < LID) {
    const t = span(k, CREEP, LID - 2);
    return { face: 1, dx: mix(FAR, 0, swing(t)), step: t < 1 ? walk(k, 4) : undefined, lean: .1, arms: [[-1, .12, .3, -.14], [1, .12, .3, -.14]] };
  }
  if (k < PAT) {
    // Not a muscle, but for the eyes, and one blink back.
    return { face: 1, lean: k < LID + 10 ? .06 : -.08 * ease(k, LID + 10, LID + 15) * (1 - ease(k, PAT - 8, PAT)), blink: k === PAT - 3,
      arms: [[-1, .1, .2, -.2], [1, .1, .2, -.2]] };
  }
  if (k < AWAY) {
    const t = ease(k, PAT, PAT + 5) * (1 - ease(k, AWAY - 4, AWAY));
    const down = (k >= PAT + 7 && k < PAT + 11) || (k >= PAT + 16 && k < PAT + 20);
    return { face: 1, dx: CLOSE * t, lean: .08 * t, blink: down, arms: [[-1, -.04, .4 * t, mix(-.2, down ? .22 : .36, t)], [1, .06, .05, -.28]] };
  }
  if (k < TURN) {
    const t = span(k, AWAY, TURN);
    return { face: 1, dx: FAR * swing(t), step: walk(k, 4), hop: k % 8 < 4 ? .07 : .12, lean: -.04, arms: [[-1, .28, .2, -.08], [1, .28, .2, -.08]] };
  }
  if (k < TUNE) return { face: 3, dx: FAR, blink: k === TURN + 2 };
  if (k < HOME) {
    // Hands behind the back, rocking, eyes on the sky: and one peek.
    const sway = .07 * Math.sin((k - TUNE) / 13 * Math.PI), peek = k >= HOME - 8 && k < HOME - 3;
    return { face: 0, dx: FAR, lean: sway, look: peek ? [1, 0] : [-1, 1], arms: [[-1, -.08, -.14, -.34], [1, -.08, -.14, -.34]] };
  }
  const t = span(k, HOME, LOOP - 3);
  return { face: t < 1 ? 1 : undefined, dx: FAR * (1 - swing(t)), step: t < 1 ? walk(k) : undefined };
}

/** presents.png, the red one: its pixels from column 105 and row 108 of the canvas. */
const BOX = [
  "..AAAAB..AAAAB..", "CCDDDDEFADDDDECC", "CGDDDDEHDDDDDEIC", "CJDDDEKDDDDDEKIC", "LJJKKHDDDDKKHIJL",
  "MIIIIIKKKKIIIIIM", "MIIIIIKKKKIIIIIM", "MIIIIIKKKKIIIIIM", "MIIIIIKKKKIIIIIM", "BKKKKKKKKKKKKKKB", "BKKKKKKKKKKKKKKB",
  "IIIIIIKKKKIIIIII", "IIIIIIKKKKIIIIII", "IIIIIIKKKKIIIIII",
];
const PAINT = { A: "#8b7cac", B: "#745f99", C: "#6f0f32", D: "#faf3e0", E: "#e6e3e3", F: "#5e448b", G: "#c34a48", H: "#b4abc2",
  I: "#9e3443", J: "#e16052", K: "#c8c1c8", L: "#7c2938", M: "#4e0632" };
/** The bow is the white of the top rows; the lid is everything down to its rim. */
const BOW = BOX.slice(0, 4).map((row) => row.replace(/[^ABDEF]/g, "."));
const RIM = 7;

/** building.json's `at`; the present's picture stands 2.7 left of the building's middle and 11 pixels before its front,
 *  behind whoever stands at it. So its columns count from canvas column 113 and its rows from canvas row 118. */
const AT = [-4.2, -1.7] as const;
const HERE = { x: -2.7 - AT[0], y: -11 / 7.0711 - AT[1] };
const LEFT = 105 - 113, TOP = 118 - 108;

/** How far the lid is up, in pixels. */
const lid = (k: number) => Math.round(5 * (ease(k, LID, LID + 8) - ease(k, PAT - 6, PAT)));

function present(_: Solids, k: number): Dot[] {
  const knock = THEIRS.find((m) => k >= m && k < m + 6), up = lid(k);
  if (knock !== undefined) {
    // The whole of it hops a pixel off the ground, and the bow flies a little higher and settles after.
    const age = k - knock, hop = age < 4 ? 1 : 0, bow = [2, 4, 4, 3, 2, 1][age];
    return [
      ...(hop ? [...Array(16).keys()].map((i) => px(LEFT + i, TOP - 13, "#2d514a")) : []),
      ...stamp(BOX, PAINT, LEFT, TOP + hop),
      ...stamp(BOW, PAINT, LEFT, TOP + bow),
    ];
  }
  if (!up) return [];
  const dots: Dot[] = [];
  // The dark under the lid.
  for (let r = 0; r < up; r++) for (let i = 0; i < 16; i++) dots.push(px(LEFT + i, TOP - RIM + 1 + r, i === 0 || i === 15 ? "#4e0632" : "#0d021e"));
  return [...dots, ...stamp(BOX.slice(0, RIM), PAINT, LEFT, TOP + up)];
}

const NOTE = ["..##", "..#.", "..#.", "###.", "##.."];
const WHITE = "#faf3e0", DARK = "#3a2532", GOLD = "#ffeea2";

/** Column c right of seat 0 and row r up from its feet. */
const mark = (dots: Dot[], c: number, r: number, colour: string) => dots.push(px(c, r, colour));
/** A short stroke, edged below in the dark so that it shows on anything. */
const stroke = (dots: Dot[], c: number, r: number, dc: number, dr: number, colour: string) => {
  for (let i = 0; i < 3; i++) mark(dots, c + dc * i, r + dr * i - 1, DARK);
  for (let i = 0; i < 3; i++) mark(dots, c + dc * i, r + dr * i, colour);
};

/** The eyes in the dark: at them, away, at them again, and one blink. Drawn nearest, so that no shadow dims them. */
function eyes(dots: Dot[], k: number) {
  if (lid(k) < 4 || k < LID + 9) return;
  const shut = k >= LID + 19 && k < LID + 22, aside = k >= LID + 14 && k < LID + 19 ? 1 : 0;
  // Counted, as the marks are, from seat 0.
  const left = 105 - 98, y = 6;
  for (const c of [3, 9]) {
    const x = left + c;
    if (shut) for (let i = 0; i < 3; i++) mark(dots, x + i, y + 1, "#c8c1c8");
    else for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) mark(dots, x + i, y + j, i === aside && j === 1 ? "#0d021e" : "#ffeea2");
  }
}

function air(_: Solids, k: number): Dot[] {
  const dots: Dot[] = [];
  eyes(dots, k);
  // Their two knocks: a mark each, where the knuckles meet the box.
  MINE.forEach((m, n) => {
    if (k >= m && k < m + 6) stroke(dots, 5 - 4 * n, 14 + 2 * n, n ? -1 : 1, 1, WHITE);
  });
  // The knocks back: marks bursting from both sides of the present.
  if (THEIRS.some((m) => k >= m && k < m + 5)) {
    for (const [c, d] of [[5, -1], [26, 1]]) {
      stroke(dots, c, 12, d, 1, GOLD);
      stroke(dots, c + d, 8, d, 0, GOLD);
    }
  }
  // A tune, drifting up to the sky.
  for (const born of [TUNE, TUNE + 7, TUNE + 14]) {
    const age = k - born;
    if (age < 0 || age >= 14) continue;
    const c = -15 - Math.round(age / 4), r = 16 + Math.round(age * .6);
    NOTE.forEach((row, j) => [...row].forEach((q, i) => {
      if (q === "#") dots.push(px(c + i, r - j, WHITE), px(c + i + 1, r - j - 1, DARK));
    }));
  }
  return dots;
}

export default {
  loop: LOOP,
  when: [],
  seats: [{ x: 0, y: 0, face: 1 }],
  least: 1,
  pose,
  stand: [{ ...HERE, needs: "presents", draw: present }, { x: 0, y: -.1, draw: air }],
} satisfies Act;
