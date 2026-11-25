// G10: trace conformance (note 15 §7.16 rules 5, 8, 10, 11; brainstorm 08 §4).
//
// The interface is derived from the stored worked solutions, never the
// reverse. For an item and its bank problem's traces (one per admitted
// method), every admitted route the enumerator found must be some trace's
// steps in an order the trace allows, one commit per step: same production
// (the commit's unit), same result, and the commits it consumes are the
// commits matched to the step's step-inputs. A call step matches one commit
// in compact form or its expansion's steps in expanded form (rule 8). Trace
// decisions match the route's decision events (rule 10). Every trace must be
// matched by some route (rule 11). Givens and declared readings have no commit
// (rule 9). The step check of rule 2 is procedure/check.py's; G10 assumes it.

import type { Enumeration, RouteStep } from "./enumerate";
import { isDecisionEvent } from "./enumerate";
import type { BankProblem, Item, TraceStep } from "./types";

export type Flat = { id: string; rule: string; result: string; deps: Set<string>; decision: boolean; /** Givens the step reads (given:x, read:r:x), for carrier binding (note 15 §7.18 rule 7a). */ givens: string[] };

/** Every flattening of a trace: each call compact (one step) or expanded (its steps), recursively. */
export function flattenings(steps: TraceStep[], prefix = "", args: string[] = []): Flat[][] {
  const resolve = (ref: string): string | null => {
    const [kind, name] = [ref.slice(0, ref.indexOf(":")), ref.slice(ref.indexOf(":") + 1)];
    if (kind === "step") return prefix + name;
    if (kind === "arg") return args[Number(name)] ?? null;
    return null; // a given or a declared reading: no commit
  };
  let out: Flat[][] = [[]];
  for (const st of steps) {
    const resolved = st.inputs.map((r) => resolve(r) ?? r);
    const isGiven = (x: string) => x.startsWith("given:") || x.startsWith("read:");
    const deps = resolved.filter((x) => !isGiven(x));
    const givens = resolved.filter(isGiven).map((x) => (x.startsWith("read:") ? `given:${x.split(":").slice(2).join(":")}` : x));
    const compact: Flat = { id: prefix + st.id, rule: st.rule, result: String(st.result), deps: new Set(deps), decision: st.kind === "decision", givens };
    if (st.kind === "call" && st.expansion?.length) {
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
function matches(route: RouteStep[], flat: Flat[]): boolean {
  return matchRoute(route, flat) !== null;
}

/** The bijection itself: for each commit index, the trace step it realizes (null if none exists). */
export function matchRoute(route: RouteStep[], flat: Flat[]): Map<number, Flat> | null {
  // expanded calls leave an alias for the call step's id that points at the expansion's last step
  const alias = new Map(flat.filter((f) => f.rule === "@alias").map((f) => [f.id, f.result]));
  const real = flat.filter((f) => f.rule !== "@alias");
  const canon = (id: string): string => (alias.has(id) ? canon(alias.get(id)!) : id);
  const steps = real.filter((f) => !f.decision).map((f) => ({ ...f, deps: new Set([...f.deps].map(canon)) }));
  const decisions = real.filter((f) => f.decision).map((f) => f.rule).sort();
  const events = route.flatMap((c) => c.events.filter(isDecisionEvent)).sort();
  if (decisions.join("|") !== events.join("|")) return null;
  if (steps.length !== route.length) return null;
  const assign = new Map<number, string>();
  const used = new Set<string>();
  const go = (i: number): boolean => {
    if (i === route.length) return true;
    const c = route[i];
    for (const f of steps) {
      if (used.has(f.id) || f.rule !== c.rule || String(c.result) !== f.result) continue;
      // commits are in creation order, so every dep of c is already assigned
      const depIds = new Set(c.deps.map((d) => assign.get(d)!));
      const stepDeps = [...f.deps].filter((d) => steps.some((s) => s.id === d));
      if (depIds.size !== stepDeps.length || !stepDeps.every((d) => depIds.has(d))) continue;
      assign.set(i, f.id); used.add(f.id);
      if (go(i + 1)) return true;
      assign.delete(i); used.delete(f.id);
    }
    return false;
  };
  if (!go(0)) return null;
  return new Map([...assign].map(([i, id]) => [i, steps.find((x) => x.id === id)!]));
}

export function g10Conformance<S>(item: Item<S>, e: Enumeration, bank: Record<string, BankProblem>): { gate: string; item: string; pass: boolean; findings: string[] } {
  const f: string[] = [];
  const q = item.problem ? bank[item.problem] : undefined;
  if (!q) f.push(`no stored worked solution: the item names ${item.problem ? `bank problem ${item.problem}, which is not in the bank` : "no bank problem"} (note 15 §7.16 rule 1)`);
  else if (!q.traces?.length) f.push(`bank problem ${q.id} has no traces`);
  else if (!e.exhausted) f.push(`route set not certified (search stopped at depth ${e.depthCompleted} of ${e.budget}), so conformance cannot be shown (§7.15 item 12)`);
  else {
    const traces = q.traces.map((t) => ({ method: t.method, flats: flattenings(t.steps) }));
    const matched = new Set<string>();
    e.routes.forEach((r, i) => {
      if (!r.steps) { f.push(`route ${i} has no per-commit record`); return; }
      if (r.steps.some((s) => s.result === undefined)) { f.push(`route ${i}: a commit has no result (MoveSpec.result is required for G10)`); return; }
      const hit = traces.find((t) => t.flats.some((fl) => matches(r.steps!, fl)));
      if (hit) matched.add(hit.method);
      else f.push(`route ${i} (${r.moves.join("; ")}) matches no stored trace: a commit with no step, a step with no commit, a wrong result, or an untraced method (§7.16 rules 5, 11)`);
    });
    for (const t of traces) if (!matched.has(t.method)) f.push(`trace ${q.id}/${t.method} is matched by no admitted route: the interface does not pose this method (§7.16 rule 11)`);
  }
  return { gate: "G10 trace conformance", item: item.id, pass: f.length === 0, findings: f };
}
