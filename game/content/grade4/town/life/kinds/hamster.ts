import type { Kind } from "../../../../../src/life/figure";

import type { Dot } from "../../../../../src/life/draw";

/** The class hamster, escaped. Upright on its hind legs when it stands or has its hands full, on all fours when it goes. */
export default {
  half: .42, deep: .35, shoulder: .8, top: 1.35, brow: .3,
  build(s, p, c = "#e0954a") {
    const cream = "#f7ead2", ink = p.pose.blink ? "#a5626a" : "#2b2140", open = !p.pose.blink;
    if (p.face % 2 === 1 && p.pose.step !== undefined && !p.pose.arms?.length) {
      const z = .42 + p.up * .4, f = p.fx, st = p.leg(1)[0];
      for (const q of [-1, 1]) for (const e of [-1, 1]) s.ball("pink", f * (e * .3 + st * q * e * .14), -.1 * q, .08, .1);
      s.ball(c, -f * .16, 0, z, .46, .85); s.ball(c, f * .12, 0, z, .4, .85); s.ball(cream, -f * .62, 0, z, .1);
      s.ball(c, f * .5, 0, z + .18, .34, .95); s.ball(c, f * .32, -.05, z + .52, .14);
      return [[f * .56, -.34, z + .24, ink], ...(open ? [[f * .56, -.34, z + .38, ink] as Dot] : []), [f * .84, -.1, z + .2, "#d9707a"],
        ...[.56, .66, .46].map((t): Dot => [f * t, -.34, z, cream]), ...[-.2, -.1, 0, .1, .2].map((t): Dot => [f * t, -.4, z - .3, cream])];
    }
    const z = .1 + Math.max(0, p.up) * .4, [x] = p.at(1), side = p.fx * .12;
    for (const q of [-1, 1] as const) { const [a, lift] = p.leg(q); s.ball("pink", q * .2, -.12 + a * .12, .08 + lift * .7, .12, .7); }
    s.ball(c, x, 0, z + .42, .48, .9);
    if (p.face !== 2) s.ball(cream, x + side, -.16, z + .36, .35, .95);
    s.ball(c, x + side * .6, 0, z + .98, .45, .8);
    for (const q of [-1, 1]) s.ball(c, x + q * .34, .1, z + 1.26, .15);
    if (p.face === 2) { s.ball(cream, x, .46, z + .3, .1); return []; }
    const m = x + side * 1.4, [right, up] = p.gaze();
    return [...([-1, 1] as const).flatMap((q): Dot[] => p.shut(q) ? [[m + q * .17, -.36, z + 1.08, "#a5626a"]] : [1.08, 1.22].map((e): Dot => [m + q * .17 + right, -.36, z + e + up, "#2b2140"])),
      ...[-.1, .1, .2, -.2, -.3, .3].map((e): Dot => [m + e, -.36, z + .92, cream]), [m, -.36, z + .94, "#d9707a"], ...[-1, 1].map((q): Dot => [x + q * .35, -.05, z + 1.28, "#f3b0b4"])];
  },
} satisfies Kind;
