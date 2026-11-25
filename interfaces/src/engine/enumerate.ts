// Route enumeration through the real interface code (brainstorm 08 §3, G6–G7).
//
// Breadth-first over sets of committed moves, keyed by the moves' label-free
// canonical keys, so reorderings of the same moves are one node. Only sound
// commits are expanded: an unsound commit taints what follows and is never on
// an irredundant successful route. A success is kept only if no smaller
// success is a subset of it, so every kept route is irredundant. Search stops
// at the item's move cap. If the state limit is hit first, the result says
// so: a cutoff is never read as "no other route".

import type { Catalog } from "./session";
import type { Item, Move, MoveSpec } from "./types";

export type Route = { units: string[]; moves: string[]; size: number };
export type Enumeration = {
  item: string;
  budget: number;
  exhausted: boolean;
  /** Every route of at most this many moves was searched (equals budget when exhausted). */
  depthCompleted: number;
  states: number;
  routes: Route[];
  /** Units on every route, and on some route (theory/25 C1). */
  forced: string[];
  possible: string[];
};

type Commit = { key: string; unit: string; events: string[]; desc: string; deps: number[] };
type Node<S> = { state: S; keys: string[]; commits: Commit[]; owner: Map<string, number>; used: Set<number> };

export function enumerateRoutes<S>(catalog: Catalog<S>, item: Item<S>, opts: { seed?: number; stateLimit?: number; budget?: number } = {}): Enumeration {
  const budget = Math.min(opts.budget ?? item.budget, item.budget);
  const limit = opts.stateLimit ?? 2_000_000;
  const specs = catalog.visible(item.palette);
  const maxDeps = Math.max(...specs.map((s) => s.maxDeps));
  const candidates = (s: S): [MoveSpec<S>, Move][] => {
    const out: [MoveSpec<S>, Move][] = [];
    const seen = new Set<string>();
    for (const sp of specs) {
      const mod = catalog.modules.get(sp.unit)!;
      const ms = mod.role === "base" ? sp.offers(s) : (mod.oracle?.(s) ?? []).filter((m) => m.kind === sp.kind);
      for (const m of ms) {
        const k = `${m.kind}|${m.args.join(",")}`;
        if (!seen.has(k)) { seen.add(k); out.push([sp, m]); }
      }
    }
    return out;
  };

  const root: Node<S> = { state: item.givens(opts.seed ?? 0), keys: [], commits: [], owner: new Map(), used: new Set() };
  const visited = new Set<string>([""]);
  const successes: { keys: Set<string>; route: Route }[] = [];
  let layer = [root];
  let states = 1, exhausted = true, depthCompleted = 0;

  for (let depth = 0; depth < budget && layer.length && exhausted; depth++) {
    const next: Node<S>[] = [];
    for (const node of layer) {
      for (const [sp, m] of candidates(node.state)) {
        const key = sp.key(node.state, m);
        if (node.keys.includes(key)) continue;
        const keys = [...node.keys, key].sort();
        const id = keys.join("\n");
        if (visited.has(id)) continue;
        visited.add(id);
        if (++states > limit) { exhausted = false; break; }
        const deps = [...new Set(sp.deps(node.state, m).map((p) => node.owner.get(p)).filter((x): x is number => x !== undefined))];
        const { state } = sp.apply(node.state, m);
        const idx = node.commits.length;
        const owner = new Map(node.owner);
        for (const p of sp.products(node.state, state, m)) if (!owner.has(p)) owner.set(p, idx);
        const used = new Set(node.used);
        deps.forEach((d) => used.add(d));
        const events = [...catalog.decisions(item.palette, sp, node.state), sp.unit];
        const commits = [...node.commits, { key, unit: sp.unit, events, desc: sp.describe(node.state, m), deps }];
        const keySet = new Set(keys);
        if (successes.some((x) => [...x.keys].every((k) => keySet.has(k)))) continue; // superset of a success
        if (item.grade(state).ok) {
          successes.push({ keys: keySet, route: { units: commits.flatMap((c) => c.events), moves: commits.map((c) => c.desc), size: commits.length } });
          continue;
        }
        const leaves = commits.length - used.size;
        const remaining = budget - commits.length;
        if (leaves - item.goalLeaves > remaining * maxDeps) continue;
        if (remaining > 0) next.push({ state, keys, commits, owner, used });
      }
      if (!exhausted) break;
    }
    if (exhausted) depthCompleted = depth + 1;
    layer = next;
  }
  if (exhausted) depthCompleted = budget;
  const routes = successes.map((x) => x.route);
  const sets = routes.map((r) => new Set(r.units));
  const possible = [...new Set(routes.flatMap((r) => r.units))].sort();
  const forced = possible.filter((u) => sets.every((s) => s.has(u)));
  return { item: item.id, budget, exhausted, depthCompleted, states, routes, forced, possible };
}

/** Two distances for a claim predicate over routes (note 15 §7.12 item 6), within the cap. */
export function twoDistance(e: Enumeration, claim: (r: Route) => boolean) {
  const dp = Math.min(...e.routes.filter(claim).map((r) => r.size));
  const dm = Math.min(...e.routes.filter((r) => !claim(r)).map((r) => r.size));
  // a missing side means no such route within the cap; that is only a fact if the search was exhaustive
  return { dPlus: dp, dMinus: dm, forced: e.exhausted && dp <= e.budget && dp < dm };
}
