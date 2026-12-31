import { lighter, type Kind } from "../../../../../src/life/figure";

/** A toy brick with two studs. */
export default {
  half: .5, deep: .31, shoulder: .8, top: 1.34, brow: .4,
  build(s, p, colour = "#4aa35c") {
    p.legs(s, .24, .4);
    const z = .42 + p.up, [x, y] = p.at(1);
    p.block(s, colour, 1, .62, z, .72);
    for (const q of [-1, 1]) s.cyl(lighter(colour, .4), x + p.rx * q * .25, y + p.ry * q * .25, z + .72, .19, .2);
    return p.eyes(x, p.face === 0 ? .31 : .5, z + .36, .2, [-.04, .16]);
  },
} satisfies Kind;
