import type { Kind } from "../../../../../src/life/figure";

import type { Dot } from "../../../../../src/life/draw";

/** They walk on their blades. */
export default {
  half: .3, deep: .12, shoulder: 1.1, top: 1.75, brow: .45,
  build(s, p, colour = "#ea8a3c") {
    const pivot = 1 + p.up * .5, f = p.pose.step, open = f === undefined ? .2 : [.32, .1, .32, .1][f];
    for (const q of [-1, 1] as const) {
      const lift = p.leg(q)[1] * .8;
      for (let i = 0; i < 12; i++) { const k = i / 11; s.ball("metal", q * open * k, 0, pivot * (1 - k) + (.06 + lift) * k, .12 - .05 * k); }
      s.disc(colour, -q * .27, -.08, pivot + .42, .29, .16); s.disc("white", -q * .27, -.1, pivot + .42, .17, .05);
    }
    s.ball("brass", 0, -.12, pivot, .08);
    if (p.face === 2) return [];
    const off = [0, .07, 0, -.07][p.face], [right, up] = p.gaze();
    return ([-1, 1] as const).flatMap((q): Dot[] => p.shut(q) ? [[q * .27 + off, -.1, pivot + .38, "#c96a2a"]] : [.38, .52].map((z): Dot => [q * .27 + off + right, -.1, pivot + z + up, "#2b2140"]));
  },
} satisfies Kind;
