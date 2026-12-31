/** A royal jig on the Boogie Stage, very dignified: two hops one way, three back, five, then seven, each a little quicker.
 *  On the seven one of the pair turns back early: they bump, look at each other, and sink into a grand curtsy as if that
 *  had been the ending all along. The stage (dance-stage.py) left of the carpet is x -3.95..-.95, y -1.9..0, top at .2. */
import type { Dot, Solids } from "../../../../../src/life/draw";
import type { Act, Arm, Face, Pose } from "../../../../../src/life/figure";
import { span, swing } from "../../../../../src/life/motion";

const LOOP = 264, GAP = 1.75;
type Hop = { at: number; len: number; from: number; to: number };
/** The hops of a run: `n` of them from frame `at`, `len` frames each, carrying a dancer from x to x. */
const run = (at: number, n: number, len: number, from: number, to: number): Hop[] =>
  Array.from({ length: n }, (_, i) => ({ at: at + i * len, len, from: from + (to - from) * i / n, to: from + (to - from) * (i + 1) / n }));
const SAME = [...run(12, 2, 9, 0, -.45), ...run(36, 3, 8, -.45, .1), ...run(66, 5, 7, .1, -.7), ...run(107, 4, 6, -.7, 0)];
// The last three of the seven: the first is right, the other has lost count and is on the way back.
const HOPS = [[...SAME, ...run(131, 3, 6, 0, .5)], [...SAME, ...run(131, 3, 6, 0, -.5)]];
const BUMP = 149;
/** Where each is knocked back to, and curtsies. */
const AFTER = [.2, -.2];

const both = (out: number, forward: number, up: number): Arm[] => [[-1, out, forward, up], [1, out, forward, up]];
const POISED = both(.3, .12, -.18);
/** As a courtier: the leading hand held high and out, the other at the waist. */
const courtly = (d: number, bob: number): Arm[] => {
  const lead: Arm = [d > 0 ? 1 : -1, .42, .06, .22 + bob], rest: Arm = [d > 0 ? -1 : 1, .2, .14, -.22];
  return d > 0 ? [rest, lead] : [lead, rest];
};

function pose(i: number, k: number): Pose {
  const hops = HOPS[i], blink = [[5, 6, 62, 63, 161, 162], [30, 31, 102, 103, 167, 168]][i].includes(k) || (k >= 190 + 3 * i && k < 212 + i) || k === 250 + 5 * i || k === 251 + 5 * i;
  if (k < BUMP) {
    const last = [...hops].reverse().find((h) => h.at <= k);
    if (!last) return { blink, arms: k < 7 ? POISED : courtly(-1, 0) };
    const n = k - last.at, d = Math.sign(last.to - last.from), air = last.len - 2;
    if (n >= last.len) {   // between runs: still, the hand already offered the other way
      const next = hops.find((h) => h.at > k);
      return { blink, dx: last.to, arms: courtly(next && n >= last.len + 2 ? Math.sign(next.to - next.from) : d, 0) };
    }
    const u = Math.min(1, n / air), up = n < air ? Math.sin(Math.PI * (n + .5) / air) : 0;
    return { blink, dx: last.from + (last.to - last.from) * u, hop: .29 * up, lean: .05 * d * up, arms: courtly(d, .05 * up) };
  }
  const end = hops[hops.length - 1].to, away = i ? 1 : -1;
  if (k < 163) {   // bump: thrown apart, arms everywhere
    const u = span(k, BUMP, BUMP + 8), dx = end + (AFTER[i] - end) * swing(u);
    return { blink: k < BUMP + 5, dx, hop: .28 * Math.sin(Math.PI * u), lean: .15 * away * (1 - .5 * swing(span(k, BUMP + 8, 163))), arms: i ? [[-1, .3, .2, .3], [1, .5, 0, .08]] : [[-1, .5, 0, -.12], [1, .25, .2, .36]] };
  }
  const x = AFTER[i];
  if (k < 180) return { blink, dx: x, face: (i ? 3 : 1) as Face, arms: both(.08, .2, -.3) };   // a look at each other
  if (k < 186) return { blink, dx: x, arms: POISED };
  if (k < 228) {   // the curtsy: down slowly, held, and up
    const u = swing(span(k, 186, 196)) * (1 - swing(span(k, 216, 228)));
    const arms: Arm[] = i
      ? [[-1, .3 - .42 * u, .12 + .12 * u, -.18 + .06 * u], [1, .3 + .22 * u, .1, -.18 + .46 * u]]
      : [[-1, .3 + .22 * u, .12 - .1 * u, -.18 + .1 * u], [1, .3 + .22 * u, .12 - .1 * u, -.18 + .1 * u]];
    return { blink, dx: x, sunk: .34 * u, lean: .09 * away * u, arms };
  }
  // Small stately steps back to their places.
  const u = span(k, 232, 248);
  return { blink, dx: x * (1 - u), step: u > 0 && u < 1 ? Math.floor((k - 232) / 4) % 4 : undefined, arms: POISED };
}

/** A tap on the boards where each hop lands: two little strokes to either side of the feet. */
function taps(_s: Solids, k: number): Dot[] {
  return HOPS.flatMap((hops, i) => hops.flatMap((h): Dot[] => {
    const n = k - (h.at + h.len - 2);
    if (n < 0 || n >= 4) return [];
    const x = i * GAP + h.to, far = n < 2 ? 0 : .1;
    return [-1, 1].flatMap((q): Dot[] => [
      [x + q * (.5 + far), -.14, 0, "#fff8e6"], [x + q * (.6 + far), -.14, 0, "#fff8e6"],
      [x + q * (.3 + far), -.3, 0, "#fff8e6"], [x + q * (.4 + far), -.44, 0, "#fff8e6"],
    ]);
  }));
}

/** The bump: a little gold star between them. */
function bang(_s: Solids, k: number): Dot[] {
  const n = k - BUMP;
  if (n < 0 || n >= 9) return [];
  const r = n < 3 ? 2 : 3, m: Dot[] = [];
  const put = (c: number, up: number, colour: string) => m.push([c / 10, 0, 3 + up / 7.07, colour]);
  if (n < 6) for (const [c, u] of [[0, 0], [1, 0], [-1, 0], [0, 1], [0, -1]]) put(c, u, c || u ? "#f9cc69" : "#fff8e6");
  for (let j = 2; j <= r; j++) for (const [c, u] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) put(c * j, u * j, "#e0ab3e");
  for (const [c, u] of [[2, 2], [-2, 2], [2, -2], [-2, -2]]) put(c, u, "#f9cc69");
  return m;
}

export default {
  loop: LOOP,
  when: ["clubs", "evening"],
  seats: [{ x: 0, y: 0, face: 0 }, { x: GAP, y: 0, face: 0 }],
  least: 2,
  pose,
  flat: [taps],
  stand: [{ x: GAP / 2, y: -.02, draw: bang }],
} satisfies Act;
