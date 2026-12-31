/** A small moment at the crocodile house: someone tries to swap which number is bigger by heaving the 39 up higher. They
 *  hug its stand and heave, it lifts a pixel and sinks; they spit in their hands and heave harder, red and puffing. The
 *  crocodile's eye slides their way. They feel it, freeze, let the sign down without a sound, and out comes a feather
 *  duster: just dusting, whistling, not looking at any crocodile. The eye slides back and they stroll off. */
import type { Dot, Solids, V3 } from "../../../../../src/life/draw";
import type { Act, Arm, Body, Hold, Pose } from "../../../../../src/life/figure";
import { mod, span, swing } from "../../../../../src/life/motion";

const LOOP = 288;
const PER = 7.0710678;
const mix = (a: number, b: number, t: number) => a + (b - a) * t;
const within = (k: number, a: number, b: number) => k >= a && k < b;

// The seat, in the building's units, and where they heave from: just right of the stand's blocks.
const SEAT = { x: 4.8, y: -1 }, SPOT = { x: 1.46, y: .92 };

// ---- Pieces of the building's own picture, drawn over it. Places are pixels from the middle of its front at the ground. ----

/** A stand whose picture is anchored at column `ax`, `ay` pixels up; `put` sets the building's pixel (col, row). */
const over = (ax: number, ay: number, draw: (put: (col: number, row: number, c: string) => void, k: number) => void) => ({
  x: ax / 10 - SEAT.x, y: ay / PER - SEAT.y,
  draw: (_s: Solids, k: number) => {
    const dots: Dot[] = [];
    draw((col, row, c) => dots.push([(col - ax + .5) / 10, 0, -(row + ay + .5) / PER, c]), k);
    return dots;
  },
});

// The 39's sign: building.png, columns 37 to 59, rows -27 to -9.
const SIGN_INK: Record<string, string> = { a: "#926e83", b: "#faf3e0", c: "#a48976", d: "#745f99", e: "#c8c1c8", f: "#9e3443", g: "#10142b" };
const SIGN = [
  "abbbbbbbbbbbbbbbbbbbbba", "abbbbbbbbbbbbbbbbbbbbbc", "deeeeeeeeeeeeeeeeeeeeed", "deefffffffffeeeeeeeeeed", "deefffffffffeeeeeeeeeed",
  "deefffffffffeeeeeeeeeed", "deeeeeeeefffeeeeeeeeeed", "deeeeeeeefffeeeeeeeeeed", "deeeeeeeefffebbbbbbbbbd", "deefffffffffeeggggggeed",
  "deefffffffffeeggggggeed", "deefffffffffeeggeeggeed", "deeeeeeeefffeeggeeggeed", "deeeeeeeefffeeggggggeed", "deeeeeeeefffeeggggggeed",
  "deefffffffffeeeeeeggeed", "deefffffffffeeeeeeggeed", "deefffffffffeeggggggeed", "deeeeeeeeeeeeeggggggeed",
];
// Its lamps: sign-lights.png, the same columns, rows -32 to -26.
const LAMP_INK: Record<string, string> = {
  a: "#926e83",
  h: "#83364f", i: "#8d7165", j: "#a57c5f", k: "#724f40", l: "#eeada4", m: "#d89898", n: "#4d2b73", o: "#ffeea2", p: "#b47a8f", q: "#f9cc69",
  r: "#230820", s: "#d7ae76", t: "#3a2532", u: "#b09078", v: "#30151b", w: "#0d021e",
};
const LAMPS = [
  ".......................", ".hhhh..iii...hhh..ijik.", ".hllmnioooi.alllnioooi.", "hlllmpooooi.hllmpooooqk",
  "rllmpaqooqsrllmmaqooqsr", "rmmpattqqsutpmppvvqqsur", "wvvvvvvvvvvvvvvvvvvvvvw",
];

/** How many pixels up the sign is: it gives a little, sinks, gives more, and is let down gently. */
function lift(k: number): number {
  if (within(k, 62, 76)) return 1;
  if (within(k, 122, 130)) return 1;
  if (within(k, 130, 172)) return 2;
  if (within(k, 172, 184)) return 1;
  return 0;
}

const sign = over(48, 7, (put, k) => {
  const n = lift(k);
  if (!n) return;
  SIGN.forEach((r, j) => [...r].forEach((c, i) => put(37 + i, -27 + j - n, SIGN_INK[c])));
  // Under it, what was always there: the top of the blocks, in the sign's shade.
  for (let j = 0; j < n; j++) for (let i = 0; i < 23; i++) put(37 + i, -8 - n + j, i === 0 || i === 22 || j === 0 ? "#5e3b32" : "#a57c5f");
});
const lamps = over(48, 7, (put, k) => {
  const n = lift(k);
  if (n) LAMPS.forEach((r, j) => [...r].forEach((c, i) => c !== "." && put(37 + i, -32 + j - n, LAMP_INK[c])));
});

// The crocodile's eyes: building.png, columns 6 to 36, rows -46 to -41.
const EYE_INK: Record<string, string> = { c: "#faf3e0", d: "#e6e3e3", e: "#c8c1c8", j: "#4c3d48", k: "#b4abc2", o: "#3a2532", q: "#10142b", r: "#5e448b", s: "#0d021e" };
const EYES = [
  "aabbcccccddeefghficcccccddeegfh", "ffbdjjjcdddekhhlhmnjjjcdddekhhl", "fffdjjjoddekkhpgffnjjjoddekkfl.",
  "hhhfjjoqeekkhahgfffqjoqeekrfl..", "hhhfqqsskkkfhahhfffqqssrrrfl...", "hhhfahhhhhffhahgfffpppfffffl...",
];
const pupil = (c: string | undefined) => !!c && "joqsr".includes(c);
const white = (c: string | undefined) => !!c && "cdek".includes(c);
/** How many pixels its pupils have slid toward them. */
const slid = (k: number) => Math.round(4 * (swing(span(k, 134, 150)) - swing(span(k, 236, 252))));

const eyes = over(22, 14, (put, k) => {
  const n = slid(k);
  if (!n) return;
  EYES.forEach((r, j) => {
    for (let i = 0; i < r.length; i++) {
      // Only the pupil's own pixels: the eye's rim is darker too.
      const moved = (x: number) => pupil(r[x]) && ((x >= 4 && x <= 8) || (x >= 19 && x <= 24));
      if (moved(i - n) && (white(r[i]) || moved(i))) put(6 + i, -46 + j, EYE_INK[r[i - n]]);
      else if (moved(i)) {
        let x = i;
        while (pupil(r[x])) x++;
        put(6 + i, -46 + j, EYE_INK[j < 3 ? "d" : "e"] ?? EYE_INK[r[x]]);
      }
    }
  });
});

// ---- Them. ----

/** 0 at the seat, 1 at the stand. */
const gone = (k: number) => swing(span(k, 14, 40)) - swing(span(k, 254, 278));
/** How hard they are pulling, 0 to 1. */
const effort = (k: number) => swing(span(k, 54, 66)) - swing(span(k, 74, 82)) + swing(span(k, 116, 130)) - swing(span(k, 150, 162));
/** How red in the face: it lingers. */
const red = (k: number) => swing(span(k, 56, 70)) * .6 - swing(span(k, 92, 108)) * .3 + swing(span(k, 118, 134)) * .7 - swing(span(k, 196, 226));

/** The front of the face (its y), the height of the eyes, and the top of the head, of whoever this is. */
function head(s: Solids, p: Body) {
  const top = Math.max(...s.list.map((q) => q.hi[2])), eye = p.eyeline ?? top - .6;
  // The face's front is what reaches furthest at the height of the eyes: an arm held out below them would be taken for it.
  return { top, eye, front: -Math.min(...s.list.filter((q) => q.lo[2] <= eye && q.hi[2] >= eye).map((q) => q.lo[1])) };
}

// The feather duster's head, in single pixels, with a dark rim so that it reads against wood, sign and grass alike.
const FLUFF_INK: Record<string, string> = { x: "#4d2b73", p: "#d9645c", l: "#eeada4", w: "#faf3e0", y: "#f9cc69" };
const FLUFF = ["..xx.x..", ".xwlxlx.", "xwllplpx", ".xlplppx", "xlpypxx.", ".xpyyx..", "..xxx..."];
/** From the hand to the middle of its head: a stick, then the feathers. */
const duster = (dots: Dot[], [x, y, z]: V3, [X, Y, Z]: V3) => {
  for (let i = 0; i <= 8; i++) dots.push([mix(x, X, i / 8), y - .12, mix(z, Z, i / 8), "#5e3b32"]);
  FLUFF.forEach((r, j) => [...r].forEach((c, i) => c !== "." && dots.push([X + (i - 4) * .1, Y - .12, Z + (3 - j) / PER, FLUFF_INK[c]])));
};

const PUFF = [".xx.", "xwwx", ".xx."], CLOUD = [".xx.x.", "xwwxwx", "xwwwwx", ".xxxx."];
const NOTE = ["..xx", "..x.x", "..x..", "xxx..", "xxx.."];
const worn = (k: number): Hold => (s, p, hands) => {
  const dots: Dot[] = [], { top, eye, front } = head(s, p), face = p.face, y = -front - .03;
  // Red cheeks.
  const r = red(k);
  if (r > .15 && face !== 2) {
    const at = face === 0 ? [-.27, .27] : [face === 3 ? -.2 : .2], c = r > .7 ? "#9e3443" : "#d9645c";
    for (const x of at) for (const dx of r > .8 ? [-.1, 0, .1] : [-.05, .05]) for (const dz of r > .5 ? [0, -.14] : [0]) dots.push([x + dx, y, eye - .2 + dz, c]);
  }
  // Teeth gritted while they pull.
  if (effort(k) > .5 && face === 3 && !within(k, 134, 162)) for (const x of [-.25, -.15, -.05]) dots.push([x, y, eye - .36, "#3a2532"], [x, y, eye - .48, "#faf3e0"]);
  // Puffs of breath and drops, flying off behind, clear of the sign.
  if ((within(k, 58, 78) || within(k, 120, 144))) {
    const t = mod(k - 58, 12) / 12, px = .3 + .45 * t, pz = top - .1 + .6 * t;
    if (t < .8) (t < .35 ? PUFF : CLOUD).forEach((r, j) => [...r].forEach((c, i) => c !== "." && dots.push([px + i * .1, y, pz - j / PER, c === "x" ? "#745f99" : "#faf3e0"])));
    const d = mod(k - 61, 14) / 14, x = .4 + .5 * d, z = eye + .1 + .4 * d - .9 * d * d;
    if (d < .8) dots.push([x, y, z, "#7bb4e0"], [x + .1, y, z, "#7bb4e0"], [x, y, z + .14, "#b0d3db"], [x + .1, y, z - .14, "#7bb4e0"]);
  }
  // Ptoo, ptoo, into their hands.
  for (const [at, side] of [[92, -1], [101, 1]] as const) if (within(k, at, at + 7)) {
    const t = (k - at) / 7, x = side * (.1 + .2 * t), z = mix(eye - .3, eye - .72, t);
    for (const [a, b, c] of [[0, 0, "#faf3e0"], [1, 0, "#faf3e0"], [0, 1, "#7bb4e0"], [1, -1, "#7bb4e0"], [2, 1, "#b0d3db"]] as const) dots.push([x + side * a * .1, y, z + b / PER, c]);
    if (t < .45) for (const dx of [-.05, .05]) dots.push([dx, y, eye - .34, "#3a2532"]);
  }
  // Caught: a cold drop beside their head.
  if (within(k, 148, 172)) {
    const x = .42, z = top + .1 - .25 * swing(span(k, 150, 170));
    dots.push([x, y, z + .28, "#b0d3db"], [x, y, z + .14, "#7bb4e0"], [x - .1, y, z, "#7bb4e0"], [x, y, z, "#faf3e0"], [x + .1, y, z, "#7bb4e0"], [x, y, z - .14, "#7bb4e0"]);
  }
  // The duster, sweeping up and down the sign's edge, with a little dust coming off.
  if (within(k, 190, 252)) {
    const [hx, hy, hz] = hands[0], sweep = Math.sin((k - 190) * Math.PI / 6) * swing(span(k, 196, 204)) * (1 - swing(span(k, 232, 244)));
    const out = swing(span(k, 190, 200)) - swing(span(k, 244, 252));
    const tip: V3 = [hx - .15 - .25 * out, hy, hz + .3 + .5 * out + .4 * sweep];
    duster(dots, [hx, hy, hz], tip);
    if (within(k, 200, 236)) for (let i = 0; i < 3; i++) {
      const t = mod((k - 200) / 18 + i / 3, 1);
      dots.push([tip[0] - .1 + (i - 1) * .2, hy - .3, tip[2] + .2 + .5 * t, t < .5 ? "#faf3e0" : "#e6e3e3"]);
    }
  }
  // Whistling: a round mouth, and notes drifting up and away.
  if (within(k, 198, 234) || within(k, 260, 276)) {
    if (face === 0) for (const x of [-.05, .05]) dots.push([x, y, eye - .28, "#3a2532"], [x, y, eye - .42, "#3a2532"]);
    const t = mod((k - 198) / 18, 1), x = .5 + .35 * t + .08 * Math.sin(t * 9), z = eye + .15 + .8 * t;
    if (t < .85) NOTE.forEach((r, j) => [...r].forEach((c, i) => c !== "." && dots.push([x + i * .1, y, z - j / PER, c === "x" ? "#4d2b73" : "#faf3e0"])));
  }
  return dots;
};

function pose(_i: number, k: number): Pose {
  const g = gone(k), low: Arm[] = [[-1, .1, 0, -.32], [1, .1, 0, -.32]];
  const p: Pose = { dx: SPOT.x * g, dy: SPOT.y * g, face: 2, arms: low, hold: worn(k), blink: [6, 7, 86, 87, 212, 213, 282, 283].includes(k) };
  if (within(k, 14, 40)) { p.face = 1; p.step = Math.floor(k / 4) % 4; }
  else if (within(k, 40, 84) || within(k, 108, 156)) {
    // Hugging the stand: both arms round its blocks, and up they strain.
    const hug = k < 84 ? swing(span(k, 42, 52)) : swing(span(k, 108, 116)), e = effort(k);
    p.face = 3;
    p.arms = [[-1, -.04, .44 * hug, -.32 + .24 * hug + .07 * lift(k)], [1, -.04, .44 * hug, -.32 + .24 * hug + .07 * lift(k)]];
    p.lean = .11 * e;
    // A tremble from the strain, until they feel that eye.
    if (e > .8 && k < 142) p.dx! += mod(k, 6) < 3 ? .05 : -.05;
    p.blink = e > .5 && k < 142;
    if (k >= 148) p.look = [0, 1];
  } else if (within(k, 84, 108)) {
    // Spit in one hand and the other, and rub them together.
    const up = swing(span(k, 84, 90)) - swing(span(k, 104, 108)), rub = within(k, 100, 106) ? .06 * Math.sin(k * Math.PI / 3) : 0;
    p.face = 0;
    p.arms = [[-1, .1 - .27 * up, .25 * up, -.32 + .24 * up + rub], [1, .1 - .27 * up, .25 * up, -.32 + .24 * up - rub]];
    p.lean = k < 100 ? .02 * Math.sin((k - 86) * Math.PI / 9) : 0;
  } else if (within(k, 156, 188)) {
    // Stock still, the sign still up. Eyes to the crocodile; then down it goes, ever so slowly.
    const t = swing(span(k, 170, 188));
    p.face = 0;
    p.arms = [[-1, mix(.24, .1, t), mix(.12, 0, t), mix(-.08, -.32, t)], [1, -.05, mix(.15, 0, t), mix(-.15, -.32, t)]];
    p.look = k < 176 ? [-1, 1] : [-1, 0];
    p.blink = false;
  } else if (within(k, 188, 254)) {
    // Just dusting. Nothing to see here.
    const out = swing(span(k, 190, 200)) - swing(span(k, 244, 252)), sweep = within(k, 204, 232) ? Math.sin((k - 190) * Math.PI / 6) : 0;
    p.face = 0;
    p.arms = [[-1, .1 + .25 * out, .15 * out, -.32 + .34 * out + .08 * sweep], [1, .1, 0, -.32]];
    p.lean = .03 * Math.sin((k - 198) * Math.PI / 24) * out;
    p.look = within(k, 196, 238) ? [1, 1] : within(k, 244, 252) ? [-1, 1] : [0, 0];
    p.blink = p.blink || within(k, 252, 254);
  } else if (within(k, 254, 278)) {
    // Off they stroll, hands behind their back.
    p.face = 3;
    p.step = Math.floor(k / 5) % 4;
    p.arms = [[-1, 0, -.25, -.3], [1, 0, -.25, -.3]];
  }
  return p;
}

export default {
  loop: LOOP, when: [],
  seats: [{ x: 0, y: 0, face: 2 }], least: 1,
  pose,
  stand: [sign, { ...lamps, needs: "sign-lights" }, eyes],
} satisfies Act;
