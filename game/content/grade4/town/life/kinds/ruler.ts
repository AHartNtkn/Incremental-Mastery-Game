import type { Kind } from "../../../../../src/life/figure";

export default {
  half: .31, deep: .17, shoulder: 1.2, top: 2.2, brow: .31,
  build(s, p, colour = "#f0c95c") {
    p.legs(s, .16, .5);
    const z = .5 + p.up, across = p.face % 2 === 0, [w, d] = across ? [.62, .24] : [.34, .62];
    for (let i = 0; i < 8; i++) {
      const [x, y] = p.at(i * .22), mark = i % 2 ? .2 : .1;
      s.box(colour, x, y - d / 2, z + i * .21, w, d, .22);
      if (across) s.box("#6b4330", x - .31 + mark / 2, y - d / 2 - .02, z + i * .21 + .02, mark, .04, .12);
    }
    return p.eyes(p.at(1.2)[0], p.face === 0 ? .12 : .31, z + 1.18, .13, [-.1, .1]);
  },
} satisfies Kind;
