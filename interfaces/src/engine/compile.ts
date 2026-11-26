// Items compiled from the stored worked solutions (note 15 §7.16 rules 4-6, §7.18; note 56 §4).
//
// The interface is derived from the trace, never the reverse (§7.16 rule 4). This file is that
// derivation: given a bank problem's stored traces (one per admitted method), the subject's
// translation record (one mode and template per step type, §7.18 rules 7-11) and a kit that says
// which responses each published template can produce (its error model, resolution of problem 38
// §3), it builds the item and its move specs. Nothing about the item is written by hand:
//
//   - each trace step is one commit (rule 4), made on the step's inputs, with the step's result as
//     the only accepted response; decisions are commits too, their options the responses;
//   - a step is offered only once the commits it consumes are made, so the admitted routes are
//     exactly the orders each trace allows (rule 5 and rule 11 hold by construction, not by search);
//     a method whose steps contain another method's would be a redundant route and is refused;
//   - a commit's mode and template are read from the translation record (§7.18 rule 7d), so no
//     move can declare another;
//   - the worked example is the trace walked through the item: its goal is the step's reason and its
//     direction the step's rule on its inputs (rule 6);
//   - what is displayed is the givens and the committed products, nothing else (§7.18 rule 7c);
//   - an item is keyed by its bank problem: which node it gates is chosen later, by the dag stage
//     (§7.14; note 56 §5 item 4), so compiling never needs the DAG;
//   - a template whose language is too large to list (a field) declares its size, so the counts of
//     §7.18 rules 8-9 (m, a) and the guess rate of rule 11 are exact without listing every string.
//
// Compilation refuses (throws) where the inputs cannot give a conforming item: a step type the
// translation does not record, a template the kit cannot respond with, a response set that omits
// the step's result or offers nothing else (e = 0), or a step kind not yet compiled (calls in
// expanded form, suppositions: note 56 §5).

import { resultKey } from "./conformance";
import { Catalog } from "./session";
import type { BankProblem, Carrier, Item, Move, MoveSpec, Role, ScriptStep, SkillModule, TraceStep, Translation } from "./types";

/** One compiled step: a trace step with its inputs resolved to canonical, label-free ids. */
export type CompiledStep = {
  sig: string;          // canonical id: rule, resolved inputs, result (shared by methods that take the same step)
  rule: string;
  kind: "op" | "decision";
  inputs: string[];     // carriers: "given:<name>[#k]" or "product:<sig>[#k]"
  deps: string[];       // sigs of the commits whose results this step consumes (its step inputs)
  after: string[];      // sigs of the decisions this step follows without consuming them (trace `after`)
  result: string;       // canonical (JSON) value
  reason: string;
  options?: string[];
  feature?: string;
};

export type CompiledMethod = { method: string; steps: CompiledStep[] };

/** A template's language at one step (§7.18 rules 6, 8, 9): `size` distinct responses in all, of which
 *  `listed` are offered as explicit moves (they must include the step's result and at least one wrong
 *  response). The rest (size - listed.length) are wrong responses a field accepts as typed input but
 *  that need not be listed: under the declared error model each makes no product, so they differ from
 *  a listed wrong response only in the value logged. `member` decides whether a typed value is in the
 *  language at all (a field's parse); when absent, any value is. */
export type Language = { listed: string[]; size: number; member?: (value: string) => boolean };

/** What a published template can produce at a step: its distinct responses, canonical (JSON) values,
 *  either all listed or as a Language with a declared size. */
export interface TemplateKit {
  responses(template: string, step: CompiledStep, givens: Record<string, unknown>): string[] | Language;
}

export type CState = {
  /** sig -> committed (accepted) value. Only accepted commits make products. */
  done: Record<string, string>;
  /** Methods still consistent with the accepted commits. */
  alive: string[];
  /** Refused commits kept in a test: "sig=value". */
  wrong: string[];
};

const canon = (v: unknown) => JSON.stringify(v);

/** Resolve a trace's steps to canonical steps. Refuses calls and suppositions (not yet compiled). */
export function compileMethod(problem: BankProblem, method: { method: string; steps: TraceStep[] }): CompiledMethod {
  const sigOf = new Map<string, string>();
  const out: CompiledStep[] = [];
  for (const st of method.steps) {
    const kind = st.kind ?? "op";
    if (kind !== "op" && kind !== "decision") throw new Error(`${problem.id}/${method.method} step ${st.id}: a ${kind} step is not compiled yet (note 56 §5)`);
    const inputs: string[] = [];
    const deps: string[] = [];
    for (const ref of st.inputs) {
      const [base, comp] = ref.split("#");
      const k = base.indexOf(":");
      const [kindRef, name] = [base.slice(0, k), base.slice(k + 1)];
      let carrier: string;
      if (kindRef === "given") carrier = `given:${name}`;
      else if (kindRef === "read") carrier = `given:${name.slice(name.indexOf(":") + 1)}`;
      else if (kindRef === "step") {
        const sig = sigOf.get(name);
        if (!sig) throw new Error(`${problem.id}/${method.method} step ${st.id}: input ${ref} is not an earlier step`);
        carrier = `product:${sig}`;
        if (!deps.includes(sig)) deps.push(sig);
      } else throw new Error(`${problem.id}/${method.method} step ${st.id}: input ${ref} cannot be laid out`);
      inputs.push(comp === undefined ? carrier : `${carrier}#${comp}`);
    }
    // a step that follows a decision without consuming its result is offered only once the decision is
    // committed: the decision settles what is done next (§7.16 rule 5: the route takes the trace's steps in
    // an order the trace allows; grade 4 LOG item 87)
    const after: string[] = [];
    for (const ref of st.after ?? []) {
      const sig = sigOf.get(ref.replace(/^step:/, ""));
      if (!sig) throw new Error(`${problem.id}/${method.method} step ${st.id}: after ${ref} is not an earlier step`);
      if (!deps.includes(sig) && !after.includes(sig)) after.push(sig);
    }
    const result = canon(st.result);
    // a step repeated in one method (the same rule on the same inputs again) is a second commit
    // (§7.16 rule 4: every trace step is one commit); its k-th occurrence is shared across methods
    const base = `${st.rule}(${inputs.join(",")})=${result}`;
    const k = out.filter((o) => o.sig === base || o.sig.startsWith(`${base}@`)).length;
    const sig = k ? `${base}@${k + 1}` : base;
    sigOf.set(st.id, sig);
    out.push({ sig, rule: st.rule, kind: kind as "op" | "decision", inputs, deps, after, result, reason: st.reason,
      options: st.options?.map(canon), feature: st.feature });
  }
  return { method: method.method, steps: out };
}

export type CompileOptions = {
  /** The DAG node the item gates, once the dag stage has chosen it (§7.14). Absent at compile time. */
  node?: string;
  /** The unit the gate's scored claim is about, set with the node. */
  claim?: string;
  /** The goal as one sentence (§7.18 rule 10): the family's declared requested result. */
  prompt: string;
  /** Step types that are base (B = G: derived from the gestures, procedure/construct.py base_of). */
  base: Set<string>;
  roles?: Record<string, Role>;
  /** The declared bound on refused commits (theory/68); absent while undeclared. */
  refusedCap?: number;
};

/** Compile one bank problem into an item and the catalog that runs it. */
export function compileItem(problem: BankProblem, tr: Translation, kit: TemplateKit, opts: CompileOptions): { catalog: Catalog<CState>; item: Item<CState>; methods: CompiledMethod[] } {
  if (!problem.traces?.length) throw new Error(`${problem.id}: no stored worked solution (§7.16 rule 1)`);
  const methods = problem.traces.map((t) => compileMethod(problem, t));
  const steps = new Map<string, CompiledStep>();
  for (const m of methods) for (const s of m.steps) steps.set(s.sig, s);
  const inMethod = new Map(methods.map((m) => [m.method, new Set(m.steps.map((s) => s.sig))]));
  // A route is admitted only if irredundant (no smaller success inside it). A method whose steps
  // contain another method's is never admitted, so §7.16 rule 11 cannot hold for it: refuse.
  for (const a of methods) for (const b of methods) {
    const A = inMethod.get(a.method)!, B = inMethod.get(b.method)!;
    if (a !== b && B.size < A.size && [...B].every((x) => A.has(x)))
      throw new Error(`${problem.id}: method "${a.method}" contains every step of method "${b.method}", so it is never an irredundant route and no interface can pose it (§7.16 rule 11)`);
  }

  // responses per step, fixed at compile time: the template's language (§7.18 rules 7-9)
  const responses = new Map<string, string[]>();
  const languages = new Map<string, Language>();
  for (const s of steps.values()) {
    const t = tr.types[s.rule];
    if (!t) throw new Error(`${problem.id}: step type ${s.rule} has no mode and template in the translation record (§7.18 rule 7d)`);
    const got = kit.responses(t.template, s, problem.givens);
    const lang: Language = Array.isArray(got) ? { listed: got, size: new Set(got).size } : got;
    const rs = [...new Set(lang.listed)];
    if (!rs.includes(s.result)) throw new Error(`${problem.id}: template ${t.template} cannot give ${s.rule}'s result ${s.result}`);
    if (lang.size < rs.length) throw new Error(`${problem.id}: template ${t.template} at ${s.rule} declares ${lang.size} responses but lists ${rs.length}`);
    if (lang.size < 2 || rs.length < 2) throw new Error(`${problem.id}: template ${t.template} offers only the right response at ${s.rule}: e = 0 (§7.18 rule 8)`);
    responses.set(s.sig, rs);
    languages.set(s.sig, { ...lang, listed: rs });
  }
  // a typed value the kit did not list is still a response of the field's language, and wrong
  const inLanguage = (sig: string, v: string) => responses.get(sig)!.includes(v) || (languages.get(sig)!.size > responses.get(sig)!.length && (languages.get(sig)!.member?.(v) ?? true));
  // the listed wrong response that stands for the unlisted ones in the guess-rate count (rule 11)
  const weightOf = (sig: string, v: string) => {
    const rs = responses.get(sig)!, rest = languages.get(sig)!.size - rs.length;
    return rest > 0 && v === rs.find((r) => r !== steps.get(sig)!.result) ? 1 + rest : 1;
  };

  const enabled = (s: CState): CompiledStep[] => {
    const out: CompiledStep[] = [];
    for (const m of methods) {
      if (!s.alive.includes(m.method)) continue;
      for (const st of m.steps) if (!(st.sig in s.done) && st.deps.every((d) => d in s.done) && st.after.every((d) => d in s.done) && !out.some((o) => o.sig === st.sig)) out.push(st);
    }
    return out;
  };

  const rules = [...new Set([...steps.values()].map((s) => s.rule))].sort();
  const maxDeps = Math.max(1, ...[...steps.values()].map((s) => s.deps.length));
  const spec = (rule: string): MoveSpec<CState> => ({
    kind: rule,
    unit: rule,
    step: "commit",
    effects: ["product"],
    maxDeps,
    mode: tr.types[rule].mode,
    template: tr.types[rule].template,
    offers: (s) => enabled(s).filter((st) => st.rule === rule).flatMap((st) => responses.get(st.sig)!.map((r) => ({ kind: rule, args: [st.sig, r] }))),
    accepts: (s, m) => enabled(s).some((st) => st.sig === m.args[0] && st.rule === rule) && inLanguage(String(m.args[0]), String(m.args[1])),
    counts: (_s, m) => ({ m: languages.get(String(m.args[0]))!.size, a: 1 }),
    weight: (_s, m) => weightOf(String(m.args[0]), String(m.args[1])),
    apply: (s, m) => {
      const st = steps.get(String(m.args[0]))!;
      if (String(m.args[1]) !== st.result) return { state: { ...s, wrong: [...s.wrong, `${st.sig}=${m.args[1]}`] }, effects: [] };
      const alive = s.alive.filter((x) => inMethod.get(x)!.has(st.sig));
      return { state: { done: { ...s.done, [st.sig]: st.result }, alive, wrong: s.wrong }, effects: [{ kind: "product", unit: rule }] };
    },
    verdict: (_s, m) => (String(m.args[1]) === steps.get(String(m.args[0]))!.result ? { ok: true } : { ok: false, error: "not the step's result" }),
    deps: (_s, m) => steps.get(String(m.args[0]))!.deps,
    products: (_b, after, m) => (String(m.args[0]) in after.done ? [String(m.args[0])] : []),
    key: (_s, m) => `${m.args[0]}<-${m.args[1]}`,
    describe: (_s, m) => `${rule}: ${m.args[1]}`,
    result: (_b, _a, m) => resultKey(JSON.parse(String(m.args[1]))), // as the trace stores it (G10)
    operands: (_s, m) => steps.get(String(m.args[0]))!.inputs.map((i) => i.split("#")[0]),
    productCarrier: (_b, _a, m) => `product:${m.args[0]}`,
  });
  const role = (rule: string): Role => (opts.base.has(rule) ? "base" : opts.roles?.[rule] ?? "execute");
  const modules: SkillModule<CState>[] = rules.map((rule) => {
    const sp = spec(rule);
    return {
      unit: rule, role: role(rule), node: opts.node ?? "", moves: [sp], annotations: { commit: { goal: "", direction: "", why: "" } },
      oracle: (s: CState) => enabled(s).filter((st) => st.rule === rule).map((st) => ({ kind: rule, args: [st.sig, st.result] })),
    };
  });
  // the state audit G3 reads: each new product is a step of the rule that made it, read off the states
  const audit = (before: CState, after: CState) => Object.keys(after.done).filter((k) => !(k in before.done)).map((k) => ({ kind: "product", unit: steps.get(k)!.rule }));
  const catalog = new Catalog<CState>(modules.filter((m) => m.role === "base"), modules.filter((m) => m.role !== "base"), audit);

  // commits whose results no later step consumes (decisions followed only by `after` included)
  const leaves = (m: CompiledMethod) => m.steps.filter((s) => !m.steps.some((t) => t.deps.includes(s.sig))).length;
  const scriptOf = (m: CompiledMethod): ScriptStep[] => m.steps.map((st) => ({
    move: { kind: st.rule, args: [st.sig, st.result] } as Move,
    instructional: true,
    goal: st.reason,                                                    // rule 6: the step's reason
    direction: `${st.rule} on ${st.inputs.join(", ") || "the givens"}`, // rule 6: the rule on its inputs
  }));
  const stepIndex = new Map([...steps.keys()].map((k, i) => [k, i]));
  const start: CState = { done: {}, alive: methods.map((m) => m.method), wrong: [] };
  const display = (s: CState): Carrier[] => [
    ...Object.entries(problem.givens).map(([k, v]) => ({ id: `given:${k}`, template: "given", value: canon(v), origin: `given:${k}` })),
    ...Object.entries(s.done).map(([sig, v]) => ({ id: `product:${sig}`, template: tr.types[steps.get(sig)!.rule].template, value: v, origin: `product:${sig}` })),
  ];
  const item: Item<CState> = {
    id: problem.id,
    node: opts.node ?? "",
    claim: opts.claim ?? "",
    kind: "gate",
    prompt: opts.prompt,
    palette: rules.filter((r) => !opts.base.has(r)),
    budget: Math.max(...methods.map((m) => m.steps.length)),
    givens: () => start,
    grade: (s) => (methods.some((m) => m.steps.every((st) => st.sig in s.done)) ? { ok: true } : { ok: false, error: "not finished" }),
    goalLeaves: Math.max(...methods.map(leaves)),
    script: scriptOf(methods[0]),
    display,
    // the future of a state depends only on the accepted commits: refused ones make no product
    refusedCap: opts.refusedCap,
    stateKey: (s) => Object.keys(s.done).map((k) => stepIndex.get(k)!).sort((x, y) => x - y).join(","),
    family: problem.family,
    problem: problem.id,
  };
  return { catalog, item, methods };
}

/** The admitted routes of a compiled item, read off the traces: each method's steps in every order
 *  its inputs allow. A route is a list of sigs. This is the route set rule 5 asks for; it is exact
 *  without a search because the item offers nothing else. */
export function linearExtensions(m: CompiledMethod, limit = 100_000): string[][] {
  const out: string[][] = [];
  const go = (done: Set<string>, acc: string[]) => {
    if (out.length >= limit) throw new Error(`${m.method}: more than ${limit} orders`);
    if (acc.length === m.steps.length) { out.push(acc); return; }
    for (const s of m.steps) if (!done.has(s.sig) && s.deps.every((d) => done.has(d)) && s.after.every((d) => done.has(d))) go(new Set([...done, s.sig]), [...acc, s.sig]);
  };
  go(new Set(), []);
  return out;
}
