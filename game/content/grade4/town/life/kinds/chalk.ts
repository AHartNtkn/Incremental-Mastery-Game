import type { Kind } from "../../../../../src/life/figure";

export default {
  half: .27, deep: .27, shoulder: .85, top: 1.28, brow: .22,
  build(s, p, colour = "#f3f0ea") {
    p.legs(s, .13, .5, .18, .06);
    const z = .5 + p.up;
    s.cyl(colour, ...p.at(.4), z, .27, .66); s.cone(colour, ...p.at(1.2), z + .66, .27, .2, .12);
    return p.eyes(p.at(.7)[0], .27, z + .36, .12, [-.06, .16]);
  },
} satisfies Kind;
