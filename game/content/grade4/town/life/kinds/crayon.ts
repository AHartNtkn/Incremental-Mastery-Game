import { lighter, type Kind } from "../../../../../src/life/figure";

export default {
  half: .38, deep: .38, shoulder: 1.15, top: 2.2, brow: .2,
  build(s, p, colour = "#d9483f") {
    p.legs(s);
    const z = .6 + p.up, band = "#5a1f3a";
    s.cyl(colour, ...p.at(0), z, .36, .2); s.cyl(band, ...p.at(.5), z + .18, .37, .14); s.cyl(colour, ...p.at(.8), z + .32, .38, .72); s.cyl(band, ...p.at(1.2), z + 1.04, .37, .14);
    s.cyl(lighter(colour, .4), ...p.at(1.4), z + 1.18, .32, .1); s.cone(lighter(colour, .4), ...p.at(1.8), z + 1.28, .27, .14, .44);
    return p.eyes(p.at(1)[0], .38, z + .58);
  },
} satisfies Kind;
