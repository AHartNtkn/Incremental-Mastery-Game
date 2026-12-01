// The presentation gates of note 15 §7.18 (rules from the resolution of problem 38), subject-free.
//
//   G12 carrier binding     rule 7a, rule 13(1)-(2): every given the traces read has a visible,
//                           published carrier at the start; every commit's operands are visible
//                           carriers whose origins are exactly the trace step's inputs (binding
//                           identity, not just values); its product lands on a visible carrier
//                           holding the value the player supplied.
//   G13 display timing      rule 7c: everything visible, and everything previewed during a drag,
//                           comes from givens, committed products, floor or text; nothing shows a
//                           product before its commit; display and preview code never consult a
//                           checker or an oracle.
//   G14 guess-rate counts   rules 8-9, 11: at every commit context m distinct reachable responses,
//                           a accepted; 1 <= a, e = 1 - a/m > 0, m <= N and a <= floor(eps m) when
//                           declared; the record never overstates e; the whole item's guess rate
//                           under uniform complete play (accepted leaves / all leaves).
//   G15 gate columns        rule 4: E_v = U_j n_h C(h) recomputed from the routes equals the
//                           recorded columns and agrees with the published DAG.
//   G16 parameter support   rule 12: the item replays at every recorded parameter (or cell
//                           representative) with an exhausted search, a success, the same route
//                           unit sets as the canonical instance, and the G14 counts.

import { flattenings, matchRoute } from "./conformance";
import { enumerateRoutes, type Enumeration } from "./enumerate";
import type { GateResult } from "./gates";
import type { Catalog } from "./session";
import type { BankProblem, Carrier, Item, Move, MoveSpec, Translation } from "./types";

const ok = (gate: string, findings: string[], item?: string, data?: Record<string, unknown>): GateResult => ({ gate, item, pass: findings.length === 0, findings: [...new Set(findings)], data });

function rand(seed: number) {
  let a = seed >>> 0;
  return () => ((a = (a * 1664525 + 1013904223) >>> 0) / 4294967296);
}

/** G12: carriers bind the step's inputs and products (§7.18 rule 7a, rule 13 parts 1–2). */
export function g12Carriers<S>(cat: Catalog<S>, item: Item<S>, e: Enumeration, bank: Record<string, BankProblem>, tr: Translation | undefined): GateResult {
  const G = "G12 carrier binding";
  const f: string[] = [];
  if (!item.display) return ok(G, ["the item declares no display (Item.display), so no operand can be shown to be visible"], item.id);
  const published = new Set(tr?.conventions?.carriers ?? []);
  if (!published.size) f.push("no published carrier templates (translation conventions.carriers, §7.18 rule 6)");
  const q = item.problem ? bank[item.problem] : undefined;
  if (!q?.traces?.length) return ok(G, [...f, "no stored worked solution to bind against (G10 reports why)"], item.id);
  const flats = q.traces.flatMap((t) => flattenings(t.steps));
  const s0 = item.givens(0);
  const d0 = item.display(s0);
  const usedGivens = new Set(flats.flatMap((fl) => fl.flatMap((x) => x.givens)));
  for (const g of usedGivens) {
    const c = d0.find((x) => x.origin === g);
    if (!c) f.push(`${g} has no visible carrier at the start: a given only in the text is a statement-with-fields input (§7.18 rule 13(1))`);
    else if (!published.has(c.template)) f.push(`${g} is shown as ${c.template}, which is not a published carrier template`);
  }
  for (const [ri, r] of e.routes.entries()) {
    if (!r.moveList || !r.steps) { f.push(`route ${ri} has no replayable moves`); continue; }
    // the trace step each commit realizes, givens included; failing that, by rule, result and
    // consumption alone, so a commit on the wrong givens is still reported here as a binding failure
    const blind = r.steps.map((x) => ({ ...x, givens: undefined }));
    const match = flats.map((fl) => matchRoute(r.steps!, fl)).find((x) => x) ?? flats.map((fl) => matchRoute(blind, fl)).find((x) => x);
    if (!match) continue; // G10 fails this route
    let s = s0;
    const owner = new Map<string, number>();
    for (const [i, m] of r.moveList.entries()) {
      const sp = cat.spec(m.kind);
      const disp = item.display(s);
      const step = match.get(i)!;
      const where = `route ${ri} commit ${i} (${sp.kind})`;
      if (!sp.operands) f.push(`${sp.kind}: declares no operands (MoveSpec.operands)`);
      else {
        const ids = sp.operands(s, m);
        const cs = ids.map((id) => disp.find((x) => x.id === id));
        if (cs.some((c) => !c)) f.push(`${where}: an operand is not visible`);
        const vis = cs.filter((c): c is Carrier => !!c);
        for (const c of vis) {
          if (c.origin === "prompt" || c.origin === "goal") f.push(`${where}: acts on text (${c.id}), not on a carrier of its input`);
          else if (!published.has(c.template)) f.push(`${where}: operand ${c.id} has unpublished template ${c.template}`);
        }
        const gotGivens = [...new Set(vis.map((c) => c.origin).filter((o) => o.startsWith("given:")))].sort();
        const gotCommits = [...new Set(vis.map((c) => c.origin).filter((o) => o.startsWith("product:")).map((o) => owner.get(o.slice(8))))].sort();
        const wantGivens = [...new Set(step.givens)].sort();
        const wantCommits = [...new Set(r.steps[i].deps)].sort();
        if (gotGivens.join("|") !== wantGivens.join("|") || gotCommits.join("|") !== wantCommits.join("|"))
          f.push(`${where}: operands carry ${[...gotGivens, ...gotCommits.map((x) => `commit ${x}`)].join(", ") || "nothing"}, the step's inputs are ${[...wantGivens, ...wantCommits.map((x) => `commit ${x}`)].join(", ") || "none"} (binding identity, §7.18 rules 3, 7a)`);
      }
      const after = sp.apply(s, m).state;
      const prods = sp.products(s, after, m);
      prods.forEach((p) => { if (!owner.has(p)) owner.set(p, i); });
      if (!sp.productCarrier) f.push(`${sp.kind}: declares no product carrier (MoveSpec.productCarrier)`);
      else {
        const pid = sp.productCarrier(s, after, m);
        const pc = item.display(after).find((x) => x.id === pid);
        if (!pc) f.push(`${where}: the product is not visible after the commit (§7.18 rule 13(2))`);
        else {
          if (!pc.origin.startsWith("product:") || !prods.includes(pc.origin.slice(8))) f.push(`${where}: the product carrier ${pid} does not show this commit's product`);
          if (String(pc.value) !== String(r.steps[i].result)) f.push(`${where}: the product carrier shows ${pc.value}, the player supplied ${r.steps[i].result}`);
        }
      }
      s = after;
    }
  }
  return ok(G, f, item.id);
}

const CHECKER_CALL = /\boracle\b|\.verdict\s*\(|\bgrade\s*\(|\bscriptFor\b|\bscript\b/;

/** Results of the sound moves not yet made in s: what must not be visible yet. */
function pendingResults<S>(cat: Catalog<S>, item: Item<S>, s: S): Set<string> {
  const out = new Set<string>();
  for (const sp of cat.visible(item.palette)) {
    if (cat.base.some((b) => b.unit === sp.unit) || !sp.result) continue;
    for (const m of sp.offers(s)) if (sp.verdict(s, m).ok) out.add(String(sp.result(s, sp.apply(s, m).state, m)));
  }
  return out;
}

/** G13: nothing is shown before it is committed (§7.18 rule 7c). */
export function g13DisplayTiming<S>(cat: Catalog<S>, item: Item<S>, e: Enumeration, walks = 10, offerCap = 200): GateResult {
  const G = "G13 display timing";
  const f: string[] = [];
  if (!item.display) return ok(G, ["the item declares no display (Item.display)"], item.id);
  if (CHECKER_CALL.test(String(item.display))) f.push("the display code consults a checker, script or oracle");
  for (const sp of cat.visible(item.palette)) if (sp.preview && CHECKER_CALL.test(String(sp.preview))) f.push(`${sp.kind}: the preview code consults a checker, script or oracle`);
  const s0 = item.givens(0);
  const givenVals = (s: S) => new Set(item.display!(s).filter((c) => c.origin.startsWith("given:")).map((c) => String(c.value)));
  const inspect = (s: S, committed: Set<string>, where: string) => {
    const pending = pendingResults(cat, item, s);
    const gv = givenVals(s);
    for (const c of item.display!(s)) {
      if (c.origin.startsWith("product:") && !committed.has(c.origin.slice(8))) f.push(`${where}: ${c.id} shows product ${c.origin.slice(8)} before it is committed`);
      else if (!/^(given:|product:|floor:|goal$|prompt$)/.test(c.origin)) f.push(`${where}: ${c.id} has undeclared origin ${c.origin}`);
      if (/^(floor:|goal$|prompt$)/.test(c.origin) && c.value !== undefined && pending.has(String(c.value)) && !gv.has(String(c.value)))
        f.push(`${where}: ${c.id} (${c.origin}) shows ${c.value}, the result of a step not yet made`);
    }
    for (const sp of cat.visible(item.palette)) {
      if (!sp.preview) continue;
      const own = !cat.base.some((b) => b.unit === sp.unit);
      for (const m of sp.offers(s).slice(0, offerCap)) {
        const after = sp.apply(s, m).state;
        const res = sp.result ? String(sp.result(s, after, m)) : undefined;
        for (const c of sp.preview(s, m)) {
          if (c.origin.startsWith("product:") && !committed.has(c.origin.slice(8))) f.push(`${where}: previewing ${sp.kind} shows its product before the commit (§7.18 rule 7c)`);
          else if (own && res !== undefined && !c.origin.startsWith("given:") && !c.origin.startsWith("product:") && String(c.value) === res && !gv.has(res))
            f.push(`${where}: previewing ${sp.kind} shows its result ${res} before the commit`);
        }
      }
    }
  };
  const run = (moves: Move[], label: string) => {
    let s = s0;
    const committed = new Set<string>();
    inspect(s, committed, `${label} start`);
    for (const [i, m] of moves.entries()) {
      const sp = cat.spec(m.kind);
      const after = sp.apply(s, m).state;
      sp.products(s, after, m).forEach((p) => committed.add(p));
      s = after;
      inspect(s, committed, `${label} after ${i + 1}`);
    }
  };
  e.routes.forEach((r, i) => r.moveList && run(r.moveList, `route ${i}`));
  for (let w = 0; w < walks; w++) {
    const r = rand(w + 7);
    let s = s0;
    const moves: Move[] = [];
    for (let k = 0; k < Math.min(item.budget, 8); k++) {
      const offers = cat.visible(item.palette).flatMap((sp) => sp.offers(s));
      if (!offers.length) break;
      const m = offers[Math.floor(r() * offers.length)];
      moves.push(m);
      s = cat.spec(m.kind).apply(s, m).state;
    }
    run(moves, `walk ${w}`);
  }
  return ok(G, f, item.id);
}

/** Per-context counts at one commit: distinct reachable responses m, accepted a (default laws, §7.18 rules 6, 9). */
export function contextCounts<S>(sp: MoveSpec<S>, s: S, m: Move): { m: number; a: number } {
  if (sp.counts) return sp.counts(s, m); // a declared language too large to list (a field)
  const ops = sp.operands ? sp.operands(s, m).join("|") : undefined;
  const alts = sp.offers(s).filter((x) => ops === undefined || sp.operands!(s, x).join("|") === ops);
  const resp = new Map<string, boolean>();
  for (const x of alts) {
    const after = sp.apply(s, x).state;
    const key = sp.result ? String(sp.result(s, after, x)) : sp.key(s, x);
    resp.set(key, (resp.get(key) ?? false) || sp.verdict(s, x).ok);
  }
  return { m: resp.size, a: [...resp.values()].filter(Boolean).length };
}

/** Whole-item guess rate under uniform complete play: accepted leaves / all leaves of the capped play
 *  tree, an optional stop at every node encoded as a move to a leaf (§7.18 rule 11). Each offer counts
 *  as the number of distinct responses it stands for (MoveSpec.weight). Where the item gives a state
 *  key, equal subtrees are counted once, so the count is exact on trees too large to walk; nodeLimit
 *  then bounds the distinct (state, depth) pairs visited. */
export function itemGuessRate<S>(cat: Catalog<S>, item: Item<S>, nodeLimit = 2_000_000): { g: number; leaves: number; accepted: number } | null {
  const specs = cat.visible(item.palette);
  let nodes = 0;
  const memo = new Map<string, [bigint, bigint]>();
  const go = (s: S, depth: number): [bigint, bigint] | null => {
    const key = item.stateKey ? `${depth}\u0000${item.stateKey(s)}` : undefined;
    if (key !== undefined && memo.has(key)) return memo.get(key)!;
    if (++nodes > nodeLimit) return null;
    let leaves = 1n, accepted = item.grade(s).ok ? 1n : 0n; // stop here
    if (depth < item.budget) for (const sp of specs) for (const m of sp.offers(s)) {
      const sub = go(sp.apply(s, m).state, depth + 1);
      if (!sub) return null;
      const w = BigInt(sp.weight?.(s, m) ?? 1);
      leaves += w * sub[0]; accepted += w * sub[1];
    }
    if (key !== undefined) memo.set(key, [leaves, accepted]);
    return [leaves, accepted];
  };
  const r = go(item.givens(0), 0);
  if (!r) return null;
  const [leaves, accepted] = r;
  const SCALE = 10n ** 18n;
  return { g: Number((accepted * SCALE) / leaves) / 1e18, leaves: Number(leaves), accepted: Number(accepted) };
}

/** G14: per-commit evidence and the item's guess rate (§7.18 rules 8, 9, 11). */
export function g14Counts<S>(cat: Catalog<S>, item: Item<S>, e: Enumeration, tr: Translation | undefined, nodeLimit = 2_000_000): GateResult {
  const G = "G14 guess-rate counts";
  const f: string[] = [];
  const b = tr?.conventions?.bounds ?? {};
  const minE: Record<string, number> = {};
  const s0 = item.givens(0);
  for (const [ri, r] of e.routes.entries()) {
    if (!r.moveList) { f.push(`route ${ri} has no replayable moves`); continue; }
    let s = s0;
    for (const [i, mv] of r.moveList.entries()) {
      const sp = cat.spec(mv.kind);
      const { m, a } = contextCounts(sp, s, mv);
      const where = `route ${ri} commit ${i} (${sp.kind})`;
      const ev = m ? 1 - a / m : 0;
      if (a < 1) f.push(`${where}: no accepted response is reachable`);
      if (ev <= 0) f.push(`${where}: e = 1 - ${a}/${m} = ${ev.toFixed(3)}: the commit cannot separate a performer from a guess (an offer that leaves only correct targets is a guard, §7.18 rules 7c, 8)`);
      if (b.N !== undefined && m > b.N) f.push(`${where}: ${m} reachable responses, over N = ${b.N}`);
      if (b.epsilon !== undefined && a > Math.floor(b.epsilon * m)) f.push(`${where}: ${a} of ${m} accepted, over floor(eps m) with eps = ${b.epsilon} (§7.18 rule 9)`);
      minE[sp.unit] = Math.min(minE[sp.unit] ?? 1, ev);
      s = sp.apply(s, mv).state;
    }
  }
  for (const [u, ev] of Object.entries(minE)) {
    const rec = tr?.types[u]?.min_evidence;
    if (rec !== undefined && rec > ev + 1e-9) f.push(`${u}: the record claims e >= ${rec}, the interface gives ${ev.toFixed(3)}`);
  }
  const gr = itemGuessRate(cat, item, nodeLimit);
  if (!gr) f.push(`the item's guess rate was not computed within ${nodeLimit} play-tree nodes: report it with a proved bound, not a cutoff (§7.18 rule 11)`);
  else if (b.item_g !== undefined && gr.g > b.item_g) f.push(`item guess rate ${gr.g.toPrecision(3)} is over the declared bound ${b.item_g}`);
  return ok(G, f, item.id, { minEvidence: minE, itemGuessRate: gr });
}

/** G15: gate columns E_v recomputed from the routes (§7.18 rule 4) against the record and the DAG.
 *  dagEdges are the published cover arcs [u, v]. */
export function g15Columns<S>(cat: Catalog<S>, items: Item<S>[], enums: Map<string, Enumeration>, tr: Translation | undefined, dagEdges: [string, string][] | undefined): GateResult {
  const G = "G15 gate columns";
  const f: string[] = [];
  const baseUnits = new Set(cat.base.map((x) => x.unit));
  const nodeOf = (u: string) => (baseUnits.has(u) ? undefined : cat.modules.get(u)?.node);
  const cols: Record<string, string[]> = {};
  const byNode = new Map<string, Item<S>[]>();
  for (const it of items.filter((x) => x.kind === "gate")) byNode.set(it.node, [...(byNode.get(it.node) ?? []), it]);
  for (const [v, its] of byNode) {
    const E = new Set<string>();
    for (const it of its) {
      const e = enums.get(it.id);
      if (!e || !e.exhausted) { f.push(`${v}: gate item ${it.id} has no certified route set, so its column is not defined`); continue; }
      if (!e.routes.length) { f.push(`${v}: gate item ${it.id} has no success`); continue; }
      const sets = e.routes.map((r) => new Set(r.units.map(nodeOf).filter((n): n is string => !!n && n !== v)));
      for (const n of sets[0]) if (sets.every((x) => x.has(n))) E.add(n);
    }
    cols[v] = [...E].sort();
  }
  if (!tr?.columns) f.push("the translation record has no gate columns (§7.18 rules 4, 14)");
  else {
    for (const v of new Set([...Object.keys(cols), ...Object.keys(tr.columns)])) {
      const a = (cols[v] ?? []).join(","), r = [...(tr.columns[v] ?? [])].sort().join(",");
      if (a !== r) f.push(`${v}: recorded column {${r}}, the routes give {${a}}`);
    }
  }
  if (dagEdges) {
    const anc = (v: string) => { const out = new Set<string>(); let fr = [v]; while (fr.length) { const nx: string[] = []; for (const x of fr) for (const [u, w] of dagEdges) if (w === x && !out.has(u)) { out.add(u); nx.push(u); } fr = nx; } return out; };
    for (const [v, E] of Object.entries(cols)) for (const u of E) if (!anc(v).has(u)) f.push(`${u} is executed on every route of ${v}'s gate but is not an ancestor of ${v} in the DAG`);
    for (const [u, v] of dagEdges) if (cols[v] && !cols[v].includes(u)) f.push(`the DAG has ${u} → ${v}, but ${u} is not on every admitted route of ${v}'s gate`);
  }
  return ok(G, f, undefined, { columns: cols });
}

/** G16: the item over its recorded parameter support (§7.18 rule 12). */
export function g16Support<S>(cat: Catalog<S>, item: Item<S>, tr: Translation | undefined, opts: { stateLimit?: number; nodeLimit?: number } = {}): GateResult {
  const G = "G16 parameter support";
  const f: string[] = [];
  if (!item.family) return ok(G, ["the item names no family (Item.family)"], item.id);
  const sup = tr?.families?.[item.family]?.support;
  const thetas = sup?.thetas ?? sup?.cells?.map((c) => c.representative);
  if (!thetas?.length) return ok(G, [`family ${item.family}: no recorded parameters or cell representatives to replay`], item.id);
  if (!item.atTheta && !item.givensAt) return ok(G, ["the item cannot be instantiated at a parameter (Item.atTheta, Item.givensAt)"], item.id);
  const sig = (e: Enumeration) => [...new Set(e.routes.map((r) => [...new Set(r.units)].sort().join(" ")))].sort().join(" | ");
  const canon = enumerateRoutes(cat, item, { stateLimit: opts.stateLimit });
  for (const th of thetas) {
    // the stored instance at θ, posed whole (its own budget and grade); a θ at which the family's draw
    // has no instance has nothing to replay
    const at: Item<S> | undefined = item.atTheta ? item.atTheta(th) : { ...item, givens: () => item.givensAt!(th) };
    if (!at) continue;
    const label = JSON.stringify(th);
    let e: Enumeration;
    try { e = enumerateRoutes(cat, at, { stateLimit: opts.stateLimit }); } catch (x) { f.push(`θ=${label}: ${(x as Error).message}`); continue; }
    if (!e.exhausted) { f.push(`θ=${label}: route search not exhausted, an outstanding obligation`); continue; }
    if (!e.routes.length) { f.push(`θ=${label}: no success`); continue; }
    if (sig(e) !== sig(canon)) f.push(`θ=${label}: route unit sets {${sig(e)}} differ from the canonical instance {${sig(canon)}}`);
    const c = g14Counts(cat, at, e, tr, opts.nodeLimit);
    if (!c.pass) f.push(...c.findings.map((x) => `θ=${label}: ${x}`));
  }
  return ok(G, f, item.id);
}

/** Every presentation gate for a subject's items, in one call (any subject's gate runner uses this). */
export function presentationGates<S>(cat: Catalog<S>, items: Item<S>[], enums: Map<string, Enumeration>, bank: Record<string, BankProblem>, tr: Translation | undefined, dagEdges: [string, string][] | undefined, opts: { stateLimit?: number; nodeLimit?: number } = {}): GateResult[] {
  const out: GateResult[] = [];
  for (const it of items) {
    const e = enums.get(it.id);
    if (!e) { out.push(ok("G12–G16 presentation", ["no route enumeration for this item"], it.id)); continue; }
    out.push(g12Carriers(cat, it, e, bank, tr), g13DisplayTiming(cat, it, e), g14Counts(cat, it, e, tr, opts.nodeLimit), g16Support(cat, it, tr, opts));
  }
  out.push(g15Columns(cat, items, enums, tr, dagEdges));
  return out;
}
