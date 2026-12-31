import type { Kind } from "../../../../../src/life/figure";

/** A horseshoe magnet: its two ends are its legs. */
export default {
  half: .6, deep: .21, shoulder: .95, top: 1.6, brow: .3,
  build(s, p, colour = "#d9483f") {
    const R = .44, top = .95 + p.up * .6, [x, y] = p.at(1);
    for (const q of [-1, 1] as const) {
      const [a, lift] = p.leg(q);
      for (let i = 0; i < 7; i++) {
        const k = i / 6, f = a * .2 * (1 - k);
        s.ball(i < 2 ? "metal" : colour, p.rx * q * R + p.fx * f, p.ry * q * R + p.fy * f, .12 + lift + (top - .12 - lift) * k, .21);
      }
    }
    for (let i = 0; i < 13; i++) { const t = Math.PI * i / 12, c = R * Math.cos(t); s.ball(colour, x + p.rx * c, y + p.ry * c, top + R * Math.sin(t), .21); }
    return p.eyes(x, .21, top + .62, .15, [-.12, .1]);
  },
} satisfies Kind;
