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

/** choose[...] / judge-not[...]: events of the menu at a commit, which depend on move order. */
export const isDecisionEvent = (u: string) => /^(choose|judge-not)\[/.test(u);

/** One commit of a route, for trace conformance (G10): its unit, its result, the commits it consumes. */
/** `givens`: the givens the commit acts on (the origins of its operand carriers), when the item
 *  declares a display and the move its operands; G10 matches them against the step's inputs. */
export type RouteStep = { rule: string; result?: string | number; deps: number[]; events: string[]; givens?: string[] };
export type Route = { units: string[]; moves: string[]; size: number; steps?: RouteStep[]; /** The committed moves, in an order that replays. */ moveList?: Move[] };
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

type Commit = { key: string; unit: string; events: string[]; desc: string; deps: number[]; result?: string | number; givens?: string[]; move: Move };
type Node<S> = { state: S; keys: string[]; commits: Commit[]; owner: Map<string, number>; used: Set<number> };

export function enumerateRoutes<S>(catalog: Catalog<S>, item: Item<S>, opts: { seed?: number; stateLimit?: number; budget?: number; onlyKeys?: Set<string> } = {}): Enumeration {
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
        if (seen.has(k)) continue;
        seen.add(k);
        if (opts.onlyKeys && !opts.onlyKeys.has(sp.key(s, m))) continue;
        out.push([sp, m]);
      }
    }
    return out;
  };

  // the givens a commit acts on, read off the display (§7.18 rule 7a): the origins of its operands
  const givensOf = (s: S, sp: MoveSpec<S>, m: Move): string[] | undefined => {
    if (!item.display || !sp.operands) return undefined;
    const disp = item.display(s);
    return [...new Set(sp.operands(s, m).map((id) => disp.find((c) => c.id === id)?.origin).filter((o): o is string => !!o && o.startsWith("given:")))].sort();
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
        // the pruning bound rests on these declarations, so they are checked, not trusted (review S1)
        if (deps.length > sp.maxDeps) throw new Error(`${sp.kind} depends on ${deps.length} commits, declared at most ${sp.maxDeps}`);
        const { state } = sp.apply(node.state, m);
        const idx = node.commits.length;
        const owner = new Map(node.owner);
        for (const p of sp.products(node.state, state, m)) if (!owner.has(p)) owner.set(p, idx);
        const used = new Set(node.used);
        deps.forEach((d) => used.add(d));
        const events = [...catalog.decisions(item.palette, sp, node.state), ...(sp.holes?.(node.state, m) ?? []), sp.unit];
        const commits = [...node.commits, { key, unit: sp.unit, events, desc: sp.describe(node.state, m), deps, result: sp.result?.(node.state, state, m), givens: givensOf(node.state, sp, m), move: m }];
        const keySet = new Set(keys);
        if (successes.some((x) => [...x.keys].every((k) => keySet.has(k)))) continue; // superset of a success
        if (item.grade(state).ok) {
          const leaves = commits.length - used.size;
          if (leaves > item.goalLeaves) throw new Error(`${item.id}: a success has ${leaves} unconsumed commits, goalLeaves is ${item.goalLeaves}`);
          successes.push({ keys: keySet, route: { units: commits.flatMap((c) => c.events), moves: commits.map((c) => c.desc), size: commits.length, steps: commits.map((c) => ({ rule: c.unit, result: c.result, deps: c.deps, events: c.events.filter(isDecisionEvent), givens: c.givens })), moveList: commits.map((c) => c.move) } });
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
  // Each order of the same moves is its own route (decision events depend on what is on the menu
  // when a move is made). Replay every order of each success by canonical key and keep each
  // distinct unit sequence (review S2).
  const root0 = item.givens(opts.seed ?? 0);
  const orders = (keys: Set<string>): string[][] => {
    const out = new Set<string>();
    let count = 0;
    const go = (s: S, left: Set<string>, acc: string[]) => {
      if (count > 5000) throw new Error(`${item.id}: more than 5000 orders of one route`);
      if (!left.size) { out.add(acc.join(" ")); count++; return; }
      for (const [sp, m] of candidates(s)) {
        const k = sp.key(s, m);
        if (!left.has(k)) continue;
        const next = new Set(left); next.delete(k);
        go(sp.apply(s, m).state, next, [...acc, ...catalog.decisions(item.palette, sp, s), ...(sp.holes?.(s, m) ?? []), sp.unit]);
      }
    };
    go(root0, keys, []);
    return [...out].map((x) => x.split(" "));
  };
  // With no menu or recognition in the palette, no event depends on move order: one order per success.
  const orderFree = !specs.some((sp) => sp.menu || sp.recognition);
  const routes = orderFree ? successes.map((x) => x.route) : successes.flatMap((x) => orders(x.keys).map((units) => ({ ...x.route, units })));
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

/** Canonical keys of the item's script, replayed on its givens (seed 0). */
export function scriptKeys<S>(catalog: Catalog<S>, item: Item<S>, seed = 0): { keys: Set<string>; success: boolean } {
  let s = item.givens(seed);
  const keys = new Set<string>();
  for (const st of item.script) {
    const sp = catalog.spec(st.move.kind);
    keys.add(sp.key(s, st.move));
    s = sp.apply(s, st.move).state;
  }
  return { keys, success: item.grade(s).ok };
}

/**
 * Partial certificate for a search that did not exhaust its cap (theory/37 Q4).
 * W = the admitted routes found through the completed depth k, plus the admitted
 * routes inside the script's own move set (an exhaustive search of that small
 * lattice: every proper successful subset is excluded, so each is admitted for
 * the full item). Only what follows from inclusion of W in the full family is stated.
 */
export type Certificate = {
  status: "certified" | "provisional" | "reject";
  completedDepth: number;
  cap: number;
  /** Shortest admitted length: exact when found by k, else [k+1, shortest witness] (or open). */
  shortest: { lower: number; upper: number | null; exact: boolean };
  /** Witness bounds: true forced ⊆ forcedAtMost, true possible ⊇ possibleAtLeast. */
  forcedAtMost: string[];
  possibleAtLeast: string[];
  /** Units witnessed on some admitted route and absent from another: a certified tie. */
  certifiedTies: string[];
  /** Decision events on some witnesses only: not certified, not units of this gate. */
  orderDependentEvents: string[];
  /** Two distances of the claim predicate, as bounds. */
  claim?: { dPlus: [number, number | null]; dMinus: [number, number | null]; bypassWithinCap: boolean };
  witnesses: Route[];
  disposition: string;
};

export function partialCertificate<S>(catalog: Catalog<S>, item: Item<S>, e: Enumeration): Certificate {
  const k = e.depthCompleted, cap = e.budget;
  const sk = scriptKeys(catalog, item);
  const scriptW = sk.success ? enumerateRoutes(catalog, item, { onlyKeys: sk.keys, stateLimit: 1 << 16 }).routes : [];
  const W = [...e.routes, ...scriptW.filter((r) => r.size > k)];
  const sets = W.map((r) => new Set(r.units));
  const possibleAtLeast = [...new Set(W.flatMap((r) => r.units))].sort();
  const forcedAtMost = W.length ? possibleAtLeast.filter((u) => sets.every((s) => s.has(u))) : [];
  // A decision event on only some admitted orders is not a unit of the gate (note 15 §7.15 item 11):
  // it is not certified, and it fails the gate only if the claim needs it. Unit ties still reject.
  const certifiedTies = possibleAtLeast.filter((u) => !forcedAtMost.includes(u) && (!isDecisionEvent(u) || u === item.claim));
  const orderDependentEvents = possibleAtLeast.filter((u) => !forcedAtMost.includes(u) && isDecisionEvent(u) && u !== item.claim);
  const minLen = (rs: Route[]) => (rs.length ? Math.min(...rs.map((r) => r.size)) : null);
  const bound = (rs: Route[]): [number, number | null] => {
    const inPrefix = minLen(rs.filter((r) => r.size <= k));
    return inPrefix !== null ? [inPrefix, inPrefix] : [k + 1, minLen(rs)];
  };
  const all = bound(W);
  let claim: Certificate["claim"];
  if (item.palette.includes(item.claim)) {
    const has = (r: Route) => r.units.includes(item.claim);
    const dPlus = bound(W.filter(has)), dMinus = bound(W.filter((r) => !has(r)));
    claim = { dPlus, dMinus, bypassWithinCap: dMinus[1] !== null && dMinus[1] <= cap };
  }
  let status: Certificate["status"] = "provisional";
  let disposition: string;
  if (certifiedTies.length || claim?.bypassWithinCap) {
    status = "reject";
    disposition = `reject: a certified ${certifiedTies.length ? "tie" : "bypass"} within the cap`;
  } else if (e.routes.length) {
    disposition = `provisional at cap ${cap}; lowering the cap to ${k} keeps ${e.routes.length} route(s) and can be certified at that cap (a format change, priced as in Q3)`;
  } else {
    disposition = `provisional, no credit: no success through ${k}, so a cap of ${k} is unsolvable; the shortest admitted length is in [${all[0]}, ${all[1] ?? "open"}]`;
  }
  return { status, completedDepth: k, cap, shortest: { lower: all[0], upper: all[1], exact: all[0] === all[1] }, forcedAtMost, possibleAtLeast, certifiedTies, orderDependentEvents, claim, witnesses: W, disposition };
}
