// Gate items for the whole-number nodes of content/grade4 (ids as in dag.json).
// Seed 0 is the example in content/grade4/traces.py; other seeds draw from the
// item's params, rejecting draws whose routes would differ from the item's
// (a lesson must never open on an instance that needs an unmastered unit).

import { digitsOf, fmtNum, makeItem, plan, type G4Item, type G4State, type ItemSpec, type Rng } from "./kit";
import "./numeric";

// ---------------------------------------------------------------- constraint helpers
const carriesOf = (rows: number[]) => { // column carries out of each non-leading column, adding the rows
  const ds = rows.map(digitsOf), L = Math.max(...ds.map((d) => d.length));
  let c = 0; const out: number[] = [];
  for (let i = 0; i < L; i++) { const t = ds.reduce((a, d) => a + (d[i] ?? 0), 0) + c; c = Math.floor(t / 10); if (i < L - 1) out.push(c); }
  return out;
};
const nonLeadingCarries = (rows: number[]) => carriesOf(rows).filter((c) => c > 0).length;
const mulCarries = (a: number, m: number) => { const da = digitsOf(a); let c = 0, k = 0; for (let i = 0; i < da.length; i++) { const t = da[i] * m + c; c = Math.floor(t / 10); if (i < da.length - 1 && c > 0) k++; } return k; };
const borrowsOf = (a: number, b: number) => { const ta = digitsOf(a), tb = digitsOf(b); let k = 0, br = 0; for (let i = 0; i < ta.length; i++) { const t = ta[i] - br - (tb[i] ?? 0); br = t < 0 ? 1 : 0; k += br; } return k; };
const ndig = (r: Rng, lo: number, hi: number) => { const k = r.int(lo, hi); return r.int(10 ** (k - 1), 10 ** k - 1); };
const hasInteriorZero = (n: number) => /\d0+\d/.test(String(n));

// ---------------------------------------------------------------- text renderings (the prototype's fallback view)
const v = (s: G4State, id: string) => (Object.prototype.hasOwnProperty.call(s.v, id) ? String(s.v[id]) : "_");
const showSlots = (s: G4State) => plan(s).map((x) => `${x.label}: ${v(s, x.id)}`).join("\n");
const showPlace = (s: G4State) => `Chart columns: ${["hundred-thousands", "ten-thousands", "thousands", "hundreds", "tens", "ones"].slice(-((s.g.width as number) ?? 6)).join(" | ")}\n` + showSlots(s);

const S = (x: ItemSpec): G4Item => makeItem(x);

export const NUMERIC_ITEMS: G4Item[] = [
  S({ id: "pv.place/main", node: "pv.place", claim: "pv.place", fmt: "place",
    example: { nums: [40702, 815, 3096], width: 6 },
    draw: (r) => { const nums = [ndig(r, 4, 6), ndig(r, 2, 3), ndig(r, 4, 5)]; return nums.some(hasInteriorZero) ? { nums, width: 6 } : undefined; },
    prompt: (g) => `Put ${g.nums.map(fmtNum).join(", ")} in the place-value chart.`, show: showPlace }),
  S({ id: "pv.compare/main", node: "pv.compare", claim: "pv.compare", fmt: "compare",
    example: { a: 52318, b: 52381, width: 6 },
    draw: (r) => {
      const a = ndig(r, 4, 6);
      if (r.next() < 0.3) { const b = ndig(r, 3, String(a).length - 1); return b >= 100 && String(b)[0] > String(a)[0] ? { a, b, width: 6 } : undefined; }
      const da = String(a).split(""); const i = r.int(1, da.length - 1); da[i] = String((Number(da[i]) + r.int(1, 9)) % 10);
      const b = Number(da.join("")); return b !== a ? (r.next() < 0.5 ? { a, b, width: 6 } : { a: b, b: a, width: 6 }) : undefined;
    },
    prompt: (g) => `Compare ${fmtNum(g.a)} and ${fmtNum(g.b)}.`, show: showPlace }),
  S({ id: "rnd.round/main", node: "rnd.round", claim: "rnd.round", fmt: "round",
    example: { n: 47362, p: 100, width: 6 },
    draw: (r) => { const n = ndig(r, 4, 6), p = r.pick([10, 100, 1000]); const k = Math.floor(n / p) % 10; return k !== 9 && n % p !== 0 && n >= 10 * p ? { n, p, width: 6 } : undefined; },
    prompt: (g) => `Round ${fmtNum(g.n)} to the nearest ${({ 10: "ten", 100: "hundred", 1000: "thousand" } as any)[g.p]}.`, show: showPlace }),
  S({ id: "add.col/main", node: "add.col", claim: "add.col", fmt: "add", example: { a: 3421, b: 2356 },
    draw: (r) => { const a = ndig(r, 3, 5), b = ndig(r, 3, 5); return carriesOf([a, b]).every((c) => c === 0) && String(a + b).length === String(Math.max(a, b)).length ? { a, b } : undefined; },
    prompt: (g) => `${fmtNum(g.a)} + ${fmtNum(g.b)}`, show: showSlots }),
  S({ id: "add.carry/main", node: "add.carry", claim: "add.carry", fmt: "add", example: { a: 4386, b: 2795 },
    draw: (r) => { const a = ndig(r, 3, 5), b = ndig(r, 3, 5), k = nonLeadingCarries([a, b]); return k >= 1 && k <= 3 ? { a, b } : undefined; },
    prompt: (g) => `${fmtNum(g.a)} + ${fmtNum(g.b)}`, show: showSlots }),
  S({ id: "sub.col/main", node: "sub.col", claim: "sub.col", fmt: "sub", example: { a: 7869, b: 3425 },
    draw: (r) => { const a = ndig(r, 3, 5), b = ndig(r, 3, String(a).length); return a > b && borrowsOf(a, b) === 0 && String(a - b).length === String(a).length ? { a, b } : undefined; },
    prompt: (g) => `${fmtNum(g.a)} - ${fmtNum(g.b)}`, show: showSlots }),
  S({ id: "sub.borrow/main", node: "sub.borrow", claim: "sub.borrow", fmt: "sub", example: { a: 6042, b: 2718 },
    draw: (r) => { const a = ndig(r, 3, 5), b = ndig(r, 3, String(a).length); const k = borrowsOf(a, b); return a > b && k >= 1 && k <= 3 && String(a - b).length === String(a).length ? { a, b } : undefined; },
    prompt: (g) => `${fmtNum(g.a)} - ${fmtNum(g.b)}`, show: showSlots }),
  S({ id: "mul.fact/main", node: "mul.fact", claim: "mul.fact", fmt: "fact", example: { op: "mul", a: 7, b: 8 },
    draw: (r) => ({ op: "mul", a: r.int(0, 10), b: r.int(0, 10) }), prompt: (g) => `${g.a} x ${g.b}`, show: showSlots }),
  S({ id: "div.fact/main", node: "div.fact", claim: "div.fact", fmt: "fact", example: { op: "div", a: 56, b: 7 },
    draw: (r) => { const b = r.int(1, 10), q = r.int(0, 10); return { op: "div", a: b * q, b }; }, prompt: (g) => `${g.a} / ${g.b}`, show: showSlots }),
  S({ id: "mul.ten/main", node: "mul.ten", claim: "mul.ten", fmt: "fact", example: { op: "ten", a: 6, b: 300 },
    draw: (r) => ({ op: "ten", a: r.int(2, 9), b: r.int(1, 9) * 10 ** r.int(1, 3) }), prompt: (g) => `${g.a} x ${fmtNum(g.b)}`, show: showSlots }),
  S({ id: "mul.col/main", node: "mul.col", claim: "mul.col", fmt: "mul", example: { a: 2312, b: 3 },
    draw: (r) => { const a = ndig(r, 2, 4), b = r.int(2, 9); return mulCarries(a, b) === 0 && digitsOf(a)[digitsOf(a).length - 1] * b < 10 ? { a, b } : undefined; },
    prompt: (g) => `${fmtNum(g.a)} x ${g.b}`, show: showSlots }),
  S({ id: "mul.1d/main", node: "mul.1d", claim: null, fmt: "mul", example: { a: 4327, b: 6 },
    draw: (r) => { const a = ndig(r, 2, 4), b = r.int(2, 9), k = mulCarries(a, b); return k >= 1 ? { a, b } : undefined; },
    prompt: (g) => `${fmtNum(g.a)} x ${g.b}`, show: showSlots }),
  S({ id: "mul.2d/main", node: "mul.2d", claim: "mul.2d", fmt: "mul", example: { a: 21, b: 13 },
    draw: (r) => { const a = r.int(11, 99), b = r.int(11, 99), [b0, b1] = digitsOf(b); const ok = mulCarries(a, b0) === 0 && mulCarries(a, b1) === 0 && nonLeadingCarries([a * b0, a * b1 * 10]) === 0; return ok ? { a, b } : undefined; },
    prompt: (g) => `${g.a} x ${g.b}`, show: showSlots }),
  S({ id: "mul.2d_full/main", node: "mul.2d_full", claim: null, fmt: "mul", example: { a: 47, b: 36 },
    draw: (r) => { const a = r.int(11, 99), b = r.int(11, 99), [b0, b1] = digitsOf(b); const k = nonLeadingCarries([a * b0, a * b1 * 10]); return mulCarries(a, b0) + mulCarries(a, b1) + k >= 1 ? { a, b } : undefined; },
    prompt: (g) => `${g.a} x ${g.b}`, show: showSlots }),
  S({ id: "div.quot/main", node: "div.quot", claim: "div.quot", fmt: "fact", example: { op: "quot", a: 47, b: 6 },
    draw: (r) => { const n = r.int(10, 99), d = r.int(2, 9); return n % d !== 0 && n < 10 * d ? { op: "quot", a: n, b: d } : undefined; },
    prompt: (g) => `How many ${g.b}s fit in ${g.a}?`, show: showSlots }),
  S({ id: "div.rem/main", node: "div.rem", claim: "div.rem", fmt: "fact", example: { op: "rem", a: 47, b: 6 },
    draw: (r) => { const n = r.int(10, 99), d = r.int(2, 9); return n % d !== 0 && n < 10 * d ? { op: "rem", a: n, b: d } : undefined; },
    prompt: (g) => `${g.a} / ${g.b} = _ r _`, show: showSlots }),
  S({ id: "div.long/main", node: "div.long", claim: "div.long", fmt: "longdiv", example: { n: 1344, d: 9 },
    draw: (r) => ({ n: ndig(r, 3, 4), d: r.int(2, 9) }), prompt: (g) => `${fmtNum(g.n)} / ${g.d}`, show: showSlots }),
  S({ id: "ms.chain/main", node: "ms.chain", claim: null, fmt: "chain", example: { a: 34, b: 26, d: 7 },
    draw: (r) => { const a = r.int(11, 99), b = r.int(11, 99), [b0, b1] = digitsOf(b); const k = nonLeadingCarries([a * b0, a * b1 * 10]); return mulCarries(a, b0) + mulCarries(a, b1) + k >= 1 ? { a, b, d: r.int(2, 9) } : undefined; },
    prompt: (g) => `(${g.a} x ${g.b}) / ${g.d}`, show: showSlots }),
];
