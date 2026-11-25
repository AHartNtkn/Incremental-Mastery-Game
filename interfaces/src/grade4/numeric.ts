// Planners for the whole-number formats: chart, column, fact, longdiv, chain.
// Each returns every slot of the task with its right value computed from what
// the player has committed (forward recursion). Holes are the content's call
// tree: a column product needs a fact; an incoming carry or a borrow is a
// carry or borrow step executed inside the commit.

import { digitsOf, near, PLACE, registerFormat, uniq, type G4State, type Slot, type Val } from "./kit";

const num = (v: Val | undefined) => (v === undefined ? NaN : Number(v));
// A number is dragged into the chart and dropped by its first digit: the commit names the column that
// digit lands in (the ones digit then lands in the ones column only if that is the number's top place).
const placeSlot = (id: string, n: number, width: number, label: string, deps: string[] = []): Slot => ({
  id, unit: "pv.place", deps, right: PLACE[String(n).length - 1], label: `the column for the first digit of ${label}`,
  options: PLACE.slice(String(n).length - 1, Math.max(width, String(n).length)), holes: [],
});
const digitOpts = (right: number, max = 9) => uniq([...Array.from({ length: max + 1 }, (_, i) => i), right]);

// ---------------------------------------------------------------- chart
// place: put each number in the chart. g = { nums, width }
registerFormat("place", (s) => s.g.nums.map((n: number, i: number) => placeSlot(`place.${i}`, n, s.g.width, n.toLocaleString("en-US"))));

// compare: place both, then state the relation. g = { a, b, width }
registerFormat("compare", (s) => {
  const { a, b, width } = s.g;
  return [placeSlot("place.a", a, width, "the first number"), placeSlot("place.b", b, width, "the second number"),
    { id: "sign", unit: "pv.compare", deps: ["place.a", "place.b"], right: a < b ? "<" : a > b ? ">" : "=", options: ["<", ">", "="], holes: [], label: "the sign between them" }];
});

// round: place the number, then write it rounded to the place p (a power of ten). g = { n, p, width }
registerFormat("round", (s) => {
  const { n, p, width } = s.g;
  const down = Math.floor(n / p) * p, up = down + p, right = n - down >= p / 2 ? up : down;
  const wrongPlace = (q: number) => Math.round(n / q) * q;
  return [placeSlot("place.n", n, width, "the number"),
    { id: "round", unit: "rnd.round", deps: ["place.n"], right, options: uniq([down, up, wrongPlace(p * 10), wrongPlace(p / 10 >= 1 ? p / 10 : 1), n]), holes: [], label: `the number rounded to the nearest ${PLACE[Math.log10(p)].replace(/s$/, "")}` }];
});

// ---------------------------------------------------------------- column
type ColCtx = { prefix: string; deps: string[] };
/** Column addition of rows (digit arrays, ones first) read from committed values. */
function addRows(rows: number[][], ctx: ColCtx, out: Slot[], unit = "add.col") {
  const top = (r: number[]) => { let k = r.length; while (k > 1 && !r[k - 1]) k--; return k; }; // no padded leading zeros
  const L = Math.max(...rows.map(top));
  let carry = 0;
  for (let i = 0; i < L; i++) {
    const t = rows.reduce((acc, r) => acc + (r[i] ?? 0), 0) + carry;
    const last = i === L - 1;
    out.push({ id: `${ctx.prefix}${i}`, unit, deps: ctx.deps, right: last ? t : t % 10, options: digitOpts(last ? t : t % 10, last ? 19 : 9),
      holes: carry > 0 ? ["add.carry"] : [], label: `the ${PLACE[i]} digit of the ${ctx.prefix.startsWith("s") ? "sum" : "answer"}${last ? " (whole total)" : ""}` });
    carry = Math.floor(t / 10);
  }
}
/** Read a committed row of digits (ones first) from slots prefix0..prefix(L-1); a missing digit reads 0. */
const readRow = (s: G4State, prefix: string, L: number, from = 0) => {
  const out: number[] = [];
  for (let i = from; i < L; i++) { const v = num(s.v[`${prefix}${i}`]); String(isNaN(v) ? 0 : v).split("").reverse().forEach((d, k) => { out[i - from + k] = (out[i - from + k] ?? 0) + Number(d); }); }
  return out;
};

function addPlan(s: G4State): Slot[] {
  const { a, b } = s.g;
  const out: Slot[] = [placeSlot("place.a", a, String(Math.max(a, b)).length + 1, "the first number"), placeSlot("place.b", b, String(Math.max(a, b)).length + 1, "the second number")];
  addRows([digitsOf(a), digitsOf(b)], { prefix: "ans.", deps: ["place.a", "place.b"] }, out);
  return out;
}
registerFormat("add", addPlan);

registerFormat("sub", (s) => {
  const { a, b } = s.g;
  const w = String(a).length + 1;
  const out: Slot[] = [placeSlot("place.a", a, w, "the first number"), placeSlot("place.b", b, w, "the second number")];
  const ta = digitsOf(a), tb = digitsOf(b);
  const top = [...ta], touched = new Set<number>();
  for (let i = 0; i < ta.length; i++) {
    if (top[i] < (tb[i] ?? 0)) {
      let j = i + 1;
      while (top[j] === 0) j++;
      top[j]--; touched.add(j);
      for (let k = j - 1; k > i; k--) { top[k] = 9; touched.add(k); }
      top[i] += 10; touched.add(i);
    }
  }
  for (let i = 0; i < ta.length; i++) {
    const d = top[i] - (tb[i] ?? 0);
    out.push({ id: `ans.${i}`, unit: "sub.col", deps: ["place.a", "place.b"], right: d, options: digitOpts(d), holes: touched.has(i) ? ["sub.borrow"] : [], label: `the ${PLACE[i]} digit of the answer` });
  }
  return out;
});

/** One row of a multiplication by the digit m, written from column `shift`. */
function mulRow(a: number, m: number, prefix: string, shift: number, deps: string[], out: Slot[]) {
  const da = digitsOf(a);
  let carry = 0;
  for (let i = 0; i < da.length; i++) {
    const t = da[i] * m + carry, last = i === da.length - 1;
    out.push({ id: `${prefix}${i + shift}`, unit: "mul.col", deps, right: last ? t : t % 10, options: digitOpts(last ? t : t % 10, last ? 89 : 9),
      holes: ["mul.fact", ...(carry > 0 ? ["add.carry"] : [])], label: `the ${PLACE[i + shift]} digit of the ${shift ? "tens row" : prefix.startsWith("r1") ? "ones row" : "answer"}${last ? " (whole product)" : ""}` });
    carry = Math.floor(t / 10);
  }
}
function mulPlan(s: G4State, pre = ""): Slot[] {
  const { a, b } = s.g;
  const w = String(a * b).length + 1;
  const P = ["place.a", "place.b"].map((x) => pre + x);
  const out: Slot[] = [placeSlot(P[0], a, w, "the first number"), placeSlot(P[1], b, w, "the second number")];
  const db = digitsOf(b);
  if (db.length === 1) { mulRow(a, db[0], `${pre}ans.`, 0, P, out); return out; }
  mulRow(a, db[0], `${pre}r1.`, 0, P, out);
  out.push({ id: `${pre}r2.0`, unit: "mul.2d", deps: P, right: 0, options: digitOpts(0), holes: [], label: "the ones place of the tens row (placeholder)" });
  mulRow(a, db[1], `${pre}r2.`, 1, [...P, `${pre}r2.0`], out);
  const L = String(a).length + 1;
  const rowIds = [...Array.from({ length: L }, (_, i) => `${pre}r1.${i}`), ...Array.from({ length: L + 1 }, (_, i) => `${pre}r2.${i}`)].filter((id) => out.some((x) => x.id === id));
  addRows([readRow(s, `${pre}r1.`, L), readRow(s, `${pre}r2.`, L + 1)], { prefix: `${pre}s.`, deps: rowIds }, out);
  return out;
}
registerFormat("mul", (s) => mulPlan(s));

// ---------------------------------------------------------------- facts
// g = { op, a, b }: mul a x b; div a / b; ten a x b (b a multiple of a power of ten); quot n=a, d=b; rem n=a, d=b
registerFormat("fact", (s) => {
  const { op, a, b } = s.g;
  switch (op) {
    case "mul": return [{ id: "ans", unit: "mul.fact", deps: [], right: a * b, options: near(a * b, [a * (b + 1), (a + 1) * b, a + b]), holes: [], label: `${a} x ${b}` }];
    case "div": return [{ id: "ans", unit: "div.fact", deps: [], right: a / b, options: near(a / b, [a / b + 2, b]), holes: [], label: `${a} / ${b}` }];
    case "ten": { const r = a * b, z = String(b).length - String(b).replace(/0+$/, "").length; return [{ id: "ans", unit: "mul.ten", deps: [], right: r, options: uniq([r, r / 10, r * 10, (a * b) / 10 ** z, r + 10 ** z]) as number[], holes: ["mul.fact"], label: `${a} x ${b}` }]; }
    case "quot": return [quotSlot("ans", a, b, [], `how many ${b}s fit in ${a}`)];
    case "rem": {
      const q = quotSlot("q", a, b, [], `the quotient of ${a} / ${b}`);
      return [q, remSlot("r", a, b, num(s.v.q), ["q"], `the remainder of ${a} / ${b}`)];
    }
  }
  throw new Error(`fact op ${op}`);
});
function quotSlot(id: string, n: number, d: number, deps: string[], label: string): Slot {
  const q = Math.floor(n / d);
  return { id, unit: "div.quot", deps, right: q, options: digitOpts(q), holes: ["mul.fact"], label };
}
function remSlot(id: string, n: number, d: number, q: number, deps: string[], label: string): Slot {
  const r = isNaN(q) ? NaN : n - d * q;
  return { id, unit: "div.rem", deps, right: r, options: uniq([...Array.from({ length: 10 }, (_, i) => i), ...(isNaN(r) || r < 0 ? [] : [r]), d]), holes: ["mul.fact"], label };
}

// ---------------------------------------------------------------- long division
// g = { n, d }. Quotient digit over every column (0 where the divisor does not fit).
function longdivPlan(s: G4State, pre = "", n = s.g.n as number, deps0: string[] = []): Slot[] {
  const d = s.g.d as number;
  const dn = String(n).split("").map(Number); // leading first
  const out: Slot[] = [placeSlot(`${pre}place.n`, n, dn.length + 1, "the number being divided", deps0)];
  let P = dn[0];
  for (let j = 0; j < dn.length; j++) {
    if (j > 0) {
      const r = num(s.v[`${pre}r.${j - 1}`]);
      const right = r * 10 + dn[j];
      out.push({ id: `${pre}down.${j}`, unit: "div.long", deps: [`${pre}r.${j - 1}`], right, options: uniq([right, dn[j], r * 10, r + dn[j], r]).filter((x) => !isNaN(Number(x))), holes: [], label: `the next number to divide after bringing down ${dn[j]}` });
      P = isNaN(num(s.v[`${pre}down.${j}`])) ? right : num(s.v[`${pre}down.${j}`]);
    }
    out.push(quotSlot(`${pre}q.${j}`, P, d, [j === 0 ? `${pre}place.n` : `${pre}down.${j}`], `the quotient digit over the ${PLACE[dn.length - 1 - j]} column`));
    out.push(remSlot(`${pre}r.${j}`, P, d, num(s.v[`${pre}q.${j}`]), [`${pre}q.${j}`], j === dn.length - 1 ? "the final remainder" : `what is left after the ${PLACE[dn.length - 1 - j]} column`));
  }
  return out;
}
registerFormat("longdiv", (s) => longdivPlan(s));

// ---------------------------------------------------------------- chain: (a x b) / d
registerFormat("chain", (s) => {
  const m = mulPlan(s, "m:");
  const sum = m.filter((x) => x.id.startsWith("m:s."));
  const all = sum.every((x) => Object.prototype.hasOwnProperty.call(s.v, x.id));
  const product = all ? Number(readRow(s, "m:s.", sum.length).slice().reverse().join("")) : s.g.a * s.g.b;
  return [...m, ...longdivPlan(s, "d:", product, sum.map((x) => x.id))];
});
