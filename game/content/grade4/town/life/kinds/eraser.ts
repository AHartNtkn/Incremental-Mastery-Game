import type { Kind } from "../../../../../src/life/figure";

export default {
  half: .53, deep: .31, shoulder: .95, top: 1.44, brow: .49,
  build(s, p, colour = "#3f78c9") {
    p.legs(s, .24, .4);
    const z = .42 + p.up;
    p.block(s, colour, 1.06, .62, z, .5); p.block(s, "cream", 1.08, .64, z + .3, .16); p.block(s, "pink", .98, .54, z + .5, .52);
    return p.eyes(p.at(1)[0], p.face === 0 ? .27 : .49, z + .6, .2, [-.04, .16]);
  },
} satisfies Kind;
