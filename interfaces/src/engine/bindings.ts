// The legal bindings of a step type's ports (note 69 §4 rules 1 and 4; note 100; note 104).
//
// A `ports` pick binds visible carriers to the step type's input ports. A binding is legal when the
// template's pick law and the ports' declared sorts allow it (rule 1). The ports are the subject's
// declaration (productions.py `ports`, read through procedure/construct.py port_table), and each
// carrier's sort is the subject's membership test applied to its value (productions.py SORTS and
// REFINE), computed by the item compiler for every value the item can show (compile_items.ts). The
// session cannot run the subject's Python, so the grammar of a signature (construct.fits) and the
// ordered readings of note 104 (grade 4's tools/bindings.py LAWS) are written again here. They are
// reproduced against bindings.py's `decodes` and `count` on every context of the stored traces
// (interfaces/scripts/check_bindings.ts), so the two cannot drift apart unseen.
//
// Two laws:
//   - ordered (pick.order "ordered", note 104): the group is a sequence, the commit's inputs in port
//     order, under the published reading (cap on a carrier's uses at single-input ports, the most
//     carriers used twice or more, whether a `*` run and a bounded run may repeat a carrier);
//   - a set (no order): the group is a set of distinct carriers, legal when some order of it fits a
//     signature.
// A mixed signature (two ports of one sort, one of them taking a list) has no stated ordered reading
// (note 104 §1); a binding on one is not legal, and the compiler refuses a rule whose law needs it.

/** A port token: (sort, refinements or null, at least, at most; null is unbounded), as construct.parse_token. */
export type Tok = [string, string[] | null, number, number | null];
/** A production's port declaration: its signatures and the inputs past which no port reads (`extras`). */
export type Ports = { sigs: Tok[][]; extras: number | null };
/** An ordered reading of note 104 §1 (grade 4's tools/bindings.py LAWS): the cap on one carrier's uses at
 *  single-input ports, the most carriers used two or more times there, whether a `*` run and a bounded
 *  run may repeat a carrier, and how far a repeating `*` run reaches ("sort": the display's carriers of
 *  its sort, "all": every carrier). */
export type Reading = { cap: number | null; repeaters: number | null; repStar: boolean; repBounded: boolean; reach: "sort" | "all" };
/** The sorts a value is in, each with its refinement, as the subject's SORTS and REFINE give them; empty
 *  when it is in none. Grade 4's sorts are disjoint (one each); Book I's are not (a point made with facts
 *  is a point and a fact). */
export type Sorted = [string, string | null][];

const isList = (t: Tok) => t[3] === null || t[3] > 1;
/** Does a carrier of these sorts fit the port token: in its sort, with a listed refinement where it lists some? */
const one = (tk: Tok, x: Sorted) => x.some(([s, r]) => s === tk[0] && (tk[1] === null || (r !== null && tk[1].includes(r))));

/** The signatures that are mixed: two ports of one sort, one of them taking a list (note 104 §1). */
export function mixedSigs(p: Ports): Tok[][] {
  return p.sigs.filter((toks) => toks.some((tk, i) => isList(tk) && toks.some((o, j) => j !== i && o[0] === tk[0])));
}

/** Every way the inputs (by their sorts) fill a signature's ports (bindings._parses, construct.fits'
 *  grammar): the signature and the run of input positions each port takes. Inputs past `extras` are
 *  no port's. */
export function* parses(p: Ports, vals: Sorted[]): Generator<[Tok[], number[][]]> {
  function* go(i: number, toks: Tok[]): Generator<number[][]> {
    if (!toks.length) {
      if (i === vals.length || (p.extras !== null && i === p.extras)) yield [];
      return;
    }
    const [tk, ...rest] = toks;
    const top = tk[3] === null ? vals.length - i : Math.min(tk[3], vals.length - i);
    for (let n = tk[2]; n <= top; n++) {
      if (!Array.from({ length: n }, (_, k) => vals[i + k]).every((x) => one(tk, x))) break;
      for (const tail of go(i + n, rest)) yield [Array.from({ length: n }, (_, k) => i + k), ...tail];
    }
  }
  for (const toks of p.sigs) for (const runs of go(0, toks)) yield [toks, runs];
}

/** How far a `*` run that repeats may reach on a display (note 104 §1's reach): the display's carriers
 *  of the port's sort ("sort") or every carrier ("all"). countOrdered, countFree and grade 4's
 *  bindings.count bound such a run by it, and legalOrdered takes no longer run, so the session accepts
 *  exactly the groups it counts (tool review 7, R7-1). */
const reachOf = (tk: Tok, display: Sorted[], r: Reading) => (r.reach === "sort" ? display.filter((x) => x.some(([s]) => s === tk[0])).length : display.length);

/** Is the ordered group `ids` (one carrier per input, in port order; `vals` their sorts) legal under
 *  the reading (bindings.decodes) on a display whose carriers have the sorts `display`? A repeating
 *  `*` run is no longer than its reach there. False on a mixed signature, where no reading is stated. */
export function legalOrdered(p: Ports, ids: string[], vals: Sorted[], r: Reading, display: Sorted[]): boolean {
  const mixed = mixedSigs(p);
  for (const [toks, runs] of parses(p, vals)) {
    if (mixed.includes(toks)) return false;
    const single = toks.flatMap((tk, k) => (tk[3] === 1 && runs[k].length ? [ids[runs[k][0]]] : []));
    const uses = new Map<string, number>();
    for (const c of single) uses.set(c, (uses.get(c) ?? 0) + 1);
    if (r.cap !== null && [...uses.values()].some((n) => n > r.cap!)) continue;
    if (r.repeaters !== null && [...uses.values()].filter((n) => n > 1).length > r.repeaters) continue;
    const ok = toks.every((tk, k) => {
      if (tk[3] === 1) return true;
      const run = runs[k].map((i) => ids[i]);
      if (new Set(run).size === run.length) return true;
      return tk[3] === null ? r.repStar && run.length <= reachOf(tk, display, r) : r.repBounded;
    });
    if (ok) return true;
  }
  return false;
}

/** Is the set `ids` (distinct carriers; `vals` their sorts) legal: can its carriers be laid on some
 *  signature's ports, each carrier on one port that takes its sort and each port given between its least
 *  and most? Inputs past `extras` are no port's, so a set may hold carriers no port reads only where the
 *  production declares extras. Decided as a flow with bounds (each carrier one unit), so a long signature
 *  costs no search over orders. */
export function legalSet(p: Ports, ids: string[], vals: Sorted[]): boolean {
  if (new Set(ids).size !== ids.length) return false;
  return p.sigs.some((toks) => assignable(toks, vals, p.extras !== null));
}

/** A feasible flow S -> carrier [1,1] (or [0,1] with leftovers) -> port it fits [0,1] -> T [lo, hi],
 *  with T -> S unbounded: the standard reduction of lower bounds to a max flow from a super source. */
function assignable(toks: Tok[], vals: Sorted[], leftover: boolean): boolean {
  const nC = vals.length, nT = toks.length, S = nC + nT, T = S + 1, SS = T + 1, TT = SS + 1, N = TT + 1;
  const cap: number[][] = Array.from({ length: N }, () => Array(N).fill(0));
  const excess = Array(N).fill(0);
  const edge = (u: number, v: number, lo: number, hi: number) => { cap[u][v] += hi - lo; excess[v] += lo; excess[u] -= lo; };
  vals.forEach((x, i) => { edge(S, i, leftover ? 0 : 1, 1); toks.forEach((tk, j) => { if (one(tk, x)) edge(i, nC + j, 0, 1); }); });
  toks.forEach((tk, j) => edge(nC + j, T, tk[2], tk[3] === null ? nC : tk[3]));
  edge(T, S, 0, nC + 1);
  let need = 0;
  for (let v = 0; v < N - 2; v++) { if (excess[v] > 0) { cap[SS][v] += excess[v]; need += excess[v]; } else if (excess[v] < 0) cap[v][TT] += -excess[v]; }
  let flow = 0;
  for (;;) {
    const prev = Array(N).fill(-1); prev[SS] = SS;
    const q = [SS];
    while (q.length && prev[TT] < 0) { const u = q.shift()!; for (let v = 0; v < N; v++) if (prev[v] < 0 && cap[u][v] > 0) { prev[v] = u; q.push(v); } }
    if (prev[TT] < 0) break;
    let f = Infinity;
    for (let v = TT; v !== SS; v = prev[v]) f = Math.min(f, cap[prev[v]][v]);
    for (let v = TT; v !== SS; v = prev[v]) { cap[prev[v]][v] -= f; cap[v][prev[v]] += f; }
    flow += f;
  }
  return flow === need;
}

const falling = (n: number, k: number) => { let out = 1; for (let i = 0; i < k; i++) out *= n - i; return Math.max(out, 0); };
const choose = (n: number, k: number) => (k < 0 || k > n ? 0 : falling(n, k) / falling(k, k));

/** Set partitions of a list of numbers (cycle lengths), as lists of blocks. */
function* partitions(xs: number[]): Generator<number[][]> {
  if (!xs.length) { yield []; return; }
  const [first, ...rest] = xs;
  for (const part of partitions(rest)) {
    for (let i = 0; i < part.length; i++) yield [...part.slice(0, i), [first, ...part[i]], ...part.slice(i + 1)];
    yield [[first], ...part];
  }
}

/** How many legal ordered groups the production has with `sorts[s]` carriers of each sort on the
 *  display (bindings.count with no declared port symmetries, as grade 4 declares none). Refinements
 *  are not counted, as there. Throws on a mixed signature, two variadic ports or an optional port,
 *  which bindings.count refuses too. */
export function countOrdered(p: Ports, sorts: Record<string, number>, r: Reading): number {
  const words = new Map<string, number>();
  for (const toks of p.sigs) {
    if (mixedSigs({ ...p, sigs: [toks] }).length) throw new Error("a mixed signature has no stated reading (note 104 §1)");
    const v = toks.flatMap((tk, i) => (isList(tk) ? [i] : []));
    if (v.length > 1) throw new Error("a signature with two variadic ports is not counted");
    if (toks.some((tk, i) => !v.includes(i) && (tk[2] !== 1 || tk[3] !== 1))) throw new Error("a signature with an optional port is not counted");
    // the single-input ports, by sort: each sort's ports filled by the set partitions of its ports (a
    // block per carrier), under the reading's cap and repeaters (the identity's cycles are single ports)
    const bySort = new Map<string, number>();
    toks.forEach((tk, i) => { if (!v.includes(i)) bySort.set(tk[0], (bySort.get(tk[0]) ?? 0) + 1); });
    let ways = 1;
    for (const [s, k] of bySort) {
      let w = 0;
      for (const part of partitions(Array(k).fill(1))) {
        if (r.cap !== null && part.some((b) => b.length > r.cap!)) continue;
        if (r.repeaters !== null && part.filter((b) => b.length > 1).length > r.repeaters) continue;
        w += falling(sorts[s] ?? 0, part.length);
      }
      ways *= w;
    }
    const rs = v.length ? toks[v[0]][0] : undefined, nr = rs ? sorts[rs] ?? 0 : 0;
    const repeat = v.length ? (toks[v[0]][3] === null ? r.repStar : r.repBounded) : false;
    const top = !v.length ? 0 : toks[v[0]][3] !== null ? toks[v[0]][3]! : repeat ? (r.reach === "sort" ? nr : Object.values(sorts).reduce((a, b) => a + b, 0)) : nr;
    for (let k = v.length ? toks[v[0]][2] : 0; k <= top; k++) {
      const word = toks.flatMap((tk, i) => (i === v[0] ? Array(k).fill(tk[0]) : [tk[0]])).join(" ");
      const run = !v.length ? 1 : repeat ? nr ** k : falling(nr, k);
      words.set(word, Math.max(words.get(word) ?? 0, ways * run));
    }
  }
  return [...words.values()].reduce((a, b) => a + b, 0);
}

/** Does the reading put no bound on reuse: no cap, no limit on repeaters, and every run may repeat a
 *  carrier (grade 4's "H*" and "H_D")? Then a group's legality turns on its carriers' sorts alone, one
 *  position at a time, and the groups can be counted without a count by sort. */
export const freeReading = (r: Reading) => r.cap === null && r.repeaters === null && r.repStar && r.repBounded;

/** How many legal ordered groups the production has on a display whose carriers have the given sorts,
 *  under a free reading (freeReading), where a carrier may be in two sorts (Book I) and a signature may
 *  have two variadic ports. A group is a word over the carriers; it is legal when some signature parses
 *  it (parses), with a `*` run no longer than the reading's reach (the display's carriers of its sort, or
 *  every carrier: the bound countOrdered and bindings.count put on it). The words are counted exactly,
 *  each once however many parses it has, by the subset construction of the signatures' automaton run on
 *  classes of carriers that fit the same ports, so the cost is the number of reachable state sets times
 *  the length, never the number of groups. As countOrdered: refinements are read at each port (a
 *  carrier fits a port when it is in the port's sort with a listed refinement), inputs past `extras`
 *  are not counted, and the empty group is no pick. Throws on a mixed signature (no reading is stated)
 *  and on a reading that is not free (its caps need the carriers' identities, not their sorts). */
export function countFree(p: Ports, carriers: Sorted[], r: Reading): number {
  if (!freeReading(r)) throw new Error("countFree counts only under a reading with no caps and repeats everywhere");
  if (mixedSigs(p).length) throw new Error("a mixed signature has no stated reading (note 104 §1)");
  // NFA states: [signature, port, inputs taken at that port]; a state at port toks.length accepts
  const toks = p.sigs;
  const top = (tk: Tok) => (tk[3] !== null ? tk[3] : reachOf(tk, carriers, r));
  const key = (a: number, b: number, c: number) => `${a},${b},${c}`;
  const close = (states: Set<string>) => {
    const out = new Set(states), q = [...states];
    while (q.length) {
      const [a, b, c] = q.pop()!.split(",").map(Number);
      const tk = toks[a][b];
      if (tk && c >= tk[2]) { const k = key(a, b + 1, 0); if (!out.has(k)) { out.add(k); q.push(k); } }
    }
    return out;
  };
  const accepting = (set: Set<string>) => [...set].some((k) => { const [a, b] = k.split(",").map(Number); return b === toks[a].length; });
  // classes of carriers: those that fit the same ports move the automaton alike
  const fit = (x: Sorted) => toks.map((sig) => sig.map((tk) => (one(tk, x) ? "1" : "0")).join("")).join("|");
  const classes = new Map<string, { x: Sorted; n: number }>();
  for (const x of carriers) { const f = fit(x); const c = classes.get(f); if (c) c.n++; else classes.set(f, { x, n: 1 }); }
  const step = (set: Set<string>, x: Sorted) => {
    const next = new Set<string>();
    for (const k of set) {
      const [a, b, c] = k.split(",").map(Number);
      const tk = toks[a][b];
      if (tk && c + 1 <= top(tk) && one(tk, x)) next.add(key(a, b, c + 1));
    }
    return close(next);
  };
  const longest = Math.max(0, ...toks.map((sig) => sig.reduce((n, tk) => n + top(tk), 0)));
  let layer = new Map<string, { set: Set<string>; n: number }>();
  const start = close(new Set(toks.map((_, a) => key(a, 0, 0))));
  layer.set([...start].sort().join(";"), { set: start, n: 1 });
  let out = 0;
  for (let len = 1; len <= longest && layer.size; len++) {
    const next = new Map<string, { set: Set<string>; n: number }>();
    for (const { set, n } of layer.values()) for (const { x, n: m } of classes.values()) {
      const to = step(set, x);
      if (!to.size) continue;
      const k = [...to].sort().join(";");
      const e = next.get(k);
      if (e) e.n += n * m; else next.set(k, { set: to, n: n * m });
    }
    for (const { set, n } of next.values()) if (accepting(set)) out += n;
    layer = next;
  }
  return out;
}

/** How many legal sets the production has with `sorts[s]` carriers of each sort on the display: the
 *  distinct sort counts its signatures take, each the product of the ways to choose that many carriers
 *  of every sort. Refinements are not counted, as in countOrdered. */
export function countSet(p: Ports, sorts: Record<string, number>): number {
  const vectors = new Set<string>();
  for (const toks of p.sigs) {
    const go = (i: number, acc: Record<string, number>) => {
      if (i === toks.length) { vectors.add(JSON.stringify(Object.keys(acc).sort().map((s) => [s, acc[s]]))); return; }
      const tk = toks[i], n = sorts[tk[0]] ?? 0, top = tk[3] === null ? n : Math.min(tk[3], n);
      for (let k = tk[2]; k <= top; k++) go(i + 1, { ...acc, [tk[0]]: (acc[tk[0]] ?? 0) + k });
    };
    go(0, {});
  }
  let out = 0;
  for (const vec of vectors) out += (JSON.parse(vec) as [string, number][]).reduce((a, [s, k]) => a * choose(sorts[s] ?? 0, k), 1);
  return out;
}

/** How many legal groups the production has on a display whose carriers have the given sorts, where a
 *  carrier may be in two sorts (Book I), so the count by sort does not apply: every group is enumerated
 *  and tested (legalSet, legalOrdered), up to `limit` groups tried; undefined past it. */
export function countByEnumeration(p: Ports, carriers: Sorted[], ordered: Reading | undefined, limit = 200_000): number | undefined {
  const most = Math.max(0, ...p.sigs.map((toks) => toks.reduce((a, t) => a + (t[3] === null ? carriers.length : t[3]), 0)));
  const ids = carriers.map((_, i) => String(i));
  let tried = 0, n = 0;
  const go = (acc: number[], from: number): boolean => {
    if (acc.length) {
      if (++tried > limit) return false;
      const vals = acc.map((i) => carriers[i]), xs = acc.map((i) => ids[i]);
      if (ordered ? legalOrdered(p, xs, vals, ordered, carriers) : legalSet(p, xs, vals)) n++;
    }
    if (acc.length === most) return true;
    for (let i = ordered ? 0 : from; i < carriers.length; i++) if (!go([...acc, i], i + 1)) return false;
    return true;
  };
  return go([], 0) ? n : undefined;
}

/** An upper bound on the legal groups on a display whose carriers have the given sorts: per signature,
 *  the product over its ports of the ways to fill each from the carriers that fit it, ignoring that one
 *  carrier cannot fill two ports of a set. Cheap where the exact count must enumerate. */
export function boundGroups(p: Ports, carriers: Sorted[], ordered: Reading | undefined): number {
  let out = 0;
  for (const toks of p.sigs) {
    let ways = 1;
    for (const tk of toks) {
      const n = carriers.filter((x) => one(tk, x)).length, top = tk[3] === null ? n : tk[3];
      const rep = ordered && isList(tk) ? (tk[3] === null ? ordered.repStar : ordered.repBounded) : false;
      let w = 0;
      for (let k = tk[2]; k <= top; k++) w += tk[3] === 1 ? n : rep ? n ** k : ordered ? falling(n, k) : choose(n, k);
      ways *= w;
    }
    out += ways;
  }
  return out;
}

/** The key of a binding: the carriers in port order (ordered), or as a sorted set. */
export const bindingKey = (ids: string[], ordered: boolean) => `@${JSON.stringify(ordered ? ids : [...ids].sort())}`;
/** The carriers of a binding key, or undefined when the string is not one. */
export const bindingOf = (key: string): string[] | undefined => {
  if (!key.startsWith("@")) return undefined;
  try { const v = JSON.parse(key.slice(1)) as unknown; return Array.isArray(v) && v.every((x) => typeof x === "string") ? v : undefined; } catch { return undefined; }
};
