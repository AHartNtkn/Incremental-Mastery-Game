// G10: solvability (P §7.16 rules 5, 8, 10; decision 2026-12-01 "Items are playgrounds, not replays of
// one stored method", rule 7; brainstorm 08 §4).
//
// The interface is derived from the stored worked solutions, never the reverse, and it accepts every other
// valid route as well. So G10 asks only that each stored method is posed: some route the enumerator found
// is that trace's steps in an order the trace allows, one commit per step: same production (the commit's
// unit), same result, and the commits it consumes are the commits matched to the step's step-inputs. A call
// step matches one commit in compact form or its expansion's steps in expanded form (rule 8). Trace
// decisions match the route's decision events (rule 10); a decision no step reads (a choice of method)
// may go uncommitted, since the derivation is the same without it. Givens and declared readings have no commit (rule
// 9). A route that matches no trace is another valid derivation (the end state judged it), reported in the
// gate's data, never a failure. The step check of rule 2 is procedure/check.py's; G10 assumes it.

import type { Enumeration, RouteStep } from "./enumerate";
import { isDecisionEvent } from "./enumerate";
import type { BankProblem, Item, TraceStep } from "./types";

export type Flat = { id: string; rule: string; result: string; deps: Set<string>; decision: boolean; /** Givens the step reads (given:x, read:r:x), for carrier binding (note 15 §7.18 rule 7a). */ givens: string[];
  /** A supposition (note 51): its commit is bound to the carriers of its supposed fact's terms, which the trace
   *  does not name (Book I's TRANSLATE.md §1), so its givens and the commits it picks are not its inputs; it
   *  consumes the commits it carries into its argument (`deps`), and may pick more. */
  terms?: true };

/** A stored result as G10 compares it: a string or number as itself, any other value (a list, a pair,
 *  a truth value) as its JSON, which is how a commit reports it (MoveSpec.result). */
export const resultKey = (v: unknown): string => (typeof v === "string" || typeof v === "number" ? String(v) : JSON.stringify(v));

/** Every flattening of a trace: each call compact (one step) or expanded (its steps), recursively. A
 *  supposition is its commit, then its argument's steps (always expanded: they are commits of their own),
 *  where `arg:0` and the supposition's figure (`fig:`) are the supposition's commit and `arg:k` what it carries in;
 *  a later step that reads the supposition reads that commit, its product once the argument is done. */
export function flattenings(steps: TraceStep[], prefix = "", args: string[] = [], fig: string | null = null): Flat[][] {
  const resolve = (ref: string): string | null => {
    const [kind, name] = [ref.slice(0, ref.indexOf(":")), ref.slice(ref.indexOf(":") + 1)];
    if (kind === "step") return prefix + name.split("#")[0]; // a component of a step's result consumes that step
    if (kind === "arg") return args[Number(name.split("#")[0])] ?? null;
    if (kind === "fig") return fig;
    return null; // a given or a declared reading: no commit
  };
  let out: Flat[][] = [[]];
  for (const st of steps) {
    const resolved = st.inputs.map((r) => resolve(r) ?? r);
    const isGiven = (x: string) => x.startsWith("given:") || x.startsWith("read:");
    const deps = resolved.filter((x) => !isGiven(x));
    const givens = resolved.filter(isGiven).map((x) => (x.startsWith("read:") ? `given:${x.split(":").slice(2).join(":")}` : x));
    const compact: Flat = { id: prefix + st.id, rule: st.rule, result: resultKey(st.result), deps: new Set(deps), decision: st.kind === "decision", givens };
    if (st.kind === "suppose" && st.expansion?.length) {
      // the commit makes the fact supposed (the trace's result, its negation, is that product once closed)
      const open: Flat = { ...compact, result: resultKey(st.supposed), terms: true };
      const inner = flattenings(st.expansion, `${prefix}${st.id}/`, [open.id, ...resolved], open.id);
      out = out.flatMap((o) => inner.map((fl) => [...o, open, ...fl]));
    } else if (st.kind === "call" && st.expansion?.length) {
      const inner = flattenings(st.expansion, `${prefix}${st.id}/`, st.inputs.map((r) => resolve(r) ?? r));
      const lastId = `${prefix}${st.id}/${st.expansion[st.expansion.length - 1].id}`;
      // later steps that consume the call's result consume the expansion's last step in expanded form
      const alts: Flat[][] = [[compact], ...inner.map((fl) => [...fl, { id: compact.id, rule: "@alias", result: lastId, deps: new Set<string>(), decision: false, givens: [] }])];
      out = out.flatMap((o) => alts.map((a) => [...o, ...a]));
    } else out = out.map((o) => [...o, compact]);
  }
  return out;
}

/** Does this route realize this flattening? Backtracking bijection over commits. */
function matches(route: RouteStep[], flat: Flat[], opts: { freeChoices?: boolean } = {}): boolean {
  return matchRoute(route, flat, opts) !== null;
}

/** The bijection itself: for each commit index, the trace step it realizes (null if none exists).
 *  A trace decision is realized either as a commit of its rule with its result (§7.16 rule 4: "a
 *  decision on the trace is posed as a commit"; compiled items, note 56 §4) or as a decision event of
 *  a menu commit (rule 10). Every other step is exactly one commit. */
export function matchRoute(route: RouteStep[], flat: Flat[], opts: { freeChoices?: boolean } = {}): Map<number, Flat> | null {
  // expanded calls leave an alias for the call step's id that points at the expansion's last step
  const alias = new Map(flat.filter((f) => f.rule === "@alias").map((f) => [f.id, f.result]));
  const real = flat.filter((f) => f.rule !== "@alias");
  const canon = (id: string): string => (alias.has(id) ? canon(alias.get(id)!) : id);
  const steps = real.map((f) => ({ ...f, deps: new Set([...f.deps].map(canon)) }));
  const ids = new Set(steps.map((s) => s.id));
  const isDecision = new Map(steps.map((s) => [s.id, s.decision]));
  const events = route.flatMap((c) => c.events.filter(isDecisionEvent)).sort();
  // with freeChoices, a decision no step reads (a choice of method) may go uncommitted: the derivation is the
  // same without it, and the player's choice shows in the components they use
  const read = new Set(steps.flatMap((f) => [...f.deps]));
  const free = (f: Flat) => !!opts.freeChoices && f.decision && !read.has(f.id);
  const ops = steps.filter((f) => !f.decision).length;
  if (route.length < ops || route.length > steps.length) return null;
  const assign = new Map<number, string>();
  const used = new Set<string>();
  const go = (i: number): boolean => {
    if (i === route.length) {
      // every non-decision step has its commit; the decisions without one are the menu events
      if (steps.some((f) => !f.decision && !used.has(f.id))) return false;
      const left = steps.filter((f) => f.decision && !used.has(f.id) && !free(f)).map((f) => f.rule).sort();
      if (left.join("|") !== events.join("|")) return false;
      // a step that consumes a decision posed as a commit consumes that commit
      // (a decision committed after a step that consumed it was not posed before that step)
      const at = new Map([...assign].map(([j, id]) => [id, j]));
      for (const [j, id] of assign) for (const d of steps.find((s) => s.id === id)!.deps) if (at.has(d) && at.get(d)! > j) return false;
      return true;
    }
    const c = route[i];
    for (const f of steps) {
      if (used.has(f.id) || f.rule !== c.rule || String(c.result) !== f.result) continue;
      // a commit that names the givens it acts on realizes only a step that reads those givens
      // (§7.16 rule 5: the route takes the trace's steps; §7.18 rule 7a: binding identity); a supposition is
      // bound to its fact's terms, not its inputs (Flat.terms)
      if (c.givens && !f.terms && c.givens.join("|") !== [...new Set(f.givens)].sort().join("|")) continue;
      // commits are in creation order, so every dep of c is already assigned
      const depIds = new Set(c.deps.map((d) => assign.get(d)!));
      // the step's consumed commits: its step inputs, less decisions not (yet) posed as commits
      const stepDeps = [...f.deps].filter((d) => ids.has(d) && (!isDecision.get(d) || used.has(d)));
      if (!stepDeps.every((d) => depIds.has(d)) || (!f.terms && depIds.size !== stepDeps.length)) continue;
      assign.set(i, f.id); used.add(f.id);
      if (go(i + 1)) return true;
      assign.delete(i); used.delete(f.id);
    }
    return false;
  };
  if (!go(0)) return null;
  return new Map([...assign].map(([i, id]) => [i, steps.find((x) => x.id === id)!]));
}

export function g10Conformance<S>(item: Item<S>, e: Enumeration, bank: Record<string, BankProblem>): { gate: string; item: string; pass: boolean; findings: string[]; data?: { unstored: number } } {
  const f: string[] = [];
  let unstored = 0;
  const q = item.problem ? bank[item.problem] : undefined;
  if (!q) f.push(`no stored worked solution: the item names ${item.problem ? `bank problem ${item.problem}, which is not in the bank` : "no bank problem"} (note 15 §7.16 rule 1)`);
  else if (!q.traces?.length) f.push(`bank problem ${q.id} has no traces`);
  else {
    const traces = q.traces.map((t) => ({ method: t.method, flats: flattenings(t.steps) }));
    const matched = new Set<string>();
    e.routes.forEach((r, i) => {
      if (!r.steps) { f.push(`route ${i} has no per-commit record`); return; }
      if (r.steps.some((s) => s.result === undefined)) { f.push(`route ${i}: a commit has no result (MoveSpec.result is required for G10)`); return; }
      // a route realizes every trace whose steps it matches (two methods can share a step set)
      const hits = traces.filter((t) => t.flats.some((fl) => matches(r.steps!, fl, { freeChoices: true })));
      for (const h of hits) matched.add(h.method);
      if (!hits.length) unstored++;
    });
    // a bounded search that stopped early may not reach a long method; G4 replays every method's script
    if (e.exhausted) for (const t of traces) if (!matched.has(t.method)) f.push(`trace ${q.id}/${t.method} is matched by no admitted route: the interface does not pose this method`);
  }
  return { gate: "G10 solvability", item: item.id, pass: f.length === 0, findings: f, data: { unstored } };
}
