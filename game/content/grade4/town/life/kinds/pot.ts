import type { Kind } from "../../../../../src/life/figure";

/** A potted sprout. */
export default {
  half: .44, deep: .44, shoulder: .85, top: 2, brow: .2,
  build(s, p, colour = "#d9824c") {
    p.legs(s, .2, .45);
    const z = .45 + p.up, [x, y] = p.at(2.2);
    s.cyl(colour, ...p.at(0), z, .38, .14); s.cyl(colour, ...p.at(0), z + .14, .43, .62); s.cyl(colour, ...p.at(.8), z + .74, .5, .2); s.cyl("soil", ...p.at(.8), z + .88, .38, .07);
    s.cyl("#5a9c48", x, y, z + .9, .08, .45);
    for (const q of [-1, 1]) s.ball(q < 0 ? "#7dbb55" : "#5a9c48", x + q * .29, y, z + 1.52 + q * .07, .25, .6);
    return p.eyes(p.at(.6)[0], .43, z + .34, .17, [0, .22]);
  },
} satisfies Kind;
