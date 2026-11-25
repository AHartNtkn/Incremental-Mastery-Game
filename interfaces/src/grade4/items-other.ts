// Gate items for fractions, mixed numbers, decimals, factor pairs, rectangles, angles and units
// (content/grade4; ids as in dag.json). Seed 0 is the example in traces.py.

import { makeItem, plan, type G4Item, type G4State, type ItemSpec } from "./kit";
import { UNIT_PAIRS } from "./other";

const v = (s: G4State, id: string) => (Object.prototype.hasOwnProperty.call(s.v, id) ? String(s.v[id]) : "_");
const show = (s: G4State) => plan(s).map((x) => `${x.label}: ${v(s, x.id)}`).join("\n");
const S = (x: Omit<ItemSpec, "show">): G4Item => makeItem({ ...x, show });
const fr = (f: number[]) => `${f[0]}/${f[1]}`;
const mx = (f: number[], d: number) => `${f[0]} ${f[1]}/${d}`;
const DENS = [2, 3, 4, 5, 6, 8, 10, 12];
const gcd = (a: number, b: number): number => (b ? gcd(b, a % b) : a);

export const OTHER_ITEMS: G4Item[] = [
  S({ id: "frac.equiv/up", node: "frac.equiv", claim: "frac.equiv", fmt: "equiv", example: { n: 3, d: 4, D: 12 },
    draw: (r) => { const d = r.int(2, 10), k = r.int(2, 10), n = r.int(1, d - 1); return { n, d, D: d * k }; }, prompt: (g) => `${g.n}/${g.d} = _/${g.D}` }),
  S({ id: "frac.equiv/down", node: "frac.equiv", claim: "frac.equiv", fmt: "equiv", example: { n: 18, d: 24, D: 4 },
    draw: (r) => { const D = r.int(2, 10), k = r.int(2, 10), m = r.int(1, D - 1); return { n: m * k, d: D * k, D }; }, prompt: (g) => `${g.n}/${g.d} = _/${g.D}` }),
  S({ id: "frac.compare/main", node: "frac.compare", claim: "frac.compare", fmt: "frac_compare", example: { a: [3, 4], b: [5, 8] },
    draw: (r) => { const da = r.pick(DENS), db = r.pick(DENS), a = [r.int(1, da - 1), da], b = [r.int(1, db - 1), db]; return da !== db && a[0] * db !== b[0] * da && (da * db) / gcd(da, db) <= 24 ? { a, b } : undefined; },
    prompt: (g) => `Compare ${fr(g.a)} and ${fr(g.b)}.` }),
  S({ id: "frac.add_like/main", node: "frac.add_like", claim: "frac.add_like", fmt: "frac_op", example: { op: "add", a: [3, 8], b: [4, 8] },
    draw: (r) => { const d = r.int(3, 12), x = r.int(1, d - 2), y = r.int(1, d - 1 - x); return { op: "add", a: [x, d], b: [y, d] }; }, prompt: (g) => `${fr(g.a)} + ${fr(g.b)}` }),
  S({ id: "frac.sub_like/main", node: "frac.sub_like", claim: "frac.sub_like", fmt: "frac_op", example: { op: "sub", a: [7, 10], b: [3, 10] },
    draw: (r) => { const d = r.int(3, 12), x = r.int(2, d), y = r.int(1, x - 1); return { op: "sub", a: [x, d], b: [y, d] }; }, prompt: (g) => `${fr(g.a)} - ${fr(g.b)}` }),
  S({ id: "frac.times_whole/main", node: "frac.times_whole", claim: "frac.times_whole", fmt: "frac_op", example: { op: "times", a: [2, 5], b: 3 },
    draw: (r) => { const d = r.int(2, 10), n = r.int(1, d - 1), k = r.int(2, 9); return n * k <= 100 && n > 1 ? { op: "times", a: [n, d], b: k } : undefined; }, prompt: (g) => `${g.b} x ${fr(g.a)}` }),
  S({ id: "mix.split/main", node: "mix.split", claim: "mix.split", fmt: "mixed", example: { op: "split", n: 11, d: 4 },
    draw: (r) => { const d = r.int(2, 9), n = r.int(d + 1, 10 * d - 1); return n % d && n >= 2 * d ? { op: "split", n, d } : undefined; }, prompt: (g) => `Write ${g.n}/${g.d} as a mixed number.` }),
  S({ id: "mix.join/main", node: "mix.join", claim: "mix.join", fmt: "mixed", example: { op: "join", w: 2, n: 3, d: 4 },
    draw: (r) => { const d = r.int(2, 10), w = r.int(2, 9); return { op: "join", w, n: r.int(1, d - 1), d }; }, prompt: (g) => `Write ${g.w} ${g.n}/${g.d} as a fraction.` }),
  S({ id: "mix.combine/add", node: "mix.combine", claim: "mix.combine", fmt: "mixed", example: { op: "add", a: [2, 1], b: [1, 3], d: 5 },
    draw: (r) => { const d = r.int(3, 12), x = r.int(1, d - 2), y = r.int(1, d - 1 - x); return { op: "add", a: [r.int(1, 9), x], b: [r.int(1, 9), y], d }; }, prompt: (g) => `${mx(g.a, g.d)} + ${mx(g.b, g.d)}` }),
  S({ id: "mix.combine/sub", node: "mix.combine", claim: "mix.combine", fmt: "mixed", example: { op: "sub", a: [4, 5], b: [1, 2], d: 8 },
    draw: (r) => { const d = r.int(3, 12), x = r.int(2, d - 1), y = r.int(1, x - 1), w = r.int(2, 9); return { op: "sub", a: [w, x], b: [r.int(1, w - 1), y], d }; }, prompt: (g) => `${mx(g.a, g.d)} - ${mx(g.b, g.d)}` }),
  S({ id: "mix.regroup/main", node: "mix.regroup", claim: null, fmt: "mixed", example: { op: "regroup", a: [2, 3], b: [1, 2], d: 4 },
    draw: (r) => { const d = r.int(3, 9), x = r.int(2, d - 1), y = r.int(d - x + 1, d - 1); return y > 0 && x + y > d ? { op: "regroup", a: [r.int(1, 9), x], b: [r.int(1, 9), y], d } : undefined; }, prompt: (g) => `${mx(g.a, g.d)} + ${mx(g.b, g.d)}` }),
  S({ id: "mix.rename/main", node: "mix.rename", claim: "mix.rename", fmt: "mixed", example: { op: "rename", a: [3, 1], b: [1, 3], d: 4 },
    draw: (r) => { const d = r.int(3, 12), x = r.int(1, d - 2), y = r.int(x + 1, d - 1), w = r.int(2, 9); return { op: "rename", a: [w, x], b: [r.int(0, w - 1), y], d }; }, prompt: (g) => `${mx(g.a, g.d)} - ${mx(g.b, g.d)}` }),
  S({ id: "dec.write/main", node: "dec.write", claim: "dec.write", fmt: "dec_write", example: { w: 3, n: 7, den: 100 },
    draw: (r) => { const den = r.pick([10, 100]), n = r.int(1, den - 1); return n % 10 === 0 ? undefined : { w: r.int(0, 99), n, den }; }, prompt: (g) => `Write ${g.w ? `${g.w} ` : ""}${g.n}/${g.den} as a decimal.` }),
  S({ id: "dec.place/main", node: "dec.place", claim: "dec.place", fmt: "dec_place", example: { nums: ["30.4", "0.07", "5.62"] },
    draw: (r) => { const one = () => { const w = r.pick([0, 0, r.int(1, 9), r.int(10, 99)]); const k = r.int(1, 2); const f = String(r.int(1, 10 ** k - 1)).padStart(k, "0"); return /0$/.test(f) ? undefined : `${w}.${f}`; }; const nums = [one(), one(), one()]; return nums.every(Boolean) ? { nums } : undefined; },
    prompt: (g) => `Put ${g.nums.join(", ")} in the place-value chart.` }),
  S({ id: "dec.add/main", node: "dec.add", claim: null, fmt: "dec_add", example: { t: 3, h: 4 },
    draw: (r) => ({ t: r.int(1, 9), h: r.int(1, 99) }), prompt: (g) => `${g.t}/10 + ${g.h}/100 = _/100` }),
  S({ id: "dec.compare/main", node: "dec.compare", claim: null, fmt: "dec_compare", example: { a: "0.4", b: "0.38" },
    draw: (r) => { const mk = () => (r.int(0, 9) + r.int(1, 99) / 100).toFixed(r.pick([1, 2])).replace(/(\.\d)0$/, "$1"); const a = mk(), b = mk(); return Number(a) !== Number(b) ? { a, b } : undefined; },
    prompt: (g) => `Compare ${g.a} and ${g.b}.` }),
  S({ id: "fac.pairs/main", node: "fac.pairs", claim: "fac.pairs", fmt: "factor_list", example: { n: 24 },
    draw: (r) => { const n = r.int(12, 100); let k = 0; for (let a = 2; a * a <= n; a++) if (n % a === 0 && n / a <= 10) k++; return k >= 2 ? { n } : undefined; }, prompt: (g) => `List every factor pair of ${g.n}.` }),
  S({ id: "geo.area/main", node: "geo.area", claim: "geo.area", fmt: "rect", example: { op: "area", l: 8, w: 7 },
    draw: (r) => ({ op: "area", l: r.int(2, 10), w: r.int(2, 10) }), prompt: (g) => `A ${g.l} m by ${g.w} m rectangle. What is its area?` }),
  S({ id: "geo.perim/main", node: "geo.perim", claim: "geo.perim", fmt: "rect", example: { op: "perim", l: 12, w: 9 },
    draw: (r) => { const l = r.int(2, 25), w = r.int(2, 25); return l !== w ? { op: "perim", l, w } : undefined; }, prompt: (g) => `A ${g.l} m by ${g.w} m rectangle. What is its perimeter?` }),
  S({ id: "geo.side/main", node: "geo.side", claim: "geo.side", fmt: "rect", example: { op: "side", area: 48, w: 6 },
    draw: (r) => { const w = r.int(2, 10), l = r.int(2, 10); return { op: "side", area: w * l, w }; }, prompt: (g) => `A rectangle has area ${g.area} m² and width ${g.w} m. How long is it?` }),
  S({ id: "ang.measure/main", node: "ang.measure", claim: "ang.measure", fmt: "protractor", example: { op: "measure", deg: 65, rot: 20 },
    draw: (r) => { const deg = r.int(10, 170); return deg === 90 ? undefined : { op: "measure", deg, rot: r.int(0, 359) }; }, prompt: () => "Measure the angle." }),
  S({ id: "ang.draw/main", node: "ang.draw", claim: "ang.draw", fmt: "protractor", example: { op: "draw", deg: 125, rot: 0 },
    draw: (r) => { const deg = 5 * r.int(2, 34); return deg === 90 ? undefined : { op: "draw", deg, rot: r.int(0, 359) }; }, prompt: (g) => `Draw a ${g.deg}° angle on the ray.` }),
  S({ id: "ang.add/main", node: "ang.add", claim: "ang.add", fmt: "protractor", example: { op: "add", whole: 90, part: 35 },
    draw: (r) => { const whole = r.int(20, 99), part = r.int(5, whole - 5); return { op: "add", whole, part }; }, prompt: (g) => `Angle ABC is ${g.whole}°. Ray BD splits it, and angle ABD is ${g.part}°. What is angle DBC?` }),
  S({ id: "unit.factor/main", node: "unit.factor", claim: "unit.factor", fmt: "convert", example: { op: "factor", pairs: [0, 4, 3] },
    draw: (r) => { const p = [0, 1, 2, 3, 4, 5]; const out: number[] = []; while (out.length < 3) { const x = r.pick(p); if (!out.includes(x)) out.push(x); } return { op: "factor", pairs: out }; },
    prompt: (g) => g.pairs.map((p: number) => `1 ${UNIT_PAIRS[p][0]} = _ ${UNIT_PAIRS[p][1]}`).join(";  ") }),
  S({ id: "unit.convert/main", node: "unit.convert", claim: "unit.convert", fmt: "convert", example: { op: "convert", pair: 4, count: 7 },
    draw: (r) => ({ op: "convert", pair: r.int(0, 5), count: r.int(2, 9) }), prompt: (g) => `${g.count} ${UNIT_PAIRS[g.pair][0]} = _ ${UNIT_PAIRS[g.pair][1]}` }),
];
