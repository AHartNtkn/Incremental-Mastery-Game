import type { Kind } from "../../../../../src/life/figure";

/** A milk carton. */
export default {
  half: .4, deep: .4, shoulder: .95, top: 1.9, brow: .4,
  build(s, p, colour = "#3f78c9") {
    p.legs(s, .2, .5);
    const z = .5 + p.up, [x, y] = p.at(1);
    p.block(s, colour, .8, .8, z, .34); p.block(s, "white", .8, .8, z + .34, .62);
    s.gable(colour, x, y - .4, z + .96, .8, .8, .4, p.face % 2 ? "y" : "x"); p.block(s, "white", .8, .12, z + 1.3, .2);
    return p.eyes(x, .4, z + .56, .18, [-.02, .2]);
  },
} satisfies Kind;
