import type { Dot } from "../../../../../src/life/draw";
import type { Act, Arm, Body, Face, Pose } from "../../../../../src/life/figure";

// Hiding behind a royal banner of King Eleven's palace (buildings/prime.2, banners.py), one far too small to hide behind:
// they peek past it with cheeks puffed, perfectly still; it starts to tremble; a sneeze blows it out like a sail; they
// step out, give it a good telling off and stroll away past it with their nose in the air.
//
// The banner in front of them is the left one of banners.png, columns 102 to 108 and rows 94 to 105, pixel for pixel. It
// is there only while they are behind it (they are beside it when it comes and goes), so that at their seat they stand
// before it as anyone would. While it moves, the wall behind it (building.png) is put back underneath.

/** Frame and value, eased from one to the next. */
type Way = [number, number][];
const ease = (t: number) => t * t * (3 - 2 * t);
function on(way: Way, k: number) {
  const n = way.findIndex(([at]) => at > k);
  if (n < 1) return way[n ? way.length - 1 : 0][1];
  const [a, from] = way[n - 1], [b, to] = way[n];
  return from + (to - from) * ease((k - a) / (b - a));
}
const within = (k: number, a: number, b: number) => k >= a && k < b;

/** The sneeze. */
const CHOO = 112;
/** While the banner in front is drawn. */
const BEHIND: [number, number] = [28, 160];
/** Where they hide, right of their seat: half of them past the banner's edge, an eye and a cheek with it. */
const HID = .38;

const DX: Way = [[10, 0], [26, 1.05], [32, 1.05], [44, HID], [CHOO, HID], [CHOO + 3, HID + .15], [146, HID + .15], [160, 1.05], [182, 1.05], [202, 0]];
/** A little nearer us while hidden, so that both feet show below the banner; nearer still on the way past it. */
const DY: Way = [[32, 0], [44, -.2], [146, -.2], [160, 0], [182, 0], [190, -.6], [196, -.6], [204, 0]];
/** A gulp of air, then up and up with the sneeze coming, and down with it. */
const HOP: Way = [[46, 0], [50, .12], [56, 0], [100, 0], [105, .1], [107, .05], [CHOO - 1, .22], [CHOO + 2, 0]];
const LEAN: Way = [[100, 0], [CHOO - 2, .08], [CHOO + 2, -.15], [124, -.15], [132, 0], [182, 0], [186, .04], [200, .04], [206, 0]];

/** How far the banner's belly is blown to the left, in pixels: out like a sail, back, and a few smaller swings. */
const BLOW: Way = [[CHOO, 0], [CHOO + 3, 7], [CHOO + 9, 6], [CHOO + 16, -2], [CHOO + 22, 2], [CHOO + 27, -1], [CHOO + 32, 0]];
/** Before that it trembles, a pixel to each side, slowly and then quicker. */
function belly(k: number) {
  if (within(k, 76, 88)) return Math.floor(k / 4) % 2;
  if (within(k, 92, CHOO)) return [1, 0, -1, 0][Math.floor(k / (k < 102 ? 3 : 2)) % 4];
  return Math.round(on(BLOW, k));
}

/** The banner as banners.png has it, a letter a pixel. */
const CLOTH = [
  "ABBBBB.", "CDDDDDE", "FGGGGG.", "FGDDDG.", "FGDDDG.", "FGDDDG.", "FGGGGG.", "FGGGGG.", "FGGGGG.", "GGGGGG.", "GG..GG.", "GG..GG.",
];
const INKS: Record<string, string> = { A: "#6f0f32", B: "#e16052", C: "#724f40", D: "#c39d63", E: "#2a566a", F: "#4e0632", G: "#9e3443" };
/** Pixels of the building's layer, put into a stand whose picture's row 0 is the layer's row `top`; column 47 is its 102. */
const at = (col: number, row: number, top: number, colour: string): Dot => [(col - 55 + .5 - 50) / 10, 0, (60 - (row - top) - .5) / (10 * Math.SQRT1_2), colour];
const NEAR = -.5, FAR = .5, NEAR_TOP = 51, FAR_TOP = 44;

function banner(k: number): Dot[] {
  if (!within(k, ...BEHIND)) return [];
  const blown = belly(k), dots: Dot[] = [];
  CLOTH.forEach((line, j) => {
    // Held by its bar at the top and by the tips of its tails below; between them it bellies out, and grows as it does.
    const shift = j < 2 ? 0 : Math.round(blown * Math.sin((Math.PI * (j - 1)) / 10) ** .8);
    const left = 102 - shift, wide = 7 + Math.round(Math.max(0, shift) / 2);
    for (let i = 0; i < wide; i++) {
      const letter = line[Math.floor(((i + .5) * 7) / wide)];
      if (letter === ".") continue;
      // The light falls on the belly of it.
      const lit = shift >= 4 && letter === "G" && (i === 1 || i === 2);
      dots.push(at(left + i, 94 + j, NEAR_TOP, lit ? "#c34a48" : INKS[letter]));
    }
  });
  return dots;
}

/** The wall where the banner hung: its left column is the wall's own edge. Its last row is over the ground, and never moves. */
function wall(k: number): Dot[] {
  if (!within(k, ...BEHIND) || !belly(k)) return [];
  return CLOTH.slice(0, -1).flatMap((line, j) => [...line].flatMap((letter, i): Dot[] =>
    letter === "." ? [] : [at(102 + i, 94 + j, FAR_TOP, i === 0 && j < 8 ? "#233461" : "#2d717f")]));
}

const CHEEK = "#eeada4", ROSE = "#e16052", LIPS = "#6f0f32", SPRAY = "#faf3e0", MIST = "#b0d3db";

/** Cheeks full of air, standing out past the sides of the face. */
function cheeks(p: Body, k: number, front: number): Dot[] {
  const eye = p.eyeline ?? 1.2, z = eye - .15, [x] = p.at(z), dots: Dot[] = [];
  const put = (dx: number, down: number, colour: string) => dots.push([x + dx / 10, -front, z - down * .142, colour]);
  // Rounder and redder the longer they hold it, out past the side of a narrow face.
  const full = k >= 82, puff: [number, number, string][] = [[0, 0, CHEEK], [1, 0, CHEEK], [0, 1, CHEEK], [1, 1, ROSE]];
  if (full) puff.push([2, 0, ROSE], [2, 1, ROSE], [1, -1, CHEEK]);
  for (const q of [-1, 1]) for (const [i, j, colour] of puff) put((q < 0 ? -3 : 2) + q * i, j, colour);
  put(-1, 1, LIPS); put(0, 1, LIPS);
  return dots;
}

function pose(_seat: number, k: number): Pose {
  const face: Face = within(k, 4, 8) ? 3 : within(k, 8, 10) ? 0 : within(k, 10, 26) ? 1 : within(k, 26, 32) ? 1 : within(k, 32, 42) ? 3
    : within(k, 138, 182) ? 3 : 0;
  const walking = within(k, 10, 26) || within(k, 32, 44) || within(k, 146, 160) || within(k, 182, 204);
  const puffed = within(k, 50, CHOO - 2), wagging = within(k, 165, 180);
  const wag = wagging ? [0, 1, 0, -1][Math.floor((k - 165) / 2) % 4] : 0;
  const arms: Arm[] =
    // flat against their sides, to be as thin as can be
    within(k, 46, 100) ? [[-1, .06, 0, -.38], [1, .06, 0, -.38]]
      : within(k, 100, CHOO) ? [[-1, .3, 0, -.12], [1, .3, 0, -.12]]
        // flung back by it
        : within(k, CHOO, 126) ? [[-1, .4, 0, .12], [1, .4, 0, .12]]
          // a finger at the culprit
          : within(k, 162, 182) ? [[1, 0, .4, .26 + wag * .06]] : [];
  const shut = [18, 62, 63, 134, 135, 140, 141, 172].includes(k) || within(k, 102, 126) || within(k, 184, 200);
  return {
    dx: on(DX, k), dy: on(DY, k), hop: on(HOP, k), lean: on(LEAN, k) || undefined, face, arms,
    step: walking ? Math.floor(k / (k >= 182 ? 4 : 3)) % 4 : undefined,
    blink: shut,
    hold(s, p, hands): Dot[] {
      const eye = p.eyeline ?? 1.2;
      const at = s.list.filter((q) => q.lo[2] <= eye - .3 && q.hi[2] >= eye - .3 && q.hi[2] - q.lo[2] > .2);
      const front = Math.max(.1, ...at.map((q) => -q.lo[1])) + .01, half = Math.max(.2, ...at.map((q) => q.hi[0]));
      if (puffed) return cheeks(p, k, front);
      if (within(k, 162, 182)) {
        // The finger, stuck up out of the fist.
        const [x, y, z] = hands[0];
        return [1, 2, 3].map((n): Dot => [x - n * wag * .05, y, z + n * .142, "#38343f"]);
      }
      if (within(k, CHOO, CHOO + 10)) {
        const t = k - CHOO;
        return [[0, 0], [1, 1], [1, -1], [2, 2], [2, 0], [2, -2]].map(([far, up], n): Dot =>
          [-half - .1 - far * .14 - t * .05, -front, eye - .35 + up * (.08 + t * .025), n % 2 ? MIST : SPRAY]);
      }
      return [];
    },
  };
}

export default {
  loop: 216,
  when: [],
  seats: [{ x: 0, y: 0, face: 0 }],
  least: 1,
  pose,
  stand: [
    { x: 0, y: FAR, draw: (_, k) => wall(k) },
    { x: 0, y: NEAR, draw: (_, k) => banner(k) },
  ],
} satisfies Act;
