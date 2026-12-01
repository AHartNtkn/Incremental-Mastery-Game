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
//   G14 guess rate          the chance that random input solves the item (Anthony, 2026-12-01: "how
//                           likely is randomized input actually going to solve the problem? And if it
//                           has a very high likelihood, that is an issue"). An attempt passes on any
//                           valid derivation (decision 2026-12-01 "Items are playgrounds, not replays
//                           of one stored method", rule 8), so random play passes with at most the sum,
//                           over the derivations the route search finds, of each one's product of a/m,
//                           where each commit offers m distinct responses of which a are right. The
//                           search keys reorderings of one derivation as one route. With no search, the
//                           script alone. A commit where every response is right, or an item above the
//                           bound, fails: the drag must be redesigned (never switched to typed input).
//   (G15 gate columns was withdrawn 2026-12-01 with §7.18 rule 4.)
//   G16 parameter support   rule 12: the item replays at every instance of the posed pool with a
//                           success found by the bounded route search.

import { flattenings, matchRoute } from "./conformance";
import { enumerateRoutes, type Enumeration } from "./enumerate";
import { scriptOf } from "./annotate";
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

/** Provisional bound on an item's guess rate (a stopgap: no source fixes the number yet; revisit when
 * the pass rule's tolerance for lucky passes is derived). */
export const MAX_GUESS = 0.05;

/** G14: a bound on the chance that uniform random responses reach a passing end state (see the header). */
export function g14GuessRate<S>(cat: Catalog<S>, item: Item<S>, maxGuess = MAX_GUESS, e?: Enumeration): GateResult {
  const G = "G14 guess rate";
  const f: string[] = [];
  const script = scriptOf(item, 0);
  if (!script.length) return ok(G, ["the item has no script to replay"], item.id);
  const derivations = e?.routes.length && e.routes.every((r) => r.moveList) ? e.routes.map((r) => r.moveList!) : [script.map((st) => st.move)];
  let g = 0;
  for (const moves of derivations) {
    let s = item.givens(0), p = 1;
    for (const [i, mv] of moves.entries()) {
      const sp = cat.spec(mv.kind);
      const { m, a } = contextCounts(sp, s, mv);
      if (m > 0 && a >= m) f.push(`step ${i} (${mv.kind}): all ${m} responses are right, so it tests nothing`);
      if (m > 0) p *= a / m;
      s = sp.apply(s, mv).state;
    }
    g += p;
  }
  g = Math.min(1, g);
  if (g > maxGuess) f.push(`random input reaches a passing end state with probability up to ${g.toPrecision(3)}, above ${maxGuess}: redesign the drag so a guess rarely succeeds`);
  return ok(G, f, item.id, { guess: g, derivations: derivations.length });
}

/** G16: the item over its posed pool (§7.18 rule 12): a success at every recorded parameter, found by
 * the bounded route search (§7.15 item 12). A search that stops before finding one is reported. */
export function g16Support<S>(cat: Catalog<S>, item: Item<S>, tr: Translation | undefined, opts: { stateLimit?: number } = {}): GateResult {
  const G = "G16 parameter support";
  const f: string[] = [];
  if (!item.family) return ok(G, ["the item names no family (Item.family)"], item.id);
  const sup = tr?.families?.[item.family]?.support;
  const thetas = sup?.thetas ?? sup?.cells?.map((c) => c.representative);
  if (!thetas?.length) return ok(G, [`family ${item.family}: no recorded parameters to replay`], item.id);
  if (!item.atTheta && !item.givensAt) return ok(G, ["the item cannot be instantiated at a parameter (Item.atTheta, Item.givensAt)"], item.id);
  for (const th of thetas) {
    const at: Item<S> | undefined = item.atTheta ? item.atTheta(th) : { ...item, givens: () => item.givensAt!(th) };
    if (!at) continue;
    const label = JSON.stringify(th);
    let e: Enumeration;
    try { e = enumerateRoutes(cat, at, { stateLimit: opts.stateLimit ?? 20_000 }); } catch (x) { f.push(`θ=${label}: ${(x as Error).message}`); continue; }
    if (!e.routes.length) f.push(`θ=${label}: no success ${e.exhausted ? "" : `within ${e.states} states`}`.trim());
  }
  return ok(G, f, item.id);
}

/** Every presentation gate for a subject's items, in one call (any subject's gate runner uses this). */
export function presentationGates<S>(cat: Catalog<S>, items: Item<S>[], enums: Map<string, Enumeration>, bank: Record<string, BankProblem>, tr: Translation | undefined, opts: { stateLimit?: number } = {}): GateResult[] {
  const out: GateResult[] = [];
  for (const it of items) {
    const e = enums.get(it.id);
    if (!e) { out.push(ok("G12–G16 presentation", ["no route enumeration for this item"], it.id)); continue; }
    out.push(g12Carriers(cat, it, e, bank, tr), g13DisplayTiming(cat, it, e), g14GuessRate(cat, it, MAX_GUESS, e), g16Support(cat, it, tr, opts));
  }
  return out;
}
