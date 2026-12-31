/** A small moment upstairs at gone.1: someone stamps on the slate floor. The great eraser overhead wobbles, then slides
 *  down the roof toward them, shedding crumbs. They squeak and hold their head; it stops just short. They tiptoe out from
 *  under it, it settles back, and they tiptoe back to where they were. */
import { MATERIALS, type Dot, type Solids } from "../../../../../src/life/draw";
import type { Act, Arm, Pose } from "../../../../../src/life/figure";
import { span, swing } from "../../../../../src/life/motion";

/** The frames at which things happen. */
const STAMPS = [10, 28, 46], SLIDE = 56, STOP = 76, PEEK = 100, AWAY = 108, SETTLE = 132, BACK = 152, HOME = 176;
const LOOP = 192;

/** Where seat 0 is in building.json's `at`, in pixels of the building's images (280 by 136, their middle 140, their
 *  ground 108): the column of its middle and the row of its floor. */
const COL = 147, FLOOR = 108 - (1.0 + 3.18) * 7.0711;
/** The stand's own place from there, toward us: it is drawn over whoever is under it. */
const NEAR = -.5;

/** The eraser as building.png has it, its top left pixel at 132, 28. */
const ERASER = [
  ".........................",
  "....deee.................",
  "...dppppee...............",
  "..dpppppppee.............",
  ".dppppppppppeee..........",
  "dppppppppppppppen........",
  "dpppppppppppppppbnnn.....",
  "ppppqqqqppppppppbbbbnn...",
  "pppqqqqqqqppppppbbbbbbnn.",
  "ppqqqqqqqqqqppppbbbbbbbn.",
  "pqqqqqqqqqqqqqppbbbbbbbn.",
  "qqqqqqqqqqqqqqqqcbbbbbbn.",
  "qqqqqqqqqqqqqqqccccbbbbn.",
  "vqqqqqqqqqqqqqcccccccbbm.",
  "...qq..qqqqqqccccccccccn.",
  ".........qqqccccccccccn..",
  "..........qcccccccccccn..",
  "..........mccccccccccn...",
  "...........cncccccccn....",
  ".............nnncccn.....",
  "................nnn......",
];
/** The Sky Rafters' chalk where it passes in front of the eraser, as rafters.png has it, its top left pixel at 132, 26. */
const RAFTERS = [
  "...........................",
  ".........a.................",
  "........awaa...............",
  "........owwwa..............",
  "..........wwwaa............",
  "............wwwaa..........",
  "...............wwaa........",
  ".................wwa.......",
  "....................aa.....",
  "......................aa...",
  "........................aa.",
];
const INK: Record<string, string> = {
  p: "#eeada4", q: "#d89898", b: "#3d6db5", c: "#2f4f98", n: "#171976", v: "#5e448b", m: "#1e3986", e: "#745f99", d: "#926e83",
  w: "#e6e3e3", a: "#8b7cac", o: "#faf3e0",
};

/** The pixel at a column and row of the building's images, from the stand. */
const dot = (col: number, row: number, colour: string): Dot => [(col - COL + .5) / 10, 0, (FLOOR - NEAR * 7.0711 - row - .5) / 7.0711, colour];

/** How far down the roof the eraser is: [from this frame on, right, down], in pixels. */
const PATH: [number, number, number][] = [
  [0, 0, 0],
  // A wobble to each stamp, bigger each time.
  [STAMPS[0] + 3, 1, 0], [STAMPS[0] + 6, 0, 0],
  [STAMPS[1] + 3, 1, 1], [STAMPS[1] + 6, 0, 0], [STAMPS[1] + 9, 1, 0], [STAMPS[1] + 11, 0, 0],
  [STAMPS[2] + 3, 2, 1], [STAMPS[2] + 6, 0, 0], [STAMPS[2] + 8, 1, 1],
  // Off it goes, and stops.
  [SLIDE + 6, 2, 1], [SLIDE + 11, 3, 1], [SLIDE + 16, 3, 2],
  // And back, when nobody is stamping.
  [SETTLE, 3, 2], [SETTLE + 5, 2, 1], [SETTLE + 10, 1, 1], [SETTLE + 15, 0, 0],
];

function eraser(_s: Solids, k: number): Dot[] {
  const [, dx, dy] = PATH.filter(([from]) => k >= from).pop()!, dots: Dot[] = [];
  if (dx || dy) {
    // Drawn again, moved, over itself: what it leaves at its upper end stays as it was, so nothing shows behind it, and
    // the outline of that end isn't carried into its middle.
    ERASER.forEach((line, r) => [...line].forEach((ink, c) => {
      if (ink === ".") return;
      const under = ERASER[r + dy]?.[c + dx] ?? ".";
      // An outline that would come inside takes the colour just within it instead.
      const inside = "de".includes(ink) && "pqbc".includes(under);
      dots.push(dot(132 + c + dx, 28 + r + dy, INK[inside ? (ink === "d" ? line[c + 1] : ERASER[r + 1][c]) : ink] ?? INK[under]));
    }));
  }
  return dots;
}

/** Crumbs: [when it breaks off, its column, how far it drifts]. Each falls to the floor beside them and wears away. */
const CRUMBS = [[STAMPS[2] + 5, 149, 2], [SLIDE + 9, 152, 1], [SLIDE + 18, 147, 4]];
function crumbs(k: number): Dot[] {
  return CRUMBS.flatMap(([from, col, drift], i): Dot[] => {
    const t = span(k, from, from + 16);
    if (k < from || k >= SETTLE + 20 + 8 * i) return [];
    const x = col + Math.round(drift * t), y = Math.round(47 + (FLOOR - NEAR * 7.0711 - 48) * t * t);
    const big = k < SETTLE + 6 + 8 * i;
    return [dot(x, y, INK.p), ...(big ? [dot(x + 1, y, INK.q), dot(x, y + 1, INK.q), dot(x + 1, y + 1, INK.d)] : [])];
  });
}

const CHALK = "#faf3e0";

/** Where they tiptoe to, from their place: a little along and toward us, out from under it and clear of the cat. */
const OUT = { dx: -.1, dy: -.7 };

function pose(_seat: number, k: number): Pose {
  const p: Pose = { face: 2, blink: [4, 5, 88, 89, 185, 186].includes(k) };
  // Three stamps: up on one foot, arms out, and down.
  for (const [n, at] of STAMPS.entries()) {
    if (k >= at - 8 && k < at + 3) {
      const up = k < at ? swing(span(k, at - 8, at - 2)) : 0, a = .06 + (.14 + .1 * n) * up;
      const dust = (): Dot[] => (k < at ? [] : [-1, 1].flatMap((q): Dot[] => [[q * (.45 + .05 * n), -.2, .08, CHALK], [q * (.6 + .05 * n), -.2, .22, CHALK]]));
      return { ...p, step: k < at ? (n % 2 ? 3 : 1) : undefined, hop: k < at ? (.12 + .08 * n) * up : -.08, arms: [[-1, .36, .04, a], [1, .36, .04, a]], hold: dust };
    }
  }
  if (k < SLIDE) return p;
  const holding: Arm[] = [[-1, .24, .1, .46], [1, .24, .1, .46]];
  if (k < AWAY) {
    // Round they come to see, and clutch their head; a squeak; then they shrink and wait, and peek.
    const jump = k < SLIDE + 8 ? .3 * Math.sin(Math.PI * span(k, SLIDE, SLIDE + 8)) : 0;
    const down = swing(span(k, SLIDE + 10, SLIDE + 18)) - swing(span(k, PEEK, PEEK + 6));
    const shake = k >= SLIDE + 14 && k < STOP + 4 ? (Math.floor(k / 3) % 2 ? .03 : -.03) : 0;
    return {
      face: 0, lean: shake, hop: jump - .18 * down, arms: holding, blink: (k >= STOP + 4 && k < PEEK) || k === PEEK + 5,
      hold: (s, b) => {
        if (k < SLIDE + 4 || k >= SLIDE + 24) return;
        // The squeak: three little strokes on either side of the head.
        const body = s.list.filter((q) => q.colour !== MATERIALS.black), top = Math.max(...body.map((q) => q.hi[2])), half = Math.max(...body.filter((q) => q.hi[2] > top - .8).map((q) => q.hi[0]));
        const z = (b.eyeline ?? top - .4) + .1;
        return [-1, 1].flatMap((q) => [[0, .42], [.1, .52], [.14, .14], [.28, .14], [0, -.14], [.1, -.24]].map(([x, h]): Dot => [q * (half + .2 + x), -.5, z + h, CHALK]));
      },
    };
  }
  // On tiptoe: small high steps, hands held up before them.
  const tiptoe = (t: number, face: 0 | 2, from: number): Pose => ({
    face, step: t > 0 && t < 1 ? Math.floor((k - from) / 4) % 4 : undefined, hop: t > 0 && t < 1 ? .1 + .06 * Math.abs(Math.sin(((k - from) / 4) * Math.PI)) : 0,
    arms: [[-1, .2, .2, .12], [1, .2, .2, .12]],
  });
  if (k < SETTLE) {
    const t = span(k, AWAY, SETTLE - 4);
    return { ...tiptoe(t, 0, AWAY), dx: OUT.dx * swing(t), dy: OUT.dy * swing(t) };
  }
  // They watch it go back.
  if (k < BACK) return { face: k < SETTLE + 4 ? 0 : 2, dx: OUT.dx, dy: OUT.dy, blink: k === BACK - 4 || k === BACK - 3 };
  if (k < HOME) {
    const t = span(k, BACK, HOME);
    return { ...tiptoe(t, 2, BACK), dx: OUT.dx * (1 - swing(t)), dy: OUT.dy * (1 - swing(t)) };
  }
  return p;
}

export default {
  loop: LOOP,
  when: [],
  seats: [{ x: 0, y: 0, face: 2 }],
  least: 1,
  pose,
  stand: [
    { x: 0, y: NEAR, draw: (s, k) => [...eraser(s, k), ...crumbs(k)] },
    // The rafters stay in front of it.
    {
      needs: "rafters", x: 0, y: NEAR - .01,
      draw: () => RAFTERS.flatMap((line, r) => [...line].flatMap((ink, c): Dot[] => (ink === "." ? [] : [dot(132 + c, 26 + r, INK[ink])]))),
    },
  ],
} satisfies Act;
