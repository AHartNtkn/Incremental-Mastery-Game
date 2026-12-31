/** Painting at an easel: a few slow strokes, a lean back to look, and on again. A friend looks on and claps softly. */
import type { Dot, Solids, V3 } from "../../../../../src/life/draw";
import type { Act, Face, Hold, Pose, Thing } from "../../../../../src/life/figure";
import { smooth, span } from "../../../../../src/life/motion";
import { C45, px } from "../../../../../src/life/pixels";

const SEATS: { x: number; y: number; face: Face }[] = [{ x: -1.9, y: -.15, face: 1 }, { x: 1.85, y: -.1, face: 3 }];
const EY = .3;   // where the easel stands
/** The finished picture in its frame, one letter a pixel: sky, sun, cloud, far hill, near hill. */
const ART = ["FFFFFFFFFFFFFFFFFF",
             "FbbbbbbbbbbbbbbbbF",
             "FbbbbbbbbbbbbyybbF",
             "FbbbbbbbbbbbyyyybF",
             "FbbbwwbbbbbbyyyybF",
             "FbbwwwwwbbbbbyybbF",
             "FbbbbbbbbbbbbbbbbF",
             "FbbbbbbbbbbbbbbbbF",
             "FbbbbggggbbbbbbbbF",
             "FbbggggggggbbbdddF",
             "FbggggggggggbddddF",
             "FgggggggggggdddddF",
             "FggggggggggggddddF",
             "EEEEEEEEEEEEEEEEEE"];
const INKS: Record<string, string> = { F: "#f8efdc", E: "#cdb58e", b: "#96cde6", y: "#f9c838", w: "#fbf8f0", g: "#74b04c", d: "#4d8c48" };
const BOTTOM = 7;   // screen pixels from the easel's foot to the canvas's lower edge

/** Drawn pixel by pixel so that it stays crisp; only its feet are solid, for a small shadow under each. */
function easel(s: Solids, _k: number, thing?: Thing): Dot[] | void {
  if (thing) return;   // the upgrade's own easel is already drawn at its building
  const at = new Map<string, [number, number, string]>();
  const put = (c: number, r: number, colour: string) => at.set(`${c},${r}`, [c, r, colour]);
  const leg = (c0: number, r0: number, c1: number, r1: number, light: string, dark: string) => {
    for (let r = r0; r <= r1; r++) {
      const c = Math.round(c0 + (c1 - c0) * (r - r0) / (r1 - r0));
      put(c, r, light); put(c + 1, r, dark);
    }
  };
  leg(-1, 3, -1, 8, "#7c4d2e", "#5b3626");   // the back leg
  for (const [c0, c1] of [[-10, -5], [8, 3]]) leg(c0, 0, c1, 20, "#b9824f", "#7c4d2e");
  leg(-1, 21, -1, 23, "#b9824f", "#7c4d2e");
  for (let c = -11; c < 11; c++) { put(c, 6, "#d8ab6e"); put(c, 5, "#7c4d2e"); }
  [...ART].reverse().forEach((row, r) => [...row].forEach((ch, c) => put(c - 9, BOTTOM + r, INKS[ch])));
  for (const x of [-.95, .9]) s.ball("darkwood", x, 0, .03, .09);
  return [...at.values()].map(([c, r, colour]) => px(c, r, colour));
}
function pot(s: Solids) {
  s.cyl("blue", 0, 0, 0, .25, .34); s.cyl("metal", 0, 0, .34, .28, .06); s.cyl("orange", 0, 0, .38, .2, .04);
}

const back = (k: number) => smooth(span(k, 42, 51)) - smooth(span(k, 61, 72));   // 0 at the canvas, 1 stood back looking
const brush = (i: number, dx: number, stroke: number, away: number): Hold => (s, _p, hands) => {
  const seat = SEATS[i], hand = hands[0], [hx, hy, hz] = hand;
  // At the canvas: the tip sits on the picture, a little above the hand.
  const tx = -.4 + .1 * stroke - (seat.x + dx), ty = -.12 - seat.y;
  const v = Math.min(1.6, Math.max(1.05, (seat.y + hy + hz) * C45 + .1)) + .2 * stroke;
  const on = [tx, ty, v / C45 - ty - seat.y], off = [hx + .42, hy, hz + .34];
  const tip = on.map((a, j) => a + (off[j] - a) * away) as V3, mid = hand.map((h, j) => h + (tip[j] - h) * .74) as V3;
  for (let n = 0; n <= 10; n++) s.ball("blue", hx + (mid[0] - hx) * n / 10, hy + (mid[1] - hy) * n / 10, hz + (mid[2] - hz) * n / 10, .065);
  s.ball("metal", ...mid, .1); s.ball("red", ...tip, .16);
  s.ball("black", hx, hy, hz, .1);
};
const mitts: Hold = (s, _p, hands) => { for (const h of hands) s.ball("black", ...h, .11); };

function pose(i: number, k: number): Pose {
  if (i === 0) {
    const b = back(k), stroke = k < 42 ? Math.sin(2 * Math.PI * k / 14) : 0, dx = -.32 * b;
    return { dx, blink: k === 55 || k === 56, arms: [[1, -.08, .32 - .14 * b + .04 * stroke, -.22 + .14 * stroke - .1 * b]], hold: brush(i, dx, stroke, b) };
  }
  // The friend: two small nods while the strokes go on, soft claps when the painter stands back.
  const q: Pose = { blink: k === 30 || k === 31 };
  if (12 <= k && k < 28) q.hop = .1 * Math.sin(Math.PI * (k - 12) / 8) ** 2;
  const up = smooth(span(k, 46, 51)) - smooth(span(k, 64, 69));
  if (up > 0) {
    const gap = 52 <= k && k < 64 ? .5 - .5 * Math.cos(2 * Math.PI * (k - 52) / 6) : 1;
    // Both on the far side, so that only the hands show, in front of whoever it is.
    q.arms = [[-1, -.12, .1 + .22 * up, -.35 + .18 * up - .14 * gap * up], [-1, -.12, .1 + .22 * up, -.35 + .18 * up + .3 * gap * up]];
    q.hold = mitts;
  }
  return q;
}

export default {
  loop: 72,
  when: ["clubs"],
  seats: SEATS,
  least: 1,
  pose,
  stand: [{ x: 0, y: EY, draw: easel }, { x: -1.2, y: -.75, draw: pot }],
} satisfies Act;
