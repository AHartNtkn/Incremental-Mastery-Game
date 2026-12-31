import type { Kind } from "../../../../../src/life/figure";

/** Point up like a hat, its eraser at its feet. */
export default {
  half: .37, deep: .37, shoulder: 1.25, top: 2.5, brow: .2,
  build(s, p, colour = "#f2bd3a") {
    p.legs(s);
    const z = .66 + p.up;
    s.cyl("pink", ...p.at(0), z, .36, .26); s.cyl("metal", ...p.at(.3), z + .26, .39, .14); s.cyl(colour, ...p.at(.8), z + .4, .37, .95);
    s.cone("#f0d2a4", ...p.at(1.6), z + 1.35, .37, .13, .58); s.cone("black", ...p.at(2), z + 1.93, .13, .02, .22);
    return p.eyes(p.at(1)[0], .37, z + 1.05);
  },
} satisfies Kind;
