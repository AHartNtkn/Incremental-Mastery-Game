/** At the pencil tower (lowest.2): someone points at the bottom storey, 8 of 12 red, and its pencils light two at a time,
 *  each pair joined into one. A friend steps back to watch the floor above light with half as many, 4 of 6. Pair off
 *  again, and up to 2 of 3. Once more: one pair, and a yellow pencil left over, glowing all alone. A shrug, a wag of the
 *  finger, and both look up at the single point on top, which twinkles, and bow to it. */
import type { Dot, Solids, V3 } from "../../../../../src/life/draw";
import type { Act, Arm, Body, Pose } from "../../../../../src/life/figure";
import { mod, smooth, span } from "../../../../../src/life/motion";
import { C45, px } from "../../../../../src/life/pixels";

const LOOP = 336;
const ease = (k: number, a: number, b: number) => smooth(span(k, a, b));
const within = (k: number, a: number, b: number) => k >= a && k < b;
const mix = (a: number, b: number, t: number) => a + (b - a) * t;

/** building.json's `at`, where seat 0 stands. */
const AT = { x: -1.6, y: -1 };
/** The building's picture (building.png): its middle column, and the row of the ground at its front. */
const MID = 140, GROUND = 108;

/** A stand piece that draws pixels of the building's picture. It stands `up` pixels of depth behind the front, so that
 *  its picture reaches high enough, and is sorted behind everyone. */
const onBuilding = (up: number, needs: string | undefined, paint: (put: (col: number, row: number, c: string) => void, k: number) => void) => ({
  needs,
  x: -AT.x,
  y: up / (10 * C45) - AT.y,
  draw: (_s: Solids, k: number) => {
    const dots: Dot[] = [];
    paint((col, row, c) => void dots.push(px(col - MID, GROUND - 1 - row - up, c)), mod(k, LOOP));
    return dots;
  },
});

// The three storeys (building.py): how many pencils, the column of the first, from one to the next, how wide each is and
// each of its lit and shaded sides, and the row of their flat tops. Seven rows of body are below the two of the top.
const STOREYS = [
  { n: 12, left: 116, step: 4, w: 3, side: 1, top: 82 },
  { n: 6, left: 116, step: 8, w: 7, side: 2, top: 68 },
  { n: 3, left: 116, step: 16, w: 15, side: 3, top: 54 },
];
/** Lit and half lit: the top, its front, and the three faces. */
const GLOW = {
  red: [["#faf3e0", "#eeada4", "#eeada4", "#f4964c", "#e16052"], ["#ffeea2", "#d7ae76", "#eeada4", "#e16052", "#c34a48"]],
  yellow: [["#faf3e0", "#e9dabc", "#faf3e0", "#ffeea2", "#f9cc69"], ["#ffeea2", "#d7ae76", "#ffeea2", "#f9cc69", "#e3b347"]],
};

// When things happen.
const TAPS = [[24, 35, 46, 57, 68, 79], [150, 164, 178], [206]];
/** When the floor above first shows softly, a pencil at a time. */
const ECHO = [[], [108, 111, 114, 117, 120, 123], [188, 192, 196]];
const ALONE = 220, OUT = 318;

/** How pencil i of a storey is at frame k: 2 lit and raised, 1 half lit, 0 as the building has it. */
function lit(level: number, i: number, k: number): number {
  if (k >= OUT + (2 - level) * 4) return 0;
  if (level === 2 && i === 2) {
    // The one left over: bright, and slowly breathing.
    if (k >= ALONE) return mod(k - ALONE, 24) < 17 ? 2 : 1;
  } else {
    const at = TAPS[level][Math.floor(i / 2)];
    // The pairs already made step back, so that the odd one has the light.
    if (k >= at) return level === 2 && k >= ALONE + 6 ? 1 : 2;
  }
  const soft = ECHO[level][i];
  return soft !== undefined && k >= soft ? 1 : 0;
}
/** Just tapped: a little higher for a moment. */
const popped = (level: number, i: number, k: number) => {
  const at = level === 2 && i === 2 ? ALONE : TAPS[level][Math.floor(i / 2)];
  return within(k, at, at + 5) ? 1 : 0;
};

const bodies = onBuilding(30, undefined, (put, k) => {
  STOREYS.forEach(({ n, left, step, w, side, top }, level) => {
    for (let i = 0; i < n; i++) {
      const how = lit(level, i, k);
      if (!how) continue;
      const colour = i < (n * 2) / 3 ? "red" : "yellow", [cap, front, a, b, c] = GLOW[colour][2 - how];
      const up = how === 2 ? 1 + popped(level, i, k) : 0, x0 = left + i * step;
      // A pair lit together is one wide pencil, just like the one above it: no gap between the two.
      const paired = how === 2 && i % 2 === 0 && i + 1 < n && lit(level, i + 1, k) === 2;
      const wide = paired ? step + w : w, edge = paired ? side * 2 : side;
      for (let x = 0; x < wide; x++) {
        const face = x < edge ? a : x < wide - edge ? b : c;
        put(x0 + x, top - up, cap);
        put(x0 + x, top + 1 - up, front);
        for (let row = top + 2 - up; row <= top + 7; row++) put(x0 + x, row, face);
      }
      // The odd one out glows all about.
      if (level === 2 && i === 2 && how === 2 && k >= ALONE) {
        const far = mod(k - ALONE, 24) < 8 ? 2 : 1;
        for (let d = 1; d <= far; d++) {
          for (let row = top - up; row <= top + 7; row++) for (const x of [x0 - d, x0 + w - 1 + d]) put(x, row, d === 1 ? "#ffeea2" : "#f9cc69");
          for (let x = 0; x < w; x++) put(x0 + x, top - up - d, d === 1 ? "#ffeea2" : "#f9cc69");
        }
      }
      if (paired) i++;
    }
  });
});

// The points, only when every pencil is sharpened (sharpen.py): copied from sharpen.png, and raised with their pencils.
const TIPS: Record<string, string>[] = [{ d: "#0d021e", i: "#10142b", a: "#d7ae76", b: "#b09078", c: "#8d7165" }, { d: "#4c3d48", i: "#10142b", a: "#e4bd83", b: "#b09078", c: "#8d7165" }, { d: "#10142b", i: "#10142b", a: "#f9cc69", b: "#b09078", c: "#c39d63", e: "#724f40", f: "#132635" }];
const SHAPES = [
  [".d.", ".i.", ".i.", "abc"],
  ["...d...", "..dii..", ".aiiic.", ".bbbbb."],
  [".......i.......", "......eef......", ".....eiiif.....", "..aaeiiiiifcc..", ".abbbbbbbbbbbc."],
];
const points = onBuilding(30, "sharpen", (put, k) => {
  STOREYS.forEach(({ n, left, step, top }, level) => {
    for (let i = 0; i < n; i++) {
      const how = lit(level, i, k);
      if (how !== 2) continue;
      const shape = SHAPES[level], up = 1 + popped(level, i, k);
      shape.forEach((line, j) => [...line].forEach((q, x) => {
        if (q === ".") return;
        const row = top - (shape.length - 1) + j - up, colour = TIPS[level][q];
        put(left + i * step + x, row, colour);
        // Its foot stretches down to the pencil.
        if (j === shape.length - 1) for (let r = row + 1; r < top + 1 - up; r++) put(left + i * step + x, r, colour);
      }));
    }
  });
});

/** The one point on top (building.py): its tip is at column 139.5, row 8. Two twinkles and a smaller one. */
const twinkle = onBuilding(54, undefined, (put, k) => {
  const star = (x: number, y: number, since: number) => {
    if (since < 0 || since >= 16) return;
    const r = [1, 2, 3, 4, 4, 4, 3, 3, 3, 2, 2, 2, 1, 1, 0, 0][since];
    put(x, y, "#faf3e0");
    for (let d = 1; d <= r; d++) for (const [i, j] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) put(x + i * d, y + j * d, d < 3 ? "#faf3e0" : "#ffeea2");
    if (r > 2) for (const [i, j] of [[1, 1], [-1, 1], [1, -1], [-1, -1]]) put(x + i, y + j, "#ffeea2");
  };
  star(139, 7, k - 274);
  star(147, 14, k - 284);
  star(132, 17, k - 290);
  star(139, 7, k - 298);
});

const DOWN: Arm[] = [[-1, .1, 0, -.32], [1, .1, 0, -.32]];
const SHRUG: Arm[] = [[-1, .34, .05, .18], [1, .34, .05, .18]];

/** An upright finger over the hand that wags. */
const finger = (_s: Solids, _p: Body, hands: V3[]): Dot[] => {
  const [x, y, z] = hands[1];
  return [1, 2, 3].map((i): Dot => [x, y - .08, z + i * .14, "#38343f"]);
};

/** Bent low in a bow, 0 to 1. */
const bow = (k: number) => ease(k, 298, 307) * (1 - ease(k, 320, 328));

/** The one who pairs them off. */
function counter(k: number): Pose {
  const blink = [12, 13, 100, 101, 140, 141, 252, 253, 270, 271, 332, 333].includes(k);
  // Pointing: up and toward the middle of the tower (seen from behind, side -1 is our right), higher each storey.
  const point = (along: number, high: number, tap: number): Arm[] => [[-1, .2 + .25 * along, .15, high + tap], [1, .1, 0, -.32]];
  /** A dip of the hand as it taps. */
  const tapping = (beats: number[]) => (beats.some((b) => within(k, b - 3, b)) ? -.1 : beats.some((b) => within(k, b, b + 4)) ? .08 : 0);
  if (within(k, 14, 92)) return { face: 2, arms: point(ease(k, 24, 82), .24, tapping(TAPS[0])), lean: .03 * ease(k, 30, 80), blink };
  if (within(k, 92, 138)) return { face: k < 108 || k >= 126 ? 1 : 2, arms: DOWN, blink };
  if (within(k, 138, 186)) return { face: 2, arms: point(ease(k, 150, 180), .34, tapping(TAPS[1])), blink };
  if (within(k, 186, 198)) return { face: 2, arms: DOWN, blink };
  // Once more: the pair, then the odd one, which it taps again and again.
  if (within(k, 198, 244)) return { face: 2, arms: point(ease(k, 208, 218), .44, tapping([206, 220, 230, 238])), blink };
  if (within(k, 244, 266)) {
    const up = ease(k, 244, 250);
    return { face: 0, arms: SHRUG.map(([s, o, f, z]) => [s, o, f, mix(-.3, z, up)] as Arm), lean: .06 * up, hop: within(k, 250, 256) ? .1 : 0, blink };
  }
  if (within(k, 266, 274)) return { face: 1, arms: DOWN, blink };
  const low = bow(k);
  if (low > .05) return { face: 2, sunk: .38 * low, arms: [[-1, .1 + .35 * low, 0, -.32 + .25 * low], [1, .1 + .35 * low, 0, -.32 + .25 * low]] };
  if (within(k, 274, 328)) return { face: 2, arms: DOWN };
  return { face: k < 14 ? 1 : 0, arms: DOWN, blink };
}

/** The friend, who watches from a step back. */
function friend(k: number): Pose {
  const blink = [8, 9, 62, 63, 134, 135, 232, 233, 256, 257, 330, 331].includes(k);
  const back = ease(k, 90, 106) - ease(k, 321, 335);
  const walking = within(k, 90, 106) || within(k, 321, 335);
  const at: Pose = { dy: -.7 * back, step: walking ? Math.floor(k / 3) % 4 : undefined, blink, arms: DOWN };
  if (walking) return { ...at, face: 2 };
  if (k < 20) return { ...at, face: 3 };
  if (k < 90) return { ...at, face: 2, hop: TAPS[0].some((t) => within(k, t + 1, t + 4)) ? .07 : 0 };
  if (k < 126) return { ...at, face: 2 };
  // "The very same!": turned to us, both arms flung up.
  if (k < 148) return { ...at, face: 0, arms: [[-1, .3, 0, .28], [1, .3, 0, .28]], hop: within(k, 130, 135) || within(k, 138, 143) ? .22 : 0 };
  if (k < 244) return { ...at, face: 2, hop: within(k, 189, 195) ? .2 : 0 };
  if (k < 250) return { ...at, face: 3 };
  if (k < 262) return { ...at, face: 0, arms: SHRUG, lean: -.06 };
  // No, no: a finger wagging slowly.
  if (k < 274) {
    const wag = Math.sin(((k - 262) / 6) * Math.PI);
    return { ...at, face: 0, arms: [DOWN[0], [1, .32 + .12 * wag, .05, .34]], hold: finger, lean: .03 * wag };
  }
  const low = bow(k);
  if (low > .05) return { ...at, face: 2, sunk: .38 * low, arms: [[-1, .1 + .35 * low, 0, -.32 + .25 * low], [1, .1 + .35 * low, 0, -.32 + .25 * low]] };
  return { ...at, face: k < 328 ? 2 : 3 };
}

export default {
  loop: LOOP,
  when: ["morning", "clubs"],
  seats: [{ x: 0, y: 0, face: 1 }, { x: 3.2, y: 0, face: 3 }],
  least: 2,
  pose: (seat, k) => (seat === 0 ? counter(mod(k, LOOP)) : friend(mod(k, LOOP))),
  stand: [bodies, points, twinkle],
} satisfies Act;
