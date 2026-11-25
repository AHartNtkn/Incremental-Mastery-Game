// Planners for fractions, mixed numbers, decimals, factor pairs, rectangles,
// angles and unit conversion. Same slot workspace as numeric.ts.

import { near, PLACE, registerFormat, uniq, type G4State, type Slot, type Val } from "./kit";

const num = (v: Val | undefined) => (v === undefined ? NaN : Number(v));
const has = (s: G4State, id: string) => Object.prototype.hasOwnProperty.call(s.v, id);
const lcm = (a: number, b: number) => { const g = (x: number, y: number): number => (y ? g(y, x % y) : x); return (a * b) / g(a, b); };

// ---------------------------------------------------------------- fractions
// equiv: n/d = _/D. g = { n, d, D }
registerFormat("equiv", (s) => {
  const { n, d, D } = s.g, up = D >= d, right = (n * D) / d;
  return [{ id: "num", unit: "frac.equiv", deps: [], right, options: near(right, [n, n + (D - d), up ? D / d : d / D, n * D]).filter(Number.isInteger),
    holes: up ? ["div.fact", "mul.fact"] : ["div.fact", "div.fact"], label: `the numerator of ${n}/${d} written over ${D}` }];
});

// frac_compare: pick a common denominator, rewrite, compare. g = { a: [n, d], b: [n, d] }
registerFormat("frac_compare", (s) => {
  const [[na, da], [nb, db]] = [s.g.a, s.g.b];
  const L = lcm(da, db), common = [L, 2 * L, 3 * L, da * db].filter((x, i, xs) => x <= 100 && xs.indexOf(x) === i);
  const out: Slot[] = [{ id: "den", unit: "frac.compare", deps: [], right: L, accept: common.slice(1), options: uniq([...common, da, db, da + db]), holes: [], label: "a common denominator" }];
  const D = num(s.v.den);
  const rw = (id: string, n: number, d: number) => {
    const r = isNaN(D) ? NaN : (n * D) / d;
    return { id, unit: "frac.equiv", deps: ["den"], right: r, options: uniq([r, n, n + D - d, D / d].filter((x) => Number.isInteger(x) && x >= 0)), holes: ["div.fact", "mul.fact"], label: `the numerator of ${n}/${d} over the common denominator` } as Slot;
  };
  const needA = isNaN(D) ? da !== L : D !== da, needB = isNaN(D) ? db !== L : D !== db;
  if (needA) out.push(rw("na", na, da));
  if (needB) out.push(rw("nb", nb, db));
  const deps = ["den", ...(needA ? ["na"] : []), ...(needB ? ["nb"] : [])];
  const va = na / da, vb = nb / db;
  out.push({ id: "sign", unit: "frac.compare", deps, right: va < vb ? "<" : va > vb ? ">" : "=", options: ["<", ">", "="], holes: [], label: `the sign between ${na}/${da} and ${nb}/${db}` });
  return out;
});

// frac_op: add or subtract like fractions, or a whole times a fraction. g = { op, a: [n, d], b: [n, d] | k }
registerFormat("frac_op", (s) => {
  const { op, a: [n, d], b } = s.g;
  if (op === "times") {
    const r = b * n;
    return [{ id: "num", unit: "frac.times_whole", deps: [], right: r, options: near(r, [n, b + n, b * d]), holes: ["mul.fact"], label: "the numerator of the product" },
      { id: "den", unit: "frac.times_whole", deps: [], right: d, options: uniq([d, b * d]), holes: [], label: "the denominator of the product" }];
  }
  const unit = op === "add" ? "frac.add_like" : "frac.sub_like";
  const r = op === "add" ? n + b[0] : n - b[0];
  return [{ id: "num", unit, deps: [], right: r, options: near(r, [n, b[0]]), holes: [], label: `the numerator of the ${op === "add" ? "sum" : "difference"}` },
    { id: "den", unit, deps: [], right: d, options: uniq([d, op === "add" ? 2 * d : 0]), holes: [], label: `the denominator of the ${op === "add" ? "sum" : "difference"}` }];
});

// dec_add: t/10 + h/100 = _/100 (the rewrite to hundredths is a compact hole)
registerFormat("dec_add", (s) => {
  const { t, h } = s.g, r = 10 * t + h;
  return [{ id: "num", unit: "frac.add_like", deps: [], right: r, options: near(r, [t + h, t * 100 + h, 10 * h + t]), holes: ["div.fact", "mul.fact", "frac.equiv"], label: "the number of hundredths" }];
});

// ---------------------------------------------------------------- mixed numbers
// g = { op, ... }: split n/d; join w n/d; add|sub [w, n] [w, n] over d; regroup (add with a fraction sum over 1); rename (sub needing a whole renamed)
registerFormat("mixed", (s) => {
  const g = s.g, d = g.d as number;
  const denSlot = (unit: string, deps: string[] = []): Slot => ({ id: "den", unit, deps, right: d, options: uniq([d, 2 * d, d + 1]), holes: [], label: "the denominator" });
  switch (g.op) {
    case "split": {
      const q = Math.floor(g.n / d), w = num(s.v.whole);
      return [{ id: "whole", unit: "mix.split", deps: [], right: q, options: near(q, [q + 1]), holes: ["mul.fact", "div.quot"], label: "the whole part" },
        { id: "num", unit: "mix.split", deps: ["whole"], right: isNaN(w) ? NaN : g.n - d * w, options: uniq([...Array.from({ length: d + 1 }, (_, i) => i), ...(isNaN(w) || g.n - d * w < 0 ? [] : [g.n - d * w])]), holes: ["mul.fact", "div.rem"], label: "the numerator of the fraction part" },
        denSlot("mix.split")];
    }
    case "join": {
      const r = g.w * d + g.n;
      return [{ id: "num", unit: "mix.join", deps: [], right: r, options: near(r, [g.w + g.n, g.w * g.n, g.w * d]), holes: ["mul.fact"], label: "the numerator" }, denSlot("mix.join")];
    }
    case "add": case "sub": {
      const [a, b] = [g.a, g.b], add = g.op === "add";
      const fu = add ? "frac.add_like" : "frac.sub_like";
      const wr = add ? a[0] + b[0] : a[0] - b[0], nr = add ? a[1] + b[1] : a[1] - b[1];
      return [{ id: "whole", unit: "mix.combine", deps: [], right: wr, options: near(wr), holes: [], label: "the whole part" },
        { id: "num", unit: fu, deps: [], right: nr, options: near(nr, [Math.abs(a[1] - b[1])]), holes: [], label: "the numerator of the fraction part" }, denSlot(fu)];
    }
    case "regroup": {
      const [a, b] = [g.a, g.b], t = a[1] + b[1], q = Math.floor(t / d);
      return [{ id: "whole", unit: "mix.combine", deps: [], right: a[0] + b[0] + q, options: near(a[0] + b[0] + q, [a[0] + b[0]]), holes: ["mul.fact", "div.quot"], label: "the whole part" },
        { id: "num", unit: "mix.split", deps: [], right: t - q * d, options: near(t - q * d, [t]), holes: ["frac.add_like", "mul.fact", "div.rem"], label: "the numerator of the fraction part" },
        denSlot("frac.add_like")];
    }
    case "rename": {
      const [a, b] = [g.a, g.b];
      const rw = num(s.v.rw), rn = num(s.v.rn);
      return [{ id: "rw", unit: "mix.rename", deps: [], right: a[0] - 1, options: near(a[0] - 1), holes: [], label: `the whole part of ${a[0]} ${a[1]}/${d} renamed` },
        { id: "rn", unit: "mix.rename", deps: ["rw"], right: isNaN(rw) ? NaN : a[1] + d * (a[0] - rw), options: near(a[1] + d, [a[1] + 10, a[1] + 1]), holes: [], label: `the numerator of ${a[0]} ${a[1]}/${d} renamed` },
        { id: "whole", unit: "mix.combine", deps: ["rw", "rn"], right: isNaN(rw) ? NaN : rw - b[0], options: near(isNaN(rw) ? 0 : rw - b[0], [a[0] - b[0]]), holes: [], label: "the whole part of the difference" },
        { id: "num", unit: "frac.sub_like", deps: ["rw", "rn"], right: isNaN(rn) ? NaN : rn - b[1], options: uniq([...near(isNaN(rn) ? 0 : rn - b[1]), Math.abs(a[1] - b[1])]), holes: [], label: "the numerator of the difference" },
        denSlot("frac.sub_like", ["rw", "rn"])];
    }
  }
  throw new Error(`mixed op ${g.op}`);
});

// ---------------------------------------------------------------- decimals
const DPLACE = ["hundredths", "tenths", ...PLACE.slice(0, 4)]; // index i: place 10^(i-2)
const firstPlace = (x: string) => { const [w] = x.split("."); return Number(w) > 0 ? DPLACE[w.length + 1] : /^0\.0/.test(x) ? "hundredths" : "tenths"; };
// dec_write: whole w and n/den (10 or 100) as a decimal. g = { w, n, den }
registerFormat("dec_write", (s) => {
  const { w, n, den } = s.g;
  const r = (w + n / den).toFixed(2).replace(/0$/, den === 10 ? "" : "0").replace(/\.$/, "");
  const right = den === 10 ? `${w}.${n}` : `${w}.${String(n).padStart(2, "0")}`;
  const wrong = [`${w}.${n}`, `${w}.${n}0`, `${w}.00${n}`, `${w}${n}`, `${n}.${w}`].filter((x) => x !== right);
  return [{ id: "dec", unit: "dec.write", deps: [], right, options: uniq([right, ...wrong, r]).filter((x) => x === right || Number(x) !== Number(right)), holes: [], label: `${w ? `${w} ` : ""}${n}/${den} as a decimal` }];
});
// dec_place: put each decimal in the chart (by the column of its first digit). g = { nums: string[] }
const decPlace = (id: string, x: string, label: string): Slot => ({ id, unit: "dec.place", deps: [], right: firstPlace(x), options: DPLACE, holes: [], label: `the column for the first digit of ${label}` });
registerFormat("dec_place", (s) => s.g.nums.map((x: string, i: number) => decPlace(`place.${i}`, x, x)));
// dec_compare: place both, then compare. g = { a, b } as strings
registerFormat("dec_compare", (s) => {
  const { a, b } = s.g, va = Number(a), vb = Number(b);
  return [decPlace("place.a", a, a), decPlace("place.b", b, b),
    { id: "sign", unit: "pv.compare", deps: ["place.a", "place.b"], right: va < vb ? "<" : va > vb ? ">" : "=", options: ["<", ">", "="], holes: [], label: "the sign between them" }];
});

// ---------------------------------------------------------------- factor pairs
// g = { n }: the pairs in order of the smaller factor, then "done"
registerFormat("factor_list", (s) => {
  const n = s.g.n as number, pairs: [number, number][] = [];
  for (let a = 1; a * a <= n; a++) if (n % a === 0) pairs.push([a, n / a]);
  const out: Slot[] = pairs.map(([a, b], k) => {
    const wrong = [a + 1, a + 2].filter((x) => n % x !== 0).map((x) => `${x}x${Math.round(n / x)}`);
    return { id: `pair.${k}`, unit: "fac.pairs", deps: k ? [`pair.${k - 1}`] : [], right: `${a}x${b}`, options: uniq([`${a}x${b}`, ...wrong, ...(pairs[k + 1] ? [`${pairs[k + 1][0]}x${pairs[k + 1][1]}`] : [])]),
      holes: a > 1 && a <= 10 && b <= 10 ? ["div.fact"] : [], label: `factor pair ${k + 1}` };
  });
  out.push({ id: "done", unit: "fac.pairs", deps: [`pair.${pairs.length - 1}`], right: "complete", options: ["complete", "more pairs"], holes: [], label: "whether the list is complete" });
  return out;
});

// ---------------------------------------------------------------- rectangles: g = { op, l, w, area }
registerFormat("rect", (s) => {
  const { op, l, w } = s.g;
  if (op === "area") return [{ id: "ans", unit: "geo.area", deps: [], right: l * w, options: near(l * w, [2 * (l + w), l + w]), holes: ["mul.fact"], label: "the area in square units" }];
  if (op === "perim") return [{ id: "ans", unit: "geo.perim", deps: [], right: 2 * (l + w), options: near(2 * (l + w), [l + w, l * w]), holes: [], label: "the perimeter" }];
  const r = s.g.area / w;
  return [{ id: "ans", unit: "geo.side", deps: [], right: r, options: near(r, [s.g.area - w, s.g.area / 2 - w].filter((x) => x > 0)), holes: ["div.fact"], label: "the missing side" }];
});

// ---------------------------------------------------------------- angles: g = { op, deg, rot, whole, part }
registerFormat("protractor", (s) => {
  const g = s.g;
  if (g.op === "measure") return [{ id: "ans", unit: "ang.measure", deps: [], right: g.deg, options: uniq([g.deg, 180 - g.deg, g.deg + 10, g.deg - 10, g.deg + 5]), holes: [], label: "the angle in degrees" }];
  if (g.op === "draw") return [{ id: "ans", unit: "ang.draw", deps: [], right: g.deg, options: Array.from({ length: 35 }, (_, i) => 5 * (i + 1)), holes: [], label: "where the second ray points (degrees from the first)" }];
  const r = g.whole - g.part;
  return [{ id: "ans", unit: "ang.add", deps: [], right: r, options: near(r, [g.whole + g.part, 180 - r, 90 - r].filter((x) => x > 0)), holes: [], label: "the unknown angle in degrees" }];
});

// ---------------------------------------------------------------- unit conversion
export const UNIT_PAIRS: [string, string, number][] = [["km", "m", 1000], ["m", "cm", 100], ["kg", "g", 1000], ["L", "mL", 1000], ["h", "min", 60], ["min", "s", 60]];
const FACTORS = [10, 12, 60, 100, 1000, 24];
// convert: g = { op: "factor", pairs: number[] } or { op: "convert", pair, count }
registerFormat("convert", (s) => {
  const g = s.g;
  if (g.op === "factor") return (g.pairs as number[]).map((p, i) => { const [b, sm, f] = UNIT_PAIRS[p]; return { id: `f.${i}`, unit: "unit.factor", deps: [], right: f, options: FACTORS, holes: [], label: `1 ${b} in ${sm}` } as Slot; });
  const [b, sm, f] = UNIT_PAIRS[g.pair], r = g.count * f;
  return [{ id: "ans", unit: "unit.convert", deps: [], right: r, options: uniq([r, r / 10, r * 10, g.count * (f === 60 ? 100 : 60), g.count + f]), holes: ["unit.factor", "mul.fact", "mul.ten"], label: `${g.count} ${b} in ${sm}` }];
});

export { has };
