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
//   - a supposition (note 51; a step of kind "suppose") is one commit, made in the scope it stands in,
//     on the carriers of its supposed fact's terms (the kit's `binding`, TRANSLATE.md §1 for Book I), not
//     on its inputs, which it carries into its argument. Its product is the fact supposed. The argument's
//     steps are commits of the supposition's own scope: while it runs, the display is the supposition's
//     figure (`fig<n>:<name>`, made by the supposition's commit), the fact supposed and the facts carried
//     in, and only the scope's steps are offered. When the argument reaches its contradiction the scope
//     closes: the display returns to the scope the supposition stands in, and the supposition's carrier
//     holds the trace's result, the negation (note 51 N3). No commit is made for the closing: the
//     negation is the supposition's own product read once its argument is done, so no unit's step is
//     performed by the interface (G3).
//
// Compilation refuses (throws) where the inputs cannot give a conforming item: a step type the
// translation does not record, a template the kit cannot respond with, a response set that omits
// the step's result or offers nothing else (e = 0), a supposition whose fact no visible group makes,
// or a step kind not yet compiled (calls: note 56 §5).

import { bindingKey, bindingOf, countFree, countOrdered, countSet, freeReading, legalOrdered, legalSet, mixedSigs, type Ports, type Reading, type Sorted } from "./bindings";
import { resultKey } from "./conformance";
import { Catalog } from "./session";
import type { Rules } from "./rules";
import { givenRows } from "./types";
import type { BankProblem, Carrier, ChartLayout, Item, Move, MoveSpec, Role, ScriptStep, SkillModule, TraceStep, Translation } from "./types";

/** One compiled step: a trace step with its inputs resolved to canonical, label-free ids. */
/** Where a compiled step occurs in the stored traces. */
export type StepAt = { problem: string; trace: number; id: string };

export type CompiledStep = {
  sig: string;          // canonical id: rule, resolved inputs, result (shared by methods that take the same step)
  /** The step's id in a move (args[0]): opaque, so an offer shows no result before its commit
   *  (§7.18 rule 7c). Set by compileItem. */
  key?: string;
  /** The trace step's id with the suppositions it lies in ("s1", inside a supposition "s4/s1"): the kit's
   *  and the chart's key for it (Book I's record keys its commits so, TRANSLATE.md §5). */
  path: string;
  /** The supposition whose argument the step belongs to (its sig), "" in the problem's own scope. */
  scope: string;
  rule: string;
  kind: "op" | "decision" | "suppose";
  /** carriers: "given:<name>[#k]", "product:<sig>[#k]", or "fig<n>:<name>[#k]" (an item of the n-th
   *  supposition's figure); a supposition's are the carriers of its supposed fact's terms */
  inputs: string[];
  deps: string[];       // sigs of the commits whose results this step consumes (its step inputs)
  after: string[];      // sigs of the decisions this step follows without consuming them (trace `after`)
  result: string;       // canonical (JSON) value
  reason: string;
  options?: string[];
  feature?: string;
  /** The pick's own step type, where the step is picked among rival results (note 54 C2: pick:<goal>:<rule>). */
  pick?: string;
  /** A supposition (kind "suppose"): the fact supposed, canonical (its `result`, the commit's product). */
  supposed?: string;
  /** A supposition's scope: its figure's number n (its carriers are fig<n>:<name>) and the figure, the
   *  carriers it carries into its argument (arg:1, arg:2, ...), the sig of the argument's last step (its
   *  contradiction, note 51 N2), and the trace's result, the negation the carrier holds once it is closed. */
  opens?: { n: number; figure: Record<string, unknown>; carried: string[]; absurd: string; negation: string };
};

export type CompiledMethod = { method: string; steps: CompiledStep[] };
/** A carrier the compiler knows is visible where a step is made: its id and value (TemplateKit.binding). */
export type Visible = { id: string; value: unknown };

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
  /** `at` names the trace step being posed (bank problem, trace index, trace step id): a step's
   *  responses may depend on what its trace has shown so far, not on its inputs alone. A step shared
   *  by several traces is asked once per occurrence, and the answers must agree. */
  responses(template: string, step: CompiledStep, givens: Record<string, unknown>, at: StepAt): string[] | Language;
  /** The published carrier template a given sits on in the family's initial layout (§7.18 rule 10,
   *  the family's `layout_id`), e.g. a number on a number-card. The compiler refuses an unpublished one. */
  givenCarrier(layoutId: string, name: string, value: unknown): string;
  /** The published carrier template a committed result sits on, by the step's commit template. */
  productCarrier(template: string, step: CompiledStep): string;
  /** The product a response sets at a step, canonical (JSON), for a template whose response is not
   *  the product (Book I's cite: the response is a proposition card, the product its result on the
   *  step's inputs); undefined when it cannot be computed yet, so the commit sets no product. When
   *  absent, a response is its own product. A response is right exactly when its product is the
   *  step's result. */
  product?(template: string, step: CompiledStep, response: string, at: StepAt): string | undefined;
  /** The words a carrier of a published template shows for a value (Book I's fact-cards and
   *  proposition-cards, TRANSLATE.md §1 "in Book I's words"); undefined, or no face at all, and the
   *  renderer shows the value plainly. The subject writes it: the renderer holds no subject words. */
  face?(carrier: string, value: unknown): string | undefined;
  /** The sentence a family's requested result reads as, when the family states it as a value, not
   *  words (a Book I anchor family's `goal` in anchor_families.json: the step's result, or what a
   *  decision decides); undefined: the kit has no sentence for it, and the item is refused. The
   *  item compiler takes it as the prompt (note 15 §7.18 rule 1). The subject writes it: the
   *  compiler holds no subject words. */
  goal?(value: unknown): string | undefined;
  /** The words for a step type, shown over its own row of chips or its own number board where an
   *  item draws two or more of one template together (TRANSLATE: "the type's option vocabulary", "the
   *  type's board"), so each row or board can be told apart by the step it serves (tool review 4, C2).
   *  The subject writes it; an item that needs one the kit does not give is refused. */
  typeName?(rule: string): string | undefined;
  /** The ordered carriers a commit binds where the trace names the step by what it makes, not by its
   *  inputs: a supposition's carriers of its supposed fact's terms (Book I's TRANSLATE.md §1, "The
   *  supposition": the group dropped on the relation-chip, `step.supposed`), chosen among `shown`, the
   *  carriers visible in the step's scope before it, in their order. Undefined: no group makes it, and the
   *  item is refused. The subject writes it: the compiler reads no fact's terms. */
  binding?(template: string, step: CompiledStep, shown: Visible[]): string[] | undefined;
}

export type CState = {
  /** The bank problem this state belongs to: one catalog runs every compiled item (mergeCatalogs). */
  item: string;
  /** sig -> committed (accepted) value. Only accepted commits make products. */
  done: Record<string, string>;
  /** Methods still consistent with the accepted commits. */
  alive: string[];
  /** The acts that are not a stored step, in order (theory/69 §4 rule 3; decision 2026-12-01 "Items are
   *  playgrounds, not replays of one stored method"): every act is kept, in every mode, and sets the
   *  product it expresses, the carrier `act:<k>`. `ok` is whether the act is right on its actual inputs
   *  (its production run in the game, `Rules.judge`): an act of a method no trace stores can be right.
   *  `bind` is the act's binding key (a `ports` pick) or the step key its drop target names (a `one`
   *  pick); `inputs` the carriers it was made on; `scope` the supposition whose argument was running
   *  (its sig, "" in the problem's own figure), where its product is shown. */
  acts: { rule: string; bind: string; inputs: string[]; response: string; ok: boolean; scope: string }[];
};

const canon = (v: unknown) => JSON.stringify(v);
/** A committed value as its carrier shows it: the value the player supplied, as the trace stores it. */
const shown = (v: string): string | number => { const w = JSON.parse(v) as unknown; return typeof w === "number" ? w : resultKey(w); };

/** The supposition whose argument is running when the steps `done` holds are made: the innermost one made
 *  whose argument has not reached its contradiction (`closed`), "" for none (the problem's own scope).
 *  Only that scope's steps are offered, so the open suppositions are one chain. */
export function currentScope(steps: Iterable<CompiledStep>, done: (sig: string) => boolean, closed: (open: CompiledStep) => boolean = (o) => done(o.opens!.absurd)): string {
  const open = [...steps].filter((x) => x.opens && done(x.sig) && !closed(x));
  return open.find((x) => !open.some((y) => y.scope === x.sig))?.sig ?? "";
}

/** Whether a method's step can be made once the steps `done` holds are: what it waits on is made, and it
 *  belongs to the scope whose argument is running (only that scope's steps are offered). */
export function readyIn(steps: CompiledStep[], done: (sig: string) => boolean, st: CompiledStep): boolean {
  return st.deps.every(done) && st.after.every(done) && st.scope === currentScope(steps, done);
}

/** Resolve a trace's steps to canonical steps. Refuses calls (not yet compiled). A supposition's steps
 *  follow it, in its scope (see the header); `bind` gives its commit's carriers (TemplateKit.binding), and
 *  `scopes` numbers the suppositions of an item's methods, one number per supposition commit. */
/** A 64-bit digest of a string, as 16 hex digits (two 32-bit multiply-xorshift hashes, cyrb53's mixing):
 *  a step's sig (compileMethod). Pure and deterministic, so the compiler and the module compiling again at load agree. */
export function digest(text: string): string {
  let h1 = 0xdeadbeef, h2 = 0x41c6ce57;
  for (let i = 0; i < text.length; i++) {
    const c = text.charCodeAt(i);
    h1 = Math.imul(h1 ^ c, 2654435761);
    h2 = Math.imul(h2 ^ c, 1597334677);
  }
  h1 = Math.imul(h1 ^ (h1 >>> 16), 2246822507) ^ Math.imul(h2 ^ (h2 >>> 13), 3266489909);
  h2 = Math.imul(h2 ^ (h2 >>> 16), 2246822507) ^ Math.imul(h1 ^ (h1 >>> 13), 3266489909);
  return (h2 >>> 0).toString(16).padStart(8, "0") + (h1 >>> 0).toString(16).padStart(8, "0");
}

export function compileMethod(problem: BankProblem, method: { method: string; steps: TraceStep[] },
  bind?: (step: CompiledStep, shown: Visible[]) => string[] | undefined, scopes: Map<string, number> = new Map()): CompiledMethod {
  const out: CompiledStep[] = [];
  const contentCount = new Map<string, number>(); // a step's content -> its occurrences so far in the method
  const where = (path: string) => `${problem.id}/${method.method} step ${path}`;
  // one scope's steps: `args` are the carriers of arg:0, arg:1, ... (the fact supposed, then what is carried
  // in), `fig` the supposition's figure number, `shown` the carriers visible in the scope so far
  const walk = (steps: TraceStep[], scope: string, prefix: string, args: string[], fig: number | undefined, shown: Visible[]) => {
    const sigOf = new Map<string, string>();
    const depOf = (carrier: string): string | undefined => {
      if (carrier.startsWith("product:")) return carrier.slice(8).replace(new RegExp(`#${PART}$`), "");
      return /^fig\d+:/.test(carrier) ? scope : undefined; // the figure is made by the supposition's commit
    };
    for (const st of steps) {
      const kind = st.kind ?? "op";
      const path = prefix + st.id;
      if (kind !== "op" && kind !== "decision" && kind !== "suppose") throw new Error(`${where(path)}: a ${kind} step is not compiled yet (note 56 §5)`);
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
          if (!sig) throw new Error(`${where(path)}: input ${ref} is not an earlier step`);
          carrier = `product:${sig}`;
        } else if (kindRef === "arg" && scope && /^\d+$/.test(name) && Number(name) < args.length) carrier = args[Number(name)];
        else if (kindRef === "fig" && fig !== undefined) carrier = `fig${fig}:${name}`;
        else throw new Error(`${where(path)}: input ${ref} cannot be laid out`);
        const dep = depOf(carrier);
        if (dep !== undefined && !deps.includes(dep)) deps.push(dep);
        inputs.push(comp === undefined ? carrier : `${carrier}#${comp}`);
      }
      // a step that follows a decision without consuming its result is offered only once the decision is
      // committed: the decision settles what is done next (§7.16 rule 5: the route takes the trace's steps in
      // an order the trace allows; grade 4 LOG item 87)
      const after: string[] = [];
      for (const ref of st.after ?? []) {
        const sig = sigOf.get(ref.replace(/^step:/, ""));
        if (!sig) throw new Error(`${where(path)}: after ${ref} is not an earlier step`);
        if (!deps.includes(sig) && !after.includes(sig)) after.push(sig);
      }
      // a step of an argument that reads nothing made in it still follows the supposition
      if (scope && !deps.length && !after.includes(scope)) after.push(scope);
      // a step repeated in one method (the same rule on the same inputs again) is a second commit
      // (§7.16 rule 4: every trace step is one commit); its k-th occurrence is shared across methods
      // the sig is a digest of the step's content: an input names its source step by that step's sig, so
      // the content written out in full nests every earlier step's and grows exponentially with a proof's
      // depth (one Book I item's sigs reached 53 MB). Equal content still gives one sig (shared by methods).
      const sigFor = (rule: string, ins: string[], result: string) => {
        const b = `${rule}(${ins.join(",")})=${result}`;
        const n = (contentCount.get(b) ?? 0) + 1;
        contentCount.set(b, n);
        return `${rule}|${digest(b)}${n > 1 ? `@${n}` : ""}`; // a repeat keeps its @k (the move key reads it)
      };
      if (kind === "suppose") {
        // the commit binds the carriers of the supposed fact's terms; its inputs are carried into the argument
        if (st.supposed === undefined || !st.figure || !st.expansion?.length) throw new Error(`${where(path)}: a supposition needs its supposed fact, its figure and its argument (note 51 N1)`);
        const supposed = canon(st.supposed);
        const pre: CompiledStep = { sig: "", path, scope, rule: st.rule, kind, inputs: [], deps: [], after, result: supposed, reason: st.reason, supposed };
        const binding = bind?.(pre, shown);
        if (!binding?.length) throw new Error(`${where(path)}: no group of the carriers visible there makes what is supposed, ${supposed} (the kit's binding; TRANSLATE.md §1)`);
        for (const c of binding) { const d = depOf(c); if (d !== undefined && !deps.includes(d)) deps.push(d); }
        const sig = sigFor(st.rule, binding, supposed);
        if (!scopes.has(sig)) scopes.set(sig, scopes.size);
        const n = scopes.get(sig)!;
        const open: CompiledStep = { ...pre, sig, inputs: binding, deps, after: after.filter((a) => !deps.includes(a)),
          opens: { n, figure: st.figure, carried: inputs, absurd: "", negation: canon(st.result) } };
        out.push(open);
        const inner: Visible[] = [
          ...Object.entries(st.figure).map(([name, v]) => ({ id: `fig${n}:${name}`, value: v })),
          { id: `product:${sig}`, value: st.supposed },
          ...inputs.map((c) => ({ id: c, value: shown.find((x) => x.id === c)?.value })),
        ];
        const first = out.length;
        walk(st.expansion, sig, `${path}/`, [`product:${sig}`, ...inputs], n, inner);
        // the argument ends in its contradiction (note 51 N2): its last step closes the scope
        open.opens!.absurd = out.slice(first).filter((x) => x.scope === sig).at(-1)!.sig;
        sigOf.set(st.id, sig);
        shown.push({ id: `product:${sig}`, value: st.result });
        continue;
      }
      const result = canon(st.result);
      const sig = sigFor(st.rule, inputs, result);
      sigOf.set(st.id, sig);
      out.push({ sig, path, scope, rule: st.rule, kind: kind as "op" | "decision", inputs, deps, after, result, reason: st.reason,
        options: st.options?.map(canon), feature: st.feature, ...(st.pick ? { pick: `pick:${st.pick.goal}:${st.rule}` } : {}) });
      shown.push({ id: `product:${sig}`, value: st.result });
    }
  };
  walk(method.steps, "", "", [], undefined, Object.entries(problem.givens).map(([k, v]) => ({ id: `given:${k}`, value: v })));
  return { method: method.method, steps: out };
}

export type CompileOptions = {
  /** false for stored problems posed side by side at play time (theory/129 §3; Item.group): the item is
   *  posed and never measured, so its m and commit sites (rule 4) are not computed, and it is not refused
   *  where they exceed a double; each member's were computed and gated on its own. sites is then NaN. */
  sites?: boolean;
  /** The DAG node the item gates, once the dag stage has chosen it (§7.14). Absent at compile time. */
  node?: string;
  /** The unit the gate's scored claim is about, set with the node. */
  claim?: string;
  /** The goal as one sentence (§7.18 rule 10): the family's declared requested result. */
  prompt: string;
  /** Step types that are base (read from the productions' `base` reasons, procedure/construct.py base_of). */
  base: Set<string>;
  roles?: Record<string, Role>;
  /** Where a trace step's product sits on a chart (theory/79 §1): its column, production and ordinal,
   *  by the subject's one placing function (grade 4: tools/chart.py place_of); undefined for a step
   *  the chart does not place. Needed by a family whose layout is "chart". */
  place?: (at: StepAt) => [number, string, number] | undefined;
  /** For a chart family: whether a trace step writes a number into the chart, on its next given row
   *  (the subject's chart module's definition, the one its given_rows counts; theory/79 §2.2). */
  writtenIn?: (at: StepAt) => boolean;
  /** Each step type's port declaration (productions.py `ports` through construct.port_table, note 69 §5),
   *  needed by every type whose template's pick binds `ports` (note 69 §4 rule 1). */
  ports?: Record<string, Ports>;
  /** The sorts a value is in, each with its refinement (productions.py SORTS and REFINE), by its canonical
   *  JSON; empty when it is in none, undefined when the compiler was not given it (compile_items.ts
   *  computes them for every value the item can show). */
  sortOf?: (value: string) => Sorted | undefined;
  /** The published reading of an ordered `ports` pick (note 104; grade 4's tools/bindings.py LAWS). */
  reading?: Reading;
  /** A production's run on actual inputs, from the subject's bounds table (theory/79 §2.2: grade 4's
   *  bounds.json): the canonical result where the inputs are within the production's bounds, "out" where
   *  the table says they are outside, undefined where it does not tabulate them. */
  table?: (rule: string, inputs: unknown[]) => string | "out" | undefined;
  /** The subject's rules, run on any inputs (rules.ts): every act off a stored step is judged by them, and a
   *  value the compiler was given no sort for is sorted by them. Without them such an act is ungraded. */
  rules?: Rules;
};


/** Component k of a value, read as the procedure reads an input `…#k` (procedure/check.py, the trace
 *  checker every stored trace passes): an element of a list, or a fact of a construction's result (an
 *  object carrying its `facts`); for a name X (`…#X`), the point X of a construction that makes several
 *  points (a result carrying `points`), as the point value {pt, at} the procedure reads there
 *  (productions.component); undefined otherwise. A number or a string has no components there, so none
 *  is read off its characters here. */
export function componentOf(v: unknown, k: number | string): unknown {
  if (typeof k === "string") {
    if (/^\d+$/.test(k)) k = Number(k);
    else {
      const pts = v !== null && typeof v === "object" ? (v as { points?: unknown }).points : undefined;
      if (pts === null || typeof pts !== "object" || Array.isArray(pts) || !(k in pts)) return undefined;
      return { pt: k, at: (pts as Record<string, unknown>)[k] };
    }
  }
  if (Array.isArray(v)) return v[k];
  if (v !== null && typeof v === "object" && Array.isArray((v as { facts?: unknown }).facts)) return (v as { facts: unknown[] }).facts[k];
  return undefined;
}

/** A component's name in an input `…#k`: a place (digits) or a point's name (a letter, then letters,
 *  digits or primes). A sig never ends in one, since it ends in its canonical result. */
export const PART = String.raw`(?:\d+|[A-Za-z][A-Za-z0-9']*)`;
/** The component k as componentOf reads it: a number for a place, else the point's name. */
export const partKey = (k: string): number | string => (/^\d+$/.test(k) ? Number(k) : k);
const partOrder = (x: number | string, y: number | string) =>
  typeof x === typeof y ? (x < y ? -1 : x > y ? 1 : 0) : typeof x === "number" ? -1 : 1;

/** Compile one bank problem into an item and the catalog that runs it. */
export function compileItem(problem: BankProblem, tr: Translation, kit: TemplateKit, opts: CompileOptions): { catalog: Catalog<CState>; item: Item<CState>; methods: CompiledMethod[]; values: string[]; sites: number } {
  if (!problem.traces?.length) throw new Error(`${problem.id}: no stored worked solution (§7.16 rule 1)`);
  // a supposition's commit binds the carriers its kit names (TemplateKit.binding); one number per supposition
  const scopes = new Map<string, number>();
  const bindOpen = (st: CompiledStep, shown: Visible[]) => {
    const t = tr.types[st.rule];
    if (!t) throw new Error(`${problem.id}: step type ${st.rule} has no gesture and template in the translation record (§7.18 rule 7d)`);
    if (!kit.binding) throw new Error(`${problem.id}: ${st.rule} at ${st.path} binds the carriers of what it supposes, and the kit gives no binding (TemplateKit.binding)`);
    return kit.binding(t.template, st, shown);
  };
  const methods = problem.traces.map((t) => compileMethod(problem, t, bindOpen, scopes));
  // every occurrence of each step in the traces, in trace order
  const occurs = new Map<string, StepAt[]>();
  methods.forEach((m, t) => m.steps.forEach((st) => occurs.set(st.sig, [...(occurs.get(st.sig) ?? []), { problem: problem.id, trace: t, id: st.path }])));
  const steps = new Map<string, CompiledStep>();
  for (const m of methods) for (const s of m.steps) steps.set(s.sig, s);
  const inMethod = new Map(methods.map((m) => [m.method, new Set(m.steps.map((s) => s.sig))]));
  // a move names its step by an opaque key, never by the sig (which holds the result)
  const keyOf = new Map([...steps.keys()].map((sig, i) => [sig, `c${i}`]));
  const sigOfKey = new Map([...keyOf].map(([sig, k]) => [k, sig]));
  for (const m of methods) for (const st of m.steps) st.key = keyOf.get(st.sig)!;
  const S = (m: Move) => sigOfKey.get(String(m.args[0])) ?? "";
  // the suppositions (note 51): each one's commit opens its scope, and its argument's last step closes it
  const openOf = new Map([...steps.values()].filter((x) => x.opens).map((x) => [x.sig, x]));
  const figOpen = new Map([...openOf.values()].map((o) => [o.opens!.n, o.sig]));
  const figureOf = new Map<number, Record<string, unknown>>();
  for (const o of openOf.values()) {
    const prev = figureOf.get(o.opens!.n);
    if (prev && canon(prev) !== canon(o.opens!.figure)) throw new Error(`${problem.id}: the supposition ${o.path} is one commit in two methods, but they argue in different figures`);
    figureOf.set(o.opens!.n, o.opens!.figure);
  }
  // A route is admitted only if irredundant (no smaller success inside it). A method whose steps
  // contain another method's is never admitted, so §7.16 rule 11 cannot hold for it: refuse.
  for (const a of methods) for (const b of methods) {
    const A = inMethod.get(a.method)!, B = inMethod.get(b.method)!;
    if (a !== b && B.size < A.size && [...B].every((x) => A.has(x)))
      throw new Error(`${problem.id}: method "${a.method}" contains every step of method "${b.method}", so it is never an irredundant route and no interface can pose it (§7.16 rule 11)`);
  }

  // responses per step, fixed at compile time: the template's language (§7.18 rules 7-9)
  const responses = new Map<string, string[]>();
  // what each listed response sets, and the one response whose product is the step's result
  const productOf = new Map<string, Map<string, string | undefined>>();
  const rightOf = new Map<string, string>();
  const languages = new Map<string, Language>();
  // a template's responses can depend on the route: a drag's responses are what is on the display before
  // the commit, and routes put different things there first (note 69 §4 counts each context). So both the
  // listed responses and the size are kept per occurrence of a commit; at a state they are the first
  // occurrence's on a method still alive. Every occurrence must give the step's result by one response.
  const sizes = new Map<string, { method: string; size: number }[]>();
  const listedOf = new Map<string, { method: string; listed: string[] }[]>();
  for (const s of steps.values()) {
    const t = tr.types[s.rule];
    if (!t) throw new Error(`${problem.id}: step type ${s.rule} has no gesture and template in the translation record (§7.18 rule 7d)`);
    const asLang = (got: string[] | Language): Language => (Array.isArray(got) ? { listed: got, size: new Set(got).size } : got);
    const ats = occurs.get(s.sig)!;
    const langs = ats.map((at) => asLang(kit.responses(t.template, s, problem.givens, at)));
    const lang = langs[0];
    sizes.set(s.sig, ats.map((at, i) => ({ method: methods[at.trace].method, size: langs[i].size })));
    listedOf.set(s.sig, ats.map((at, i) => ({ method: methods[at.trace].method, listed: [...new Set(langs[i].listed)] })));
    // each response's product, read at the first occurrence that lists it
    const prodMap = new Map<string, string | undefined>();
    ats.forEach((at, i) => { for (const r of new Set(langs[i].listed)) if (!prodMap.has(r)) prodMap.set(r, kit.product ? kit.product(t.template, s, r, at) : r); });
    productOf.set(s.sig, prodMap);
    const rs = [...prodMap.keys()];
    let right: string | undefined;
    ats.forEach((_, i) => {
      const li = listedOf.get(s.sig)![i].listed, n = langs[i].size;
      const rights = li.filter((r) => prodMap.get(r) === s.result);
      if (rights.length !== 1) throw new Error(`${problem.id}: template ${t.template} ${rights.length ? `gives ${s.rule}'s result ${s.result} by ${rights.length} responses` : `cannot give ${s.rule}'s result ${s.result}`}`);
      if (right !== undefined && rights[0] !== right) throw new Error(`${problem.id}: ${s.rule} step ${s.sig} is one commit, but its traces give its result by different responses`);
      right = rights[0];
      if (n < li.length) throw new Error(`${problem.id}: template ${t.template} at ${s.rule} declares ${n} responses but lists ${li.length}`);
      if (n < 2 || li.length < 2) throw new Error(`${problem.id}: template ${t.template} offers only the right response at ${s.rule}: e = 0 (§7.18 rule 8)`);
    });
    rightOf.set(s.sig, right!);
    responses.set(s.sig, rs);
    languages.set(s.sig, { ...lang, listed: rs });
  }
  // the initial layout (§7.18 rule 10): every given on the published carrier the family's layout
  // assigns it, every product on a published carrier; refused otherwise (G12 reproduces this)
  const published = new Set(tr.conventions?.carriers ?? []);
  const layoutId = tr.families?.[problem.family]?.layout_id;
  if (!layoutId) throw new Error(`${problem.id}: family ${problem.family} has no layout_id in the translation record (§7.18 rule 10)`);
  const givenTemplate = new Map<string, string>();
  for (const [k, v] of Object.entries(problem.givens)) {
    const c = kit.givenCarrier(layoutId, k, v);
    if (!published.has(c)) throw new Error(`${problem.id}: layout ${layoutId} puts given ${k} on ${c}, which is not a published carrier (§7.18 rules 6, 10)`);
    givenTemplate.set(k, c);
  }
  // a supposition's figure is laid out as the problem's own is, by the family's layout
  const figTemplate = new Map<string, string>();
  for (const [n, fig] of figureOf) for (const [k, v] of Object.entries(fig)) {
    const c = kit.givenCarrier(layoutId, k, v);
    if (!published.has(c)) throw new Error(`${problem.id}: layout ${layoutId} puts ${k} of a supposition's figure on ${c}, which is not a published carrier (§7.18 rules 6, 10)`);
    figTemplate.set(`${n}:${k}`, c);
  }
  // a component a step reads (a digit of a number, given:a#1) is laid out on its own carrier, so the
  // commit acts on that component and not on the whole given (§7.18 rules 7a, 10)
  const components = new Map<string, unknown>();
  // what a step reads: its inputs, and what a supposition carries into its argument
  const readsOf = (s: CompiledStep) => [...s.inputs, ...(s.opens?.carried ?? [])];
  for (const s of steps.values()) for (const i of readsOf(s)) {
    const m = new RegExp(`^given:(.+)#(${PART})$`).exec(i);
    if (!m || components.has(i)) continue;
    const v = problem.givens[m[1]];
    const part = componentOf(v, partKey(m[2]));
    if (part === undefined) throw new Error(`${problem.id}: input ${i} names no component of given ${m[1]}`);
    const c = kit.givenCarrier(layoutId, `${m[1]}#${m[2]}`, part);
    if (!published.has(c)) throw new Error(`${problem.id}: layout ${layoutId} puts ${i} on ${c}, which is not a published carrier (§7.18 rules 6, 10)`);
    givenTemplate.set(`${m[1]}#${m[2]}`, c);
    components.set(i, part);
  }
  // a chart family (theory/79 §2): each product goes to the cell the record reserves for it, found by
  // its (column, production, ordinal) key's row and its rank in that column's row; a step the subject's
  // chart module says writes a number in goes on the next given row; any other product is not in the chart
  const fam = tr.families?.[problem.family];
  const chart = layoutId === "chart" ? fam?.chart : undefined;
  const cellOfSig = new Map<string, string>();
  if (layoutId === "chart") {
    if (!chart || !fam?.rows) throw new Error(`${problem.id}: family ${problem.family} is laid out on a chart, but the record has no chart and rows for it (theory/79 §2.2)`);
    if (!opts.place || !opts.writtenIn) throw new Error(`${problem.id}: a chart layout needs the places of the trace steps and the numbers written in (theory/79 §1)`);
    // theory/101 Rule C″: each product's (column, row) by its key; within it, the per-trace rank where
    // that gives each shared commit one cell and conflicting commits different cells, otherwise the
    // least colouring of the conflict graph (lexicographically least, first occurrence, traces in order)
    const crOf = new Map<string, string>(), ranks = new Map<string, Set<number>>(), order: string[] = [];
    // a commit's row (theory/79 §2.2, theory/101 §4): its key's row where every trace holding it gives it
    // the same one; where traces give it different rows it is not read off at every occurrence, so it
    // sits in the working row (a key is "answer" only when pv.compose reads it at every occurrence)
    const rowsOfSig = new Map<string, Set<string>>();
    methods.forEach((m, t) => m.steps.forEach((st, k) => {
      const p = opts.place!({ problem: problem.id, trace: t, id: st.path });
      const row = p && fam.rows![`${p[0]}|${p[1]}|${p[2]}`];
      if (row) rowsOfSig.set(st.sig, (rowsOfSig.get(st.sig) ?? new Set()).add(row));
    }));
    const rowOfSig = (sig: string, row: string) => (rowsOfSig.get(sig)!.size > 1 ? "working" : row);
    methods.forEach((m, t) => {
      const used = new Map<string, number>();
      // numbers written in, per member: a group's member writes on its own chart's given rows (chartOf)
      const given = new Map<string, number>();
      m.steps.forEach((st, k) => {
        const p = opts.place!({ problem: problem.id, trace: t, id: st.path });
        if (p) {
          const [col, prod, ord] = p, keyRow = fam.rows![`${col}|${prod}|${ord}`];
          if (!keyRow) throw new Error(`${problem.id}: ${prod} #${ord} in column ${col} has no row in the record (theory/79 §2.2)`);
          const row = rowOfSig(st.sig, keyRow);
          // a group's member has a chart of its own (together, chartOf)
          const mem = memberOf(st.path);
          const cr = `${col}|${row}|${mem ?? ""}`, n = used.get(cr) ?? 0;
          used.set(cr, n + 1);
          const prev = crOf.get(st.sig);
          if (prev && prev !== cr) throw new Error(`${problem.id}: step ${st.sig} is one commit, but its traces put it in rows ${prev} and ${cr} (theory/101 §4)`);
          if (!prev) { crOf.set(st.sig, cr); order.push(st.sig); }
          ranks.set(st.sig, (ranks.get(st.sig) ?? new Set()).add(n));
        } else if (opts.writtenIn!({ problem: problem.id, trace: t, id: st.path })) {
          const mem = memberOf(st.path), on = mem === undefined ? "" : `~${mem + 1}`, n = given.get(on) ?? 0;
          if (n >= givenRows(chart)) throw new Error(`${problem.id}: more numbers are written into the chart than its ${givenRows(chart)} rows`);
          if (!cellOfSig.has(st.sig)) cellOfSig.set(st.sig, `row:${on}`);
          given.set(on, n + 1);
        }
      });
    });
    const held = methods.map((m) => new Set(m.steps.map((x) => x.sig)));
    const dep = new Map<string, Set<string>>();
    for (const m of methods) for (const x of m.steps) dep.set(x.sig, new Set([...(dep.get(x.sig) ?? []), ...x.deps, ...x.after]));
    const closure = (x: string) => { const out = new Set<string>(), todo = [x]; while (todo.length) for (const y of dep.get(todo.pop()!) ?? []) if (!out.has(y)) { out.add(y); todo.push(y); } return out; };
    const clo = new Map(order.map((x) => [x, closure(x)]));
    // two commits conflict when one trace holds both, or when one state can offer both (theory/101 §4)
    const conflict = (x: string, y: string) => held.some((a) => a.has(x) && a.has(y)) || (!clo.get(x)!.has(y) && !clo.get(y)!.has(x) &&
      held.some((a) => a.has(x) && held.some((b) => b.has(y) && [...clo.get(x)!, ...clo.get(y)!].every((z) => a.has(z) && b.has(z)))));
    for (const cr of new Set(order.map((x) => crOf.get(x)!))) {
      const nodes = order.filter((x) => crOf.get(x) === cr);
      const adj = new Map(nodes.map((x) => [x, nodes.filter((y) => y !== x && conflict(x, y))]));
      let idx = new Map<string, number>();
      const perTrace = nodes.every((x) => ranks.get(x)!.size === 1) && nodes.every((x) => adj.get(x)!.every((y) => [...ranks.get(y)!][0] !== [...ranks.get(x)!][0]));
      if (perTrace) idx = new Map(nodes.map((x) => [x, [...ranks.get(x)!][0]]));
      else {
        const lo = Math.max(...methods.map((m) => m.steps.filter((x) => crOf.get(x.sig) === cr).length));
        for (let k = lo; ; k++) {
          const col = new Map<string, number>();
          const go = (i: number): boolean => {
            if (i === nodes.length) return true;
            for (let c = 0; c < k; c++) if (adj.get(nodes[i])!.every((y) => col.get(y) !== c)) { col.set(nodes[i], c); if (go(i + 1)) return true; col.delete(nodes[i]); }
            return false;
          };
          if (go(0)) { idx = col; break; }
        }
      }
      const [col, row, mem] = cr.split("|");
      for (const [x, n] of idx) {
        const cell = chart.cells.find((c) => c.column === Number(col) && c.row === row && c.index === n && String(c.member ?? "") === mem)?.id;
        if (!cell) throw new Error(`${problem.id}: column ${col} needs ${n + 1} ${row} cells, more than the chart's counts over Θ (theory/79 §2.2, theory/101 §4)`);
        cellOfSig.set(x, cell);
      }
    }
    methods.forEach((m) => {
      // an answer cell takes no gesture until the decision on the value it is written from is
      // committed, then the committed outcome's (theory/79 §2.2, (ii)'s leak test)
      // A decision that itself waits on the cell's step (through deps or after) comes later and is not
      // the decision on the value the cell is written from: an edge to it would close a cycle and leave
      // the method with no execution (durations review 2, D5)
      const bySig = new Map(m.steps.map((x) => [x.sig, x]));
      const waitsOn = (from: string, on: string): boolean => {
        const seen = new Set<string>(), todo = [from];
        while (todo.length) {
          const x = todo.pop()!;
          if (x === on) return true;
          if (seen.has(x)) continue;
          seen.add(x);
          const y = bySig.get(x);
          if (y) todo.push(...y.deps, ...y.after);
        }
        return false;
      };
      for (const st of m.steps) {
        const c = chart.cells.find((x) => x.id === cellOfSig.get(st.sig));
        if (c?.row !== "answer") continue;
        for (const d of m.steps) if (d.kind === "decision" && d.deps.some((x) => st.deps.includes(x)) && !st.deps.includes(d.sig) && !st.after.includes(d.sig) && !waitsOn(d.sig, st.sig)) st.after.push(d.sig);
      }
    });
  }
  // every method can be carried out: its steps, waiting on deps and after, order with no cycle (note 44:
  // an item with no payable execution has no L; durations review 2, D5)
  for (const m of methods) {
    const done = new Set<string>();
    for (let grew = true; grew;) {
      grew = false;
      for (const st of m.steps) if (!done.has(st.sig) && readyIn(m.steps, (x) => done.has(x), st)) { done.add(st.sig); grew = true; }
    }
    if (done.size < m.steps.length) throw new Error(`${problem.id}/${m.method}: ${m.steps.length - done.size} steps wait on each other in a cycle, so the method can never be completed`);
  }
  // a component of a product a step reads (a digit of a number written into the chart, step:s1#0) is
  // its own carrier once the product is committed, as a given's component is (§7.18 rules 7a, 10)
  const productParts = new Map<string, (number | string)[]>();
  for (const s of steps.values()) for (const i of readsOf(s)) {
    const m = new RegExp(`^product:(.+)#(${PART})$`).exec(i);
    if (!m || !steps.has(m[1])) continue;
    productParts.set(m[1], [...new Set([...(productParts.get(m[1]) ?? []), partKey(m[2])])].sort(partOrder));
  }
  // the rules whose products a step reads by component, and the components of a value (an act's product)
  const partRules = new Set([...productParts.keys()].map((sig) => steps.get(sig)!.rule));
  const actParts = (v: string): [number | string, unknown][] => {
    const out: [number | string, unknown][] = [];
    const val = JSON.parse(v) as unknown;
    for (let i = 0; ; i++) { const p = componentOf(val, i); if (p === undefined) break; out.push([i, p]); }
    // the points of a construction that makes several, by name (a later step reads one as `…#X`)
    const pts = val !== null && typeof val === "object" && !Array.isArray(val) ? (val as { points?: unknown }).points : undefined;
    if (pts !== null && typeof pts === "object" && !Array.isArray(pts)) for (const k of Object.keys(pts)) out.push([k, componentOf(val, k)]);
    return out;
  };
  const productTemplate = new Map<string, string>();
  for (const s of steps.values()) {
    // a product the chart places in a cell sits on the cell (theory/79 §2); place_of is the authority
    const inCell = cellOfSig.has(s.sig) && !cellOfSig.get(s.sig)!.startsWith("row:");
    const c = inCell ? "chart-cell" : kit.productCarrier(tr.types[s.rule].template, s);
    if (!published.has(c)) throw new Error(`${problem.id}: ${s.rule}'s result sits on ${c}, which is not a published carrier (§7.18 rule 6)`);
    productTemplate.set(s.sig, c);
  }
  // a typed value the kit did not list is still a response of the field's language, and wrong
  const sizeAt = (s: CState, sig: string) => { const xs = sizes.get(sig)!; return (xs.find((x) => s.alive.includes(x.method)) ?? xs[0]).size; };
  const listedAt = (s: CState, sig: string) => { const xs = listedOf.get(sig)!; return (xs.find((x) => s.alive.includes(x.method)) ?? xs[0]).listed; };
  const inLanguage = (s: CState, sig: string, v: string) => listedAt(s, sig).includes(v) || (sizeAt(s, sig) > listedAt(s, sig).length && (languages.get(sig)!.member?.(v) ?? true));
  // the listed wrong response that stands for the unlisted ones in the guess-rate count (rule 11)
  const weightOf = (s: CState, sig: string, v: string) => {
    const rs = listedAt(s, sig), rest = sizeAt(s, sig) - rs.length;
    return rest > 0 && v === rs.find((r) => r !== rightOf.get(sig)) ? 1 + rest : 1;
  };

  // a supposition's scope closes when its argument reaches its contradiction: the stored last step, or a
  // right act made validly in the scope that gives the same (any valid derivation passes)
  const closedBy = (s: CState, o: CompiledStep) => o.opens!.absurd in s.done || s.acts.some((x, k) => x.scope === o.sig && x.ok && actProduct(x) === steps.get(o.opens!.absurd)!.result && validCarrier(s, `act:${k}`));
  const current = (s: CState) => (openOf.size ? currentScope(openOf.values(), (x) => x in s.done, (o) => closedBy(s, o)) : "");
  const enabled = (s: CState): CompiledStep[] => {
    const out: CompiledStep[] = [];
    const cur = current(s);
    for (const m of methods) {
      if (!s.alive.includes(m.method)) continue;
      for (const st of m.steps) if (st.scope === cur && !(st.sig in s.done) && st.deps.every((d) => d in s.done) && st.after.every((d) => d in s.done) && !out.some((o) => o.sig === st.sig)) out.push(st);
    }
    return out;
  };

  const rules = [...new Set([...steps.values()].map((s) => s.rule))].sort();
  const maxDeps = Math.max(1, ...[...steps.values()].map((s) => s.deps.length));

  // The acts on every legal binding (theory/69 §4). A template whose pick binds `ports` takes any legal
  // group of visible carriers (rule 1): its act is (step type, binding, response), never a trace step.
  // The verdict uses the traces (rule 2): the act is right exactly when it equals an enabled step of a
  // method still alive. A wrong act sets the product it expresses (rule 3) and is tried at the site its
  // type and binding name. A template whose pick binds `one` carrier is decoded by its drop target, the
  // place a step fills (a chart cell, an answer slot), so its act still names that step.
  const lawOf = (rule: string) => tr.conventions?.laws?.[tr.types[rule].template];
  const byPorts = new Set(rules.filter((r) => lawOf(r)?.pick.binds === "ports"));
  const ordered = (rule: string) => lawOf(rule)?.pick.order === "ordered";
  for (const r of byPorts) {
    const p = opts.ports?.[r];
    if (!p) throw new Error(`${problem.id}: ${r}'s template ${tr.types[r].template} picks by ports, but no port declaration was given for ${r} (note 69 §5)`);
    if (!opts.sortOf) throw new Error(`${problem.id}: ${r} picks by ports, but no sorts were given for the item's values (note 69 §4 rule 1)`);
    // one reading of each law: a ports law that states no order is refused, never defaulted (tool review 5, I5-1)
    if (!ordered(r)) throw new Error(`${problem.id}: ${r}'s template ${tr.types[r].template} picks by ports, but the record's law states no order (pick.order), so no reading of its group is published (note 104)`);
    if (ordered(r) && !opts.reading) throw new Error(`${problem.id}: ${r}'s pick is ordered, but no published reading was given (note 104)`);
    if (ordered(r) && mixedSigs(p).length) throw new Error(`${problem.id}: ${r} has a mixed signature, where no ordered reading is stated (note 104 §1)`);
  }
  // A template whose pick binds one carrier names a stored step by where the piece is dropped, and only a
  // stored step has a place reserved. Its act off the stored steps names its inputs instead, as a ports act
  // does: the carriers picked, read in the production's order on its own ports (productions.py `ports`),
  // and the act is judged by its rule on them (decision 2026-12-01 "Items are playgrounds", rule 2: no mode
  // refuses a move). Its product sits off the chart, on its type's product carrier. A rule whose ports mix
  // sorts has no ordered reading (note 104 §1), so its acts stay at the stored steps.
  const freeOne = new Set(opts.rules && opts.reading ? rules.filter((r) => !byPorts.has(r) && opts.ports?.[r] && !mixedSigs(opts.ports[r]).length) : []);
  const inOrder = (rule: string) => !byPorts.has(rule) || ordered(rule);
  // the most commits one commit can consume (the route search's pruning bound, checked there): a stored
  // step's inputs, or an act's binding off the stored steps, which its ports bound (an unbounded run or
  // extras bound it only by the commits before it, fewer than the move cap)
  const capOf = (rule: string) => {
    if (!byPorts.has(rule) && !freeOne.has(rule)) return maxDeps;
    const p = opts.ports![rule];
    const ports = p.extras !== null ? Infinity : Math.max(...p.sigs.map((toks) => toks.reduce((a, t) => a + (t[3] ?? Infinity), 0)));
    return Math.max(maxDeps, Math.min(ports, Math.max(...methods.map((m) => m.steps.length)) - 1));
  };
  const bindOf = (st: CompiledStep) => (byPorts.has(st.rule) ? bindingKey(st.inputs, ordered(st.rule)) : st.key!);
  // a carrier's value, canonical: a given, a component a step reads, a product or its part, a wrong product
  // a committed step's value: a supposition's is the fact supposed while its argument runs, and the
  // negation once the argument has reached its contradiction (note 51 N3)
  const doneVal = (s: CState, sig: string): string => { const o = openOf.get(sig); return o && closedBy(s, o) ? o.opens!.negation : s.done[sig]; };
  const valueOf = (s: CState, id: string): string | undefined => {
    const g = /^given:([^#]+)$/.exec(id);
    if (g) return g[1] in problem.givens ? canon(problem.givens[g[1]]) : undefined;
    if (components.has(id)) return canon(components.get(id));
    const f = new RegExp(`^fig(\\d+):([^#]+)(?:#(${PART}))?$`).exec(id);
    if (f) {
      const v = figureOf.get(Number(f[1]))?.[f[2]];
      const part = v === undefined || f[3] === undefined ? v : componentOf(v, partKey(f[3]));
      return part === undefined ? undefined : canon(part);
    }
    const w = new RegExp(`^act:(\\d+)(?:#(${PART}))?$`).exec(id);
    if (w) {
      const x = s.acts[Number(w[1])], v = x ? actProduct(x) : undefined;
      if (v === undefined || w[2] === undefined) return v;
      // a component of an act's product, where its rule's products are read by component (actParts)
      if (!partRules.has(x!.rule)) return undefined;
      const part = componentOf(JSON.parse(v), partKey(w[2]));
      return part === undefined ? undefined : canon(part);
    }
    const p = new RegExp(`^product:(.+?)(?:#(${PART}))?$`).exec(id);
    if (!p) return undefined;
    // a product id may itself end in "#k" only through its part; the sig never does
    const sig = p[1] in s.done ? p[1] : undefined, k = p[2];
    if (sig === undefined) return id.slice(8) in s.done ? doneVal(s, id.slice(8)) : undefined;
    if (k === undefined) return doneVal(s, sig);
    if (!productParts.get(sig)?.includes(partKey(k))) return undefined;
    const part = componentOf(JSON.parse(doneVal(s, sig)), partKey(k));
    return part === undefined ? undefined : canon(part);
  };
  const sortOf = (v: string): Sorted | undefined => opts.sortOf?.(v) ?? opts.rules?.sorts(JSON.parse(v));
  // a step type's language where an act is not on an enabled step's binding: every response its steps
  // list, and the typed values any of their fields takes
  const stepsOf = new Map(rules.map((r) => [r, [...steps.values()].filter((x) => x.rule === r)]));
  const ruleListed = new Map(rules.map((r) => [r, [...new Set(stepsOf.get(r)!.flatMap((x) => responses.get(x.sig)!))]]));
  const ruleSize = new Map(rules.map((r) => [r, Math.max(...stepsOf.get(r)!.flatMap((x) => sizes.get(x.sig)!.map((y) => y.size)))]));
  const inRuleLanguage = (rule: string, v: string) => ruleListed.get(rule)!.includes(v) || (ruleSize.get(rule)! > ruleListed.get(rule)!.length && stepsOf.get(rule)!.some((x) => languages.get(x.sig)!.member?.(v) ?? true));
  // the product a wrong act sets: the response's product at a step on the act's binding, else the
  // response itself where the kit's responses are their own products (kit.product absent)
  const productOfAct = (rule: string, bind: string, response: string): string | undefined => {
    const st = stepsOf.get(rule)!.find((x) => bindOf(x) === bind);
    if (st) return productOf.get(st.sig)!.has(response) ? productOf.get(st.sig)!.get(response) : kit.product ? kit.product(tr.types[rule].template, st, response, occurs.get(st.sig)![0]) : response;
    return kit.product ? undefined : response;
  };
  const actProduct = (x: CState["acts"][number]) => productOfAct(x.rule, x.bind, x.response);
  // the carrier a wrong act's product sits on off the chart: its step type's product carrier
  const wrongCarrier = new Map(rules.map((r) => {
    const c = kit.productCarrier(tr.types[r].template, stepsOf.get(r)![0]);
    if (!published.has(c)) throw new Error(`${problem.id}: ${r}'s result sits on ${c}, which is not a published carrier (§7.18 rule 6)`);
    return [r, c];
  }));
  // the enabled steps an act equals (rule 2), the first where two methods take equal acts
  const matchOf = (s: CState, rule: string, bind: string, response: string) => enabled(s).find((st) => st.rule === rule && bindOf(st) === bind && rightOf.get(st.sig) === response);
  const enabledOn = (s: CState, rule: string, bind: string) => enabled(s).find((st) => st.rule === rule && bindOf(st) === bind);
  // a ports act's carriers, where its binding is a legal group of visible carriers (rule 1)
  const legalIds = (s: CState, rule: string, bind: string): string[] | undefined => {
    const ids = bindingOf(bind);
    // a step type that takes no input (a method choice, Book I's plan: ports [[]]) is acted on the empty group
    if (ids && !ids.length) return opts.ports?.[rule]?.sigs.some((sig) => sig.length === 0) ? ids : undefined;
    if (!ids?.length) return undefined;
    // a group is of carriers on the display (a supposition's argument sees only its own scope's)
    const shown = new Set(display(s).map((c) => c.id));
    if (!ids.every((i) => shown.has(i))) return undefined;
    const vals = ids.map((i) => valueOf(s, i));
    if (vals.some((v) => v === undefined)) return undefined;
    // a value the compiler was given no sort for (a typed wrong product) is bound at no port
    const sorted = vals.map((v) => sortOf(v!));
    if (sorted.some((x) => x === undefined)) return undefined;
    const p = opts.ports![rule];
    return (inOrder(rule) ? legalOrdered(p, ids, sorted as Sorted[], opts.reading!, sortedAt(s)) : legalSet(p, ids, sorted as Sorted[])) ? ids : undefined;
  };
  // the legal groups on the display (rule 4): counted by sort where each carrier is in one sort (as
  // grade 4's tools/bindings.py counts them), else by bindings.countFree
  const sortedAt = (s: CState) => display(s).map((c) => { const v = valueOf(s, c.id); return v === undefined ? [] : sortOf(v) ?? []; });
  // a count past the largest double is held at the largest double, a lower bound on it: m is then a
  // lower bound, so a/m bounds the guess rate from above and 1 - a/m the evidence from below, the
  // direction every gate needs, and no Infinity reaches them (tool review 8, R8-1; decision 2026-12-02
  // "A count past the largest double is held at it")
  const big = (n: number) => (Number.isFinite(n) ? n : Number.MAX_VALUE);
  const groupsAt = (s: CState, rule: string): number => big(countGroups(s, rule));
  const countGroups = (s: CState, rule: string): number => {
    const sorted = sortedAt(s);
    const p = opts.ports![rule];
    // a free reading is counted by countFree on any display: countOrdered's partitions of the single
    // ports are a Bell-number loop with nothing to cap (tool review 7, R7-2)
    if (freeReading(opts.reading!)) return countFree(p, sorted, opts.reading!);
    if (sorted.every((x) => x.length <= 1)) {
      const sc: Record<string, number> = {};
      for (const x of sorted) if (x.length) sc[x[0][0]] = (sc[x[0][0]] ?? 0) + 1;
      return inOrder(rule) ? countOrdered(p, sc, opts.reading!) : countSet(p, sc);
    }
    // a carrier in two sorts under a reading with caps: no count is written, and the compile refused it
    throw new Error(`${problem.id}: ${rule}'s display has a carrier in two sorts under a reading with caps (theory/69 §4 rule 4)`);
  };
  const isPorts = (rule: string, m: Move) => (byPorts.has(rule) || freeOne.has(rule)) && String(m.args[0]).startsWith("@");
  const stepOfMove = (s: CState, rule: string, m: Move) => (isPorts(rule, m) ? matchOf(s, rule, String(m.args[0]), String(m.args[1])) : steps.get(S(m)));
  const traceAct = (s: CState, rule: string, m: Move) => { const st = stepOfMove(s, rule, m); return !!st && st.rule === rule && String(m.args[1]) === rightOf.get(st.sig) && enabled(s).some((x) => x.sig === st.sig); };
  // an act is right when it is a stored step, or when its production gives its product on the act's actual
  // inputs (decision 2026-12-01 "Items are playgrounds, not replays of one stored method", rule 2)
  const judged = (s: CState, rule: string, m: Move): "right" | "wrong" | "out" | undefined => {
    if (traceAct(s, rule, m)) return "right";
    if (!isPorts(rule, m) || !opts.rules) return "wrong";
    const bind = String(m.args[0]), p = productOfAct(rule, bind, String(m.args[1]));
    if (p === undefined) return "wrong";
    const inputs = bindingOf(bind)!.map((i) => { const v = valueOf(s, i); return v === undefined ? undefined : JSON.parse(v) as unknown; });
    return opts.rules.judge(rule, inputs, JSON.parse(p));
  };
  const rightAct = (s: CState, rule: string, m: Move) => judged(s, rule, m) === "right";
  const spec = (rule: string): MoveSpec<CState> => ({
    kind: rule,
    unit: rule,
    step: "commit",
    effects: ["product"],
    maxDeps: capOf(rule),
    mode: tr.types[rule].mode,
    template: tr.types[rule].template,
    // the acts the route search and the gates list: each enabled step's binding with every response its
    // template lists. A ports template takes every other legal group too (accepts); those are too many
    // to list (theory/69 §5: the gates run on this restricted space until the search has an evaluator)
    offers: (s) => {
      const out = new Map<string, Move>();
      for (const st of enabled(s)) if (st.rule === rule) for (const r of listedAt(s, st.sig)) out.set(`${bindOf(st)}\n${r}`, { kind: rule, args: [bindOf(st), r] });
      return [...out.values()];
    },
    accepts: (s, m) => {
      const r = String(m.args[1]);
      if (isPorts(rule, m)) {
        const bind = String(m.args[0]);
        if (!legalIds(s, rule, bind)) return false;
        const st = enabledOn(s, rule, bind);
        return st ? inLanguage(s, st.sig, r) : inRuleLanguage(rule, r);
      }
      return enabled(s).some((st) => st.sig === S(m) && st.rule === rule) && inLanguage(s, S(m), r);
    },
    // rule 4: m is the legal groups times the responses, a the accepted (binding, response) pairs
    counts: (s, m) => {
      if (!isPorts(rule, m)) return { m: sizeAt(s, S(m)), a: 1 };
      const st = enabledOn(s, rule, String(m.args[0])) ?? enabled(s).find((x) => x.rule === rule);
      const size = st ? sizeAt(s, st.sig) : ruleSize.get(rule)!;
      const groups = groupsAt(s, rule);
      const a = new Set(enabled(s).filter((x) => x.rule === rule).map((x) => `${bindOf(x)}\n${rightOf.get(x.sig)}`)).size;
      return { m: big(Math.max(groups, 1) * size), a };
    },
    weight: (s, m) => { const st = isPorts(rule, m) ? enabledOn(s, rule, String(m.args[0])) : steps.get(S(m)); return st ? weightOf(s, st.sig, String(m.args[1])) : 1; },
    apply: (s, m) => {
      const st = stepOfMove(s, rule, m);
      if (!st || !traceAct(s, rule, m)) {
        const inputs = isPorts(rule, m) ? bindingOf(String(m.args[0]))! : st!.inputs;
        const ok = rightAct(s, rule, m);
        return { state: { ...s, acts: [...s.acts, { rule, bind: String(m.args[0]), inputs, response: String(m.args[1]), ok, scope: current(s) }] }, effects: ok ? [{ kind: "product", unit: rule }] : [] };
      }
      const alive = s.alive.filter((x) => inMethod.get(x)!.has(st.sig));
      return { state: { item: s.item, done: { ...s.done, [st.sig]: st.result }, alive, acts: s.acts }, effects: [{ kind: "product", unit: rule }] };
    },
    verdict: (s, m) => { const j = judged(s, rule, m); return j === "right" ? { ok: true } : { ok: false, error: j === "out" ? "outside the rule's inputs" : "not the rule's result on these inputs" }; },
    deps: (s, m) => {
      if (!isPorts(rule, m)) return steps.get(S(m))!.deps;
      // a supposition also consumes what it carries into its argument (note 51 N1)
      const carried = stepOfMove(s, rule, m)?.opens ? stepOfMove(s, rule, m)!.deps.filter((x) => x in s.done) : [];
      // an item of a supposition's figure was made by the supposition's commit
      return [...new Set([...bindingOf(String(m.args[0]))!.flatMap((i) => (i.startsWith("product:") ? [i.slice(8).replace(new RegExp(`#${PART}$`), "")].filter((x) => x in s.done)
        : i.startsWith("act:") ? [i.replace(new RegExp(`#${PART}$`), "")] : /^fig\d+:/.test(i) ? [figOpen.get(Number(/^fig(\d+):/.exec(i)![1]))!] : [])), ...carried])];
    },
    products: (b, after, m) => {
      const st = stepOfMove(b, rule, m);
      if (st && st.sig in after.done && !(st.sig in b.done)) return [st.sig];
      return after.acts.length > b.acts.length ? [`act:${after.acts.length - 1}`] : [];
    },
    // the rule is part of the key: two rules can act on one binding with one response (test.even and
    // test.ends_0_or_5 on one digit, both false), and they are two moves. A stored step repeated in one
    // method (its sig's @k) is a second commit (§7.16 rule 4), so its occurrence is part of the key too:
    // without it the route search took the repeat for the first commit and never made it
    key: (s, m) => `${rule}:${m.args[0]}<-${m.args[1]}${/@\d+$/.exec(stepOfMove(s, rule, m)?.sig ?? "")?.[0] ?? ""}`,
    describe: (_s, m) => `${kit.typeName?.(rule) ?? rule}: ${m.args[1]}`,
    // the product the response sets, as the trace stores it (G10)
    result: (b, _a, m) => {
      const st = stepOfMove(b, rule, m), r = String(m.args[1]);
      const p = st && productOf.get(st.sig)?.has(r) ? productOf.get(st.sig)!.get(r) : productOfAct(rule, String(m.args[0]), r);
      return p === undefined ? "" : resultKey(JSON.parse(p));
    },
    operands: (_s, m) => (isPorts(rule, m) ? bindingOf(String(m.args[0]))! : steps.get(S(m))!.inputs), // a component a step reads is its own carrier (display)
    productCarrier: (b, after, m) => { const st = stepOfMove(b, rule, m); return st && st.sig in after.done && !(st.sig in b.done) ? `product:${st.sig}` : `act:${after.acts.length - 1}`; },
  });
  // a supposition opens a scope (note 51 N1): its step type's role is the scope's
  const role = (rule: string): Role => (opts.base.has(rule) ? "base" : opts.roles?.[rule] ?? (stepsOf.get(rule)!.some((x) => x.opens) ? "scope" : "execute"));
  const modules: SkillModule<CState>[] = rules.map((rule) => {
    const sp = spec(rule);
    return {
      unit: rule, role: role(rule), node: opts.node ?? "", moves: [sp], annotations: { commit: { goal: "", direction: "", why: "" } },
      oracle: (s: CState) => enabled(s).filter((st) => st.rule === rule).map((st) => ({ kind: rule, args: [bindOf(st), rightOf.get(st.sig)!] })),
    };
  });
  // the state audit G3 reads: each new product is a step of the rule that made it, read off the states
  const audit = (before: CState, after: CState) => Object.keys(after.done).filter((k) => !(k in before.done)).map((k) => ({ kind: "product", unit: steps.get(k)!.rule }));
  const catalog = new Catalog<CState>(modules.filter((m) => m.role === "base"), modules.filter((m) => m.role !== "base"), audit);

  // commits whose results no later step consumes (decisions followed only by `after` included)
  const leaves = (m: CompiledMethod) => m.steps.filter((s) => !m.steps.some((t) => t.deps.includes(s.sig))).length;
  // the direction names the move to make, "move this over here" (decision 2026-11-24 "Every problem
  // carries an annotated solution"; §7.16 rule 6, the step's rule applied to its inputs): what the
  // template's law picks, the step's inputs as their carriers show them, and where it drops, the right
  // response as its carrier shows it. Words are the carrier's face where the subject gives one.
  const words = (s: string) => s.replace(/[-_]/g, " ");
  // a record the carrier gives no face (a point with its position, a figure) is named by its carrier,
  // as a given record is, never spelled out as data
  const isRecord = (v: unknown) => v !== null && typeof v === "object" && (!Array.isArray(v) || v.some((x) => x !== null && typeof x === "object"));
  const said = (carrier: string | undefined, v: unknown) => {
    const f = carrier ? kit.face?.(carrier, v) : undefined;
    return f ?? (carrier && isRecord(v) ? `the ${words(carrier)}` : typeof v === "string" ? v : JSON.stringify(v));
  };
  // `by` is the step that reads it: a supposition is read as the fact supposed inside its argument and as
  // the negation outside it
  const inputSaid = (i: string, by?: CompiledStep): string => {
    const f = new RegExp(`^fig(\\d+):([^#]+)(?:#(${PART}))?$`).exec(i);
    if (f) {
      const v = figureOf.get(Number(f[1]))?.[f[2]], part = f[3] === undefined ? v : componentOf(v, partKey(f[3]));
      return said(f[3] === undefined ? figTemplate.get(`${f[1]}:${f[2]}`) : undefined, part);
    }
    const o = /^product:(.+)$/.exec(i) && openOf.get(i.slice(8));
    if (o && by && by.scope !== o.sig) return said(productTemplate.get(o.sig), JSON.parse(o.opens!.negation));
    const g = new RegExp(`^given:([^#]+)(?:#(${PART}))?$`).exec(i);
    if (g) {
      // a given that is not a value (a story sentence, a record) is named, not spelled out
      const v = g[2] !== undefined ? components.get(i) : problem.givens[g[1]], c = givenTemplate.get(g[2] !== undefined ? `${g[1]}#${g[2]}` : g[1]);
      const f = c ? kit.face?.(c, v) : undefined;
      return f ?? (v !== null && typeof v === "object" && !Array.isArray(v) ? `the ${words(g[1])}` : said(c, v));
    }
    const p = new RegExp(`^product:(.+?)(?:#(${PART}))?$`).exec(i)!, st = steps.get(p[1]);
    const v = st ? JSON.parse(st.result) as unknown : undefined;
    // a list's element, or a point a construction made (…#X); a fact of a result is said as the result
    return said(productTemplate.get(p[1]), p[2] !== undefined && (Array.isArray(v) || !/^\d+$/.test(p[2])) ? componentOf(v, partKey(p[2])) : v);
  };
  const list = (xs: string[]) => xs.length <= 1 ? (xs[0] ?? "") : `${xs.slice(0, -1).join(", ")} and ${xs[xs.length - 1]}`;
  // a typed entry as the field's declared parse reads it, inverted: what the player types
  const typed = (template: string, v: unknown): string => {
    const parse = tr.conventions?.field_templates?.[template]?.parse ?? "", xs = Array.isArray(v) ? v.map((x) => typeof x === "string" ? x : JSON.stringify(x)) : undefined;
    if (!xs) return typeof v === "string" ? v : JSON.stringify(v);
    if (/lowest place first/.test(parse)) return [...xs].reverse().join("");
    if (parse === "[n, d]") return `${xs[0]}/${xs[1]}`;
    if (parse === "[n, unit]") return `${xs[0]} ${xs[1]}`;
    return list(xs);
  };
  // a response is the template's language: a JSON value for a field or a number drag, a kit's own id
  // (a card, a chip) otherwise, which its carrier's face names
  const responseValue = (r: string): unknown => { try { return JSON.parse(r) as unknown; } catch { return r; } };
  const directionOf = (st: CompiledStep): string => {
    const template = tr.types[st.rule].template, law = tr.conventions?.laws?.[template], right = responseValue(rightOf.get(st.sig)!);
    const operands = list(st.inputs.map((i) => inputSaid(i, st)).filter((x, k, xs) => !x.startsWith("the ") || xs.indexOf(x) === k)) || "the givens"; // a named given once
    // a row, board or field drawn per step type (several of one template in the item) is named by the
    // type's words (TemplateKit.typeName; C2, and theory/69 §4 for a field)
    const own = new Set([...steps.values()].filter((x) => tr.types[x.rule]?.template === template).map((x) => x.rule)).size > 1 ? kit.typeName?.(st.rule) : undefined;
    if (!law?.drop) return `Pick ${operands}, then type ${typed(template, right)} in the ${law?.pick.binds === "ports" && own ? `"${own}" ` : ""}${words(template)}.`;
    const resp = said(productTemplate.get(st.sig), right);
    if (law.pick.binds === "one") {
      // a card picked from the palette or the tool tray is named as its card shows it (ItemView's
      // proposition-card and tool-card): by the card's name, the face's words before a colon
      const card = law.pick.state === "palette" || law.pick.state === "tools" ? kit.face?.(law.pick.state === "tools" ? "tool-card" : "proposition-card", right) : undefined;
      // a point placed from the tray's point-maker (drop among the figure's places): the place is said by
      // the drawn objects the trace's point lies on, never by its coordinates
      if (law.drop.among === "places") {
        const r = JSON.parse(st.result) as { on?: unknown[] };
        const on = (Array.isArray(r?.on) ? r.on : []).map((o) => said("line", o));
        const where = on.length >= 2 ? `where ${on[0]} meets ${on[1]}` : on.length === 1 ? `its place on ${on[0]}` : "its place on the figure";
        return `Drag the point tile to ${where}, to mark ${said("point", r)}.`;
      }
      const what = law.pick.state === "tray" ? `the ${resp} tile` : card !== undefined ? `"${card.split(":")[0]}"` : resp;
      return `Drag ${what} onto ${law.drop.among === "operands" ? operands : law.drop.on === "chart-cell" ? "its cell in the chart" : `the empty ${words(law.drop.on)}`}.`;
    }
    // a chip is the response itself (an option, a supposition's relation): it is named by its own face
    if (law.drop.on === "relation-chip") return `Drag ${operands} onto "${said(law.drop.on, right)}".`;
    return `Drag ${operands} onto ${law.drop.on === "option-chip" ? `"${resp}"${own ? ` under "${own}"` : ""}` : `${resp} on the ${own ? `"${own}" ` : ""}${words(law.drop.among === "board" ? template : law.drop.on)}`}.`;
  };
  // the walk takes the trace's steps in the trace's order wherever the session offers them, and a step
  // the session holds back (an answer cell's after edge) waits until what it follows is committed: at each
  // point the earliest trace step whose deps and after are done (§7.16 rule 5; durations review 3)
  const routeOf = (m: CompiledMethod): CompiledStep[] => {
    const done = new Set<string>(), out: CompiledStep[] = [];
    while (out.length < m.steps.length) {
      const next = m.steps.find((st) => !done.has(st.sig) && readyIn(m.steps, (d) => done.has(d), st))!;
      done.add(next.sig);
      out.push(next);
    }
    return out;
  };
  const scriptOf = (m: CompiledMethod): ScriptStep[] => routeOf(m).map((st) => ({
    move: { kind: st.rule, args: [bindOf(st), rightOf.get(st.sig)!] } as Move,
    step: st.key!,
    instructional: true,
    goal: st.reason,          // rule 6: the step's reason
    direction: directionOf(st),
  }));
  const stepIndex = new Map([...steps.keys()].map((k, i) => [k, i]));
  const start: CState = { item: problem.id, done: {}, alive: methods.map((m) => m.method), acts: [] };
  // a number written into the chart takes the next free given row of its chart, in the order the player
  // writes them (a group's member's rows are its own: row:<k>~<member>)
  const atOf = (s: CState, sig: string) => {
    const c = cellOfSig.get(sig)!;
    if (!c.startsWith("row:")) return c;
    return `row:${Object.keys(s.done).filter((k) => cellOfSig.get(k) === c).indexOf(sig)}${c.slice(4)}`;
  };
  // What is visible in a scope: in the problem's own, its givens; in a supposition's, the supposition's
  // figure (made by its commit), the fact supposed and the facts it carries in. Then the products of the
  // scope's commits and the products of the acts made in it.
  const shownIn = (s: CState, scope: string): Carrier[] => [
    ...(scope === "" ? [
      ...Object.entries(problem.givens).map(([k, v]) => ({ id: `given:${k}`, template: givenTemplate.get(k)!, value: canon(v), origin: `given:${k}` })),
      ...[...components].map(([id, v]) => ({ id, template: givenTemplate.get(id.slice(6))!, value: typeof v === "number" || typeof v === "string" ? v : canon(v), origin: id })),
    ] : (() => {
      const o = openOf.get(scope)!, parent = shownIn(s, o.scope);
      return [
        ...Object.entries(o.opens!.figure).map(([name, v]) => ({ id: `fig${o.opens!.n}:${name}`, template: figTemplate.get(`${o.opens!.n}:${name}`)!, value: canon(v), origin: `product:${scope}` })),
        ...parent.filter((c) => c.id === `product:${scope}`),
        ...parent.filter((c) => o.opens!.carried.includes(c.id)),
      ];
    })()),
    // a supposition argued out stands in its scope with the contradiction its argument reached, the reason
    // for its negation (G12: the contradiction's commit has its product on the display after it)
    ...concludedIn(s, scope).flatMap(({ by }): Carrier[] => by.startsWith("act:") ? [] : [{ id: by, template: productTemplate.get(by.slice(8))!, value: shown(s.done[by.slice(8)]), origin: by }]),
    ...Object.keys(s.done).filter((sig) => steps.get(sig)!.scope === scope).flatMap((sig) => { const v = doneVal(s, sig); return [
      { id: `product:${sig}`, template: productTemplate.get(sig)!, value: shown(v), origin: `product:${sig}`, ...(cellOfSig.has(sig) ? { at: atOf(s, sig) } : {}) },
      ...(productParts.get(sig) ?? []).map((k) => {
        const part = componentOf(JSON.parse(v), k);
        return { id: `product:${sig}#${k}`, template: productTemplate.get(sig)!, value: typeof part === "number" || typeof part === "string" ? part : canon(part), origin: `product:${sig}` };
      }),
    ]; }),
    // a wrong act's product (theory/69 §4 rule 3), on its type's product carrier: in the chart cell of a
    // step on the same binding, as a correct product would be, else off the chart
    ...s.acts.flatMap((x, k) => {
      const v = actProduct(x);
      if (v === undefined || (x.scope !== scope && !concludedIn(s, scope).some((c) => c.by === `act:${k}`))) return [];
      const st = stepsOf.get(x.rule)!.find((y) => bindOf(y) === x.bind), cell = st ? cellOfSig.get(st.sig) : undefined;
      const inCell = cell !== undefined && !cell.startsWith("row:");
      const id = `act:${k}`, template = inCell ? "chart-cell" : wrongCarrier.get(x.rule)!;
      // an act's product is read by component as the stored products of its rule are (productParts): each
      // component its own carrier, so a number the player split is digits they can act on
      const parts = partRules.has(x.rule) ? actParts(v) : [];
      return [{ id, template, value: shown(v), origin: `product:${id}`, ...(inCell ? { at: cell } : {}) },
        ...parts.map(([i, part]) => ({ id: `${id}#${i}`, template, value: typeof part === "number" || typeof part === "string" ? part : canon(part), origin: `product:${id}` }))];
    }),
  ];
  const display = (s: CState): Carrier[] => shownIn(s, current(s));
  // the suppositions of a scope whose arguments are done: each one's carrier and the carrier of the
  // contradiction that closed it (the stored last step, else the first right act that gave the same)
  function concludedIn(s: CState, scope: string): { carrier: string; by: string }[] {
    return [...openOf.values()].filter((o) => o.scope === scope && o.sig in s.done && closedBy(s, o)).map((o) => {
      if (o.opens!.absurd in s.done) return { carrier: `product:${o.sig}`, by: `product:${o.opens!.absurd}` };
      const k = s.acts.findIndex((x, j) => x.scope === o.sig && x.ok && actProduct(x) === steps.get(o.opens!.absurd)!.result && validCarrier(s, `act:${j}`));
      return { carrier: `product:${o.sig}`, by: `act:${k}` };
    });
  }
  // The end state (decision 2026-12-01 "Items are playgrounds, not replays of one stored method", rule 3): the
  // item is solved when, for some stored method, each of its answers (the steps nothing else reads) is held by
  // a carrier made validly: a stored step's product (made only on its own inputs), or a right act whose inputs
  // are all valid carriers, back to the givens, holding the same value. Any valid route passes, stored or not;
  // acts off the answer's derivation are not judged. On a failed state, `faulty` names the units of the wrong
  // acts the standing answer attempts were made from, and `missing` the units every stored method uses that
  // no stored step or right act shows (the forced units, note 25 "K(q)", over the stored methods).
  // a method's answers are the steps nothing else in that method reads: a step another method reads further
  // (one method's last test, which another joins with a second) is still this method's answer
  const sinksOf = methods.map((m) => { const consumed = new Set(m.steps.flatMap((x) => [...x.deps, ...x.after])); return m.steps.filter((x) => !consumed.has(x.sig)); });
  // a stored step is that method's step only after the decisions the method makes it follow (`after`): a step
  // two methods share, made under the other method's decision, does not answer for this one (the round-down
  // candidate a halfway check computes first is not the next-digit method's answer without its decision)
  const orderOf = methods.map((m) => m.steps.filter((x) => x.after.length));
  const sinkRules = new Set(sinksOf.flat().map((x) => x.rule));
  const forced = rules.filter((r) => methods.every((m) => m.steps.some((x) => x.rule === r)));
  // an act's inputs are carriers that stood before it, so the recursion ends at the givens
  const validCarrier = (s: CState, id: string): boolean => {
    if (id.startsWith("given:") || id.startsWith("product:")) return true;
    const a = new RegExp(`^act:(\\d+)(#${PART})?$`).exec(id), x = a ? s.acts[Number(a[1])] : undefined;
    return !!x && x.ok && x.inputs.every((i) => validCarrier(s, i));
  };
  const wrongBehind = (s: CState, id: string, out: Set<string>, seen = new Set<string>()) => {
    const a = /^act:(\d+)$/.exec(id);
    if (!a || seen.has(id)) return;
    seen.add(id);
    const x = s.acts[Number(a[1])];
    if (!x) return;
    if (!x.ok) out.add(x.rule);
    for (const i of x.inputs) wrongBehind(s, i, out, seen);
  };
  const endState = (s: CState): { ok: boolean; error?: string; faulty: string[]; missing: string[] } => {
    const free = s.acts.map((x, k) => ({ x, k, v: actProduct(x) })).filter((y) => y.x.ok && y.v !== undefined && validCarrier(s, `act:${y.k}`));
    for (const [mi, sinks] of sinksOf.entries()) {
      const decided = (a: string) => a in s.done || free.some((f) => f.x.rule === steps.get(a)!.rule && f.v === steps.get(a)!.result);
      if (!orderOf[mi].every((x) => !(x.sig in s.done) || x.after.every(decided))) continue;
      const used = new Set<number>();
      const held = sinks.every((st) => {
        if (st.sig in s.done) return true;
        const y = free.find((f) => !used.has(f.k) && f.x.rule === st.rule && f.v === st.result);
        if (y) used.add(y.k);
        return !!y;
      });
      if (held) return { ok: true, faulty: [], missing: [] };
    }
    const faulty = new Set<string>();
    s.acts.forEach((x, k) => { if (sinkRules.has(x.rule)) wrongBehind(s, `act:${k}`, faulty); });
    const shown = new Set([...Object.keys(s.done).map((k) => steps.get(k)!.rule), ...s.acts.filter((x) => x.ok).map((x) => x.rule)]);
    const missing = forced.filter((r) => !shown.has(r) && !faulty.has(r));
    const tried = s.acts.some((x) => sinkRules.has(x.rule));
    return { ok: false, error: tried ? "The answer is not right yet." : "There is no answer yet.", faulty: [...faulty], missing };
  };
  const item: Item<CState> = {
    id: problem.id,
    node: opts.node ?? "",
    claim: opts.claim ?? "",
    kind: "gate",
    prompt: opts.prompt,
    palette: rules.filter((r) => !opts.base.has(r)),
    budget: Math.max(...methods.map((m) => m.steps.length)),
    // where a response is not its product (Book I's cite: a card dropped on carriers), the carriers it is
    // dropped on are part of the answer: a given by its id, a product by the step of the method that made it
    // (theory/139 Rule 1)
    rightSteps: methods.map((m) => m.steps.map((x) => ({ rule: x.rule, response: rightOf.get(x.sig)!,
      ...(kit.product ? { on: x.inputs.map((i) => { const base = i.startsWith("product:") ? i.slice(8).replace(/#.*$/, "") : undefined; const k = base === undefined ? -1 : m.steps.findIndex((y) => y.sig === base); return k < 0 ? i : `made:${k}${i.slice(8 + base!.length)}`; }) } : {}) }))),
    givens: () => start,
    grade: (s) => (endState(s).ok ? { ok: true } : { ok: false, error: endState(s).error }),
    judge: (s) => endState(s),
    made: (s) => [
      ...Object.keys(s.done).map((sig) => ({ id: `product:${sig}`, rule: steps.get(sig)!.rule, inputs: steps.get(sig)!.inputs, value: doneVal(s, sig) })),
      ...s.acts.flatMap((x, k) => { const v = actProduct(x); return x.ok && v !== undefined && validCarrier(s, `act:${k}`) ? [{ id: `act:${k}`, rule: x.rule, inputs: x.inputs, value: v }] : []; }),
    ],
    goalLeaves: Math.max(...methods.map(leaves)),
    script: scriptOf(methods[0]),
    display,
    ...(kit.face ? { face: kit.face } : {}),
    ...(chart ? { layout: { chart, tray: fam?.tray?.map(canon) }, cellOf: (key: string) => {
      // a step key, or the binding of a step whose product has a cell
      const sig = sigOfKey.get(key) ?? [...steps.values()].find((x) => bindOf(x) === key && cellOfSig.has(x.sig))?.sig;
      const c = cellOfSig.get(sig ?? "");
      return c?.startsWith("row:") ? undefined : c;
    } } : {}),
    // the act on its actual inputs (theory/79 §2.2). On a step's own binding the inputs are the trace
    // step's, in bounds, and `run` on them is the step's result, so right is the response against it.
    // On any other binding the subject's bounds table runs the production (opts.table); where it says
    // the inputs are outside the bounds the act is unscored, and where it does not tabulate them the
    // item cannot grade the act, which is then unscored and marked ungraded
    gradeAct: (s, m) => {
      if (isPorts(m.kind, m)) {
        const bind = String(m.args[0]), r = String(m.args[1]);
        const inputs = bindingOf(bind)!.map((i) => { const v = valueOf(s, i); return v === undefined ? undefined : JSON.parse(v) as unknown; });
        const own = stepsOf.get(m.kind)!.filter((x) => bindOf(x) === bind);
        if (own.length && bindingOf(bind)!.every((i) => !i.startsWith("act:"))) return { inputs, right: own.some((x) => rightOf.get(x.sig) === r), unscored: false };
        if (opts.rules) { const j = judged(s, m.kind, m); return { inputs, right: j === "right", unscored: j === "out" || j === undefined, ...(j === undefined ? { ungraded: true } : {}) }; }
        const run = opts.table?.(m.kind, inputs);
        if (run === "out") return { inputs, right: false, unscored: true };
        if (run === undefined) return { inputs, right: false, unscored: true, ungraded: true };
        return { inputs, right: productOfAct(m.kind, bind, r) === run, unscored: false };
      }
      const st = steps.get(S(m))!;
      const inputs = st.inputs.map((i) => { const v = valueOf(s, i); return v === undefined ? undefined : JSON.parse(v) as unknown; });
      return { inputs, right: String(m.args[1]) === rightOf.get(st.sig), unscored: false };
    },
    // the listed acts, their effects and the grade depend only on the accepted commits: a wrong product is
    // bound by no listed act (the acts on other bindings are judged by accepts, never listed)
    // a supposition closed by an act off the stored steps changes what is offered, so it is part of the key
    stateKey: (s) => Object.keys(s.done).map((k) => stepIndex.get(k)!).sort((x, y) => x - y).join(",") +
      [...openOf.values()].filter((o) => o.sig in s.done && !(o.opens!.absurd in s.done) && closedBy(s, o)).map((o) => `|${stepIndex.get(o.sig)}`).join(""),
    ...(openOf.size ? { supposing: (s: CState) => {
      const cur = current(s);
      if (!cur) return undefined;
      let depth = 0;
      for (let o = openOf.get(cur); o; o = openOf.get(o.scope)) depth++;
      return { carrier: `product:${cur}`, depth };
    }, concluded: (s: CState) => concludedIn(s, current(s)) } : {}),
    family: problem.family,
    problem: problem.id,
  };
  // every value a carrier of the item can hold, canonical: its givens and the components its steps read,
  // each step's result and its read parts, and each listed response's product (a wrong act's), whose
  // sorts the compiler is given (opts.sortOf; compile_items.ts)
  const values = new Set<string>([...Object.values(problem.givens).map(canon), ...[...components.values()].map(canon)]);
  for (const st of steps.values()) {
    values.add(st.result);
    const v = JSON.parse(st.result) as unknown;
    for (const k of productParts.get(st.sig) ?? []) { const part = componentOf(v, k); if (part !== undefined) values.add(canon(part)); }
    for (const p of productOf.get(st.sig)!.values()) if (p !== undefined) values.add(p);
    // a supposition's carrier once closed, and the items of its figure
    if (st.opens) { values.add(st.opens.negation); for (const f of Object.values(st.opens.figure)) values.add(canon(f)); }
  }
  // every value of a trace carrier has its sort (compile_items.ts computes them); a trace step's own
  // binding is a legal group, so the pick decodes to its inputs (§7.18 rule 7(a))
  if (byPorts.size) {
    const s0: CState = { item: problem.id, done: {}, alive: methods.map((m) => m.method), acts: [] };
    for (const m of methods) {
      const s: CState = { ...s0, done: {} };
      for (const st of m.steps) {
        if (byPorts.has(st.rule)) {
          const vals = st.inputs.map((i) => valueOf(s, i));
          if (vals.some((v) => v === undefined)) throw new Error(`${problem.id}: ${st.sig} reads a carrier the display does not hold`);
          const sorted = vals.map((v) => sortOf(v!));
          const miss = vals.find((v, k) => sorted[k] === undefined);
          if (miss !== undefined) throw new Error(`${problem.id}: no sort was given for the value ${miss} (note 69 §4 rule 1)`);
          const p = opts.ports![st.rule];
          if (!(ordered(st.rule) ? legalOrdered(p, st.inputs, sorted as Sorted[], opts.reading!, sortedAt(s)) : legalSet(p, st.inputs, sorted as Sorted[])))
            throw new Error(`${problem.id}: ${st.rule} step ${st.sig}'s inputs are not a legal ${ordered(st.rule) ? "ordered group" : "set"} under its template's pick law, so no pick decodes to them (§7.18 rule 7(a); note 104)`);
        }
        s.done[st.sig] = st.result;
      }
    }
  }
  // how many commit sites the item has at most (theory/68 §5, theory/69 §4 rule 3): each step whose drop
  // target names it, and each legal binding of a ports type on the largest display, the one holding every
  // product of every method (the display only grows, and more carriers make more groups), counted exactly
  const full: CState = { item: problem.id, done: Object.fromEntries([...steps.values()].map((x) => [x.sig, x.result])), alive: methods.map((m) => m.method), acts: [] };
  // each supposition's argument has a display of its own: the largest is every product made, with that
  // argument and the ones it lies in still running
  const fulls = [full, ...[...openOf.values()].map((o): CState => {
    const running = new Set<string>();
    for (let x: CompiledStep | undefined = o; x; x = openOf.get(x.scope)) running.add(x.opens!.absurd);
    return { ...full, done: Object.fromEntries(Object.entries(full.done).filter(([sig]) => !running.has(sig))) };
  })];
  const fullSorted = byPorts.size ? fulls.flatMap(sortedAt) : [];
  // a carrier in two sorts is counted only under a free reading (bindings.countFree); a reading with caps
  // or unrepeated runs has no count written there, so the item is refused, never enumerated or bounded
  if (fullSorted.some((x) => x.length > 1) && !freeReading(opts.reading!))
    throw new Error(`${problem.id}: a carrier is in two sorts and the published reading has caps or unrepeated runs, for which no count of the legal groups is written (theory/69 §4 rule 4; bindings.countFree)`);
  // the display only grows, so the full display's count bounds every state's: where it and m (it times
  // the type's largest response set) are finite, every count the item makes is (R8-1)
  if (opts.sites === false) return { catalog, item, methods, values: [...values].sort(), sites: NaN };
  const sites = big([...steps.values()].filter((x) => !byPorts.has(x.rule)).length + [...byPorts].reduce((a, r) =>
    a + Math.max(...fulls.map((f) => groupsAt(f, r)), 1), 0)); // a signature with no ports is no pick, but the type still has its site (R7-3)
  return { catalog, item, methods, values: [...values].sort(), sites };
}

/** The admitted routes of a compiled item, read off the traces: each method's steps in every order
 *  its inputs allow. A route is a list of sigs. This is the route set rule 5 asks for; it is exact
 *  without a search because the item offers nothing else. */
export function linearExtensions(m: CompiledMethod, limit = 100_000): string[][] {
  const out: string[][] = [];
  const go = (done: Set<string>, acc: string[]) => {
    if (out.length >= limit) throw new Error(`${m.method}: more than ${limit} orders`);
    if (acc.length === m.steps.length) { out.push(acc); return; }
    for (const s of m.steps) if (!done.has(s.sig) && readyIn(m.steps, (d) => done.has(d), s)) go(new Set([...done, s.sig]), [...acc, s.sig]);
  };
  go(new Set(), []);
  return out;
}

/** One catalog for every compiled item of a subject: the game runs one CATALOG (audit T1, the game's
 *  content contract, game/src/content/load.ts). Each move kind's functions dispatch on the state's
 *  item to that item's own compiled spec, so what a commit offers and computes is exactly what the
 *  item's compiled catalog offers and computes; an item that has no step of a kind offers none of it.
 *  Static fields (role, mode, template, effects) are the step type's and must agree across items. */
export function mergeCatalogs(parts: Record<string, Catalog<CState>>): Catalog<CState> {
  const byUnit = new Map<string, SkillModule<CState>[]>();
  for (const cat of Object.values(parts)) for (const m of cat.modules.values()) byUnit.set(m.unit, [...(byUnit.get(m.unit) ?? []), m]);
  const of = (s: CState | undefined, unit: string) => (s && parts[s.item]?.modules.get(unit)) || undefined;
  const merged = [...byUnit.entries()].sort(([a], [b]) => a.localeCompare(b)).map(([unit, ms]): SkillModule<CState> => {
    const first = ms[0];
    for (const m of ms) if (m.role !== first.role) throw new Error(`${unit}: role ${m.role} in one item and ${first.role} in another`);
    const moves = first.moves.map((sp0): MoveSpec<CState> => {
      const all = ms.map((m) => m.moves.find((x) => x.kind === sp0.kind)!);
      // the gesture and template both come from the one translation record's entry for the step type
      // (compile_items.ts copies each item's types from it), so they agree by construction; the
      // template is compared as the witness that the entries are the same
      for (const sp of all) for (const k of ["template", "step", "menu", "concludes"] as const)
        if (sp[k] !== sp0[k]) throw new Error(`${sp0.kind}: ${k} differs between items (${String(sp[k])}, ${String(sp0[k])})`);
      const out: Record<string, unknown> = { ...sp0, maxDeps: Math.max(...all.map((x) => x.maxDeps)) };
      for (const [k, v] of Object.entries(sp0)) {
        if (typeof v !== "function") continue;
        const none = k === "offers" ? () => [] : k === "accepts" ? () => false : undefined;
        out[k] = (...a: unknown[]) => {
          const sp = of(a[0] as CState, unit)?.moves.find((x) => x.kind === sp0.kind) as unknown as Record<string, (...b: unknown[]) => unknown> | undefined;
          if (sp) return sp[k](...a);
          if (none) return none();
          throw new Error(`${sp0.kind}: no such move in item ${(a[0] as CState | undefined)?.item}`);
        };
      }
      return out as unknown as MoveSpec<CState>;
    });
    return {
      unit, role: first.role, node: first.node, moves, annotations: first.annotations,
      oracle: (s) => of(s, unit)?.oracle?.(s) ?? [],
    };
  });
  const audit = (before: CState, after: CState) => parts[after.item]?.audit?.(before, after) ?? [];
  return new Catalog<CState>(merged.filter((m) => m.role === "base"), merged.filter((m) => m.role !== "base"), audit);
}

/** A compiled item posed on its family's stored instances (Item.at, Item.answersOf).
 *  Each instance is a problem of its own, with stored, step-checked traces written by the subject's
 *  instances stage, compiled by compileItem like the bank problem: `seeds[k]` gives seed k's instance
 *  (seed 0 is the bank problem itself). Seeds past the stored ones wrap round them. The right
 *  decisions of a recognition item are its recognize steps' responses in every stored method of the
 *  posed instance, so a pattern remembered from one instance does not pass another (G4). */
export function posedFamily(item: Item<CState>, seeds: (() => Item<CState>)[], recognize: Set<string>, group?: (seeds: number[]) => Item<CState>): Item<CState> {
  const at = (seed: number): Item<CState> => (seed === 0 || !seeds.length ? self : seeds[(seed - 1) % seeds.length]());
  const self: Item<CState> = {
    ...item,
    at,
    stored: seeds.length,
    // every stored method's recognitions, not only the worked example's: a player may take any stored
    // method, and a pattern its recognitions share on every problem passes them all
    answersOf: (seed) => { const it = at(seed); return it.rightSteps
      ? it.rightSteps.map((m) => m.filter((x) => recognize.has(x.rule)).map((x) => `${x.rule}: ${x.response}${x.on ? ` on ${x.on.join(",")}` : ""}`).join("; ")).filter((x) => x).join(" / ")
      : it.script.filter((st) => recognize.has(st.move.kind)).map((st) => `${st.move.kind}: ${String(st.move.args[1])}`).join("; "); },
    ...(group ? { group: (ss: number[]) => {
      for (let n = ss.length; n >= 2; n--) {
        try { return { item: group(ss.slice(0, n)), seeds: ss.slice(0, n) }; } catch { /* too large to compile: one fewer */ }
      }
      return { item: at(ss[0] ?? 0), seeds: ss.slice(0, 1) };
    } } : {}),
  };
  return self;
}

/** n problems of one family posed side by side as one item (G14, the project lead 2026-12-01: a problem should be
 *  solvable only by knowing what to do). A single act with few responses (a yes-or-no decision is 1/2)
 *  cannot be made hard to guess by any drag design, and decoy pieces would leave the prompt unclear about
 *  which piece it asks of; asking it of n independent instances makes a guess pass with the product of
 *  their rates. Each member's givens and steps keep their names with the suffix ~k (k from 1), every
 *  reference is renamed alike, and the kit is asked about each step as its own problem's step, so the
 *  record's commits for the members serve unchanged. A member's i-th trace joins the others' i-th trace. */
export function together(ps: BankProblem[], kit: TemplateKit): { problem: BankProblem; kit: TemplateKit } {
  if (ps.length < 2) return { problem: ps[0], kit };
  const suf = (k: number) => `~${k + 1}`;
  const ref = (x: string, k: number) => {
    const m = new RegExp(`^(given|step):([^#]+)(#${PART})?$`).exec(x);
    if (m) return `${m[1]}:${m[2]}${suf(k)}${m[3] ?? ""}`;
    const r = /^read:([^:]+):(.+)$/.exec(x);
    return r ? `read:${r[1]}:${r[2]}${suf(k)}` : x;
  };
  const nT = Math.min(...ps.map((p) => p.traces.length));
  const problem: BankProblem = {
    ...ps[0], id: ps.map((p) => p.id).join("+"),
    givens: Object.fromEntries(ps.flatMap((p, k) => Object.entries(p.givens).map(([n, v]) => [`${n}${suf(k)}`, v]))),
    traces: Array.from({ length: nT }, (_, t) => ({
      ...ps[0].traces[t],
      steps: ps.flatMap((p, k) => p.traces[t].steps.map((st) => ({ ...st, id: `${st.id}${suf(k)}`, inputs: st.inputs.map((x) => ref(String(x), k)), ...(st.after ? { after: st.after.map((x) => ref(String(x), k)) } : {}) }))),
    })),
  };
  // a step inside a supposition is named by its path, the member's suffix on the supposition's id ("s4~2/s1")
  const member = (name: string): [number, string] => { const m = new RegExp(`^(.*?)~(\\d+)(#${PART}|/.*)?$`).exec(name); return m ? [Number(m[2]) - 1, m[1] + (m[3] ?? "")] : [0, name]; };
  const atOf = (at: StepAt): [BankProblem, StepAt] => { const [k, id] = member(at.id); return [ps[k], { problem: ps[k].id, trace: at.trace, id }]; };
  return {
    problem,
    kit: {
      ...kit,
      givenCarrier: (layout, name, v) => kit.givenCarrier(layout, member(name)[1], v),
      responses: (t, s, _g, at) => { const [p, a] = atOf(at); return kit.responses(t, s, p.givens, a); },
      ...(kit.product ? { product: (t: string, s: CompiledStep, r: string, at: StepAt) => { const [, a] = atOf(at); return kit.product!(t, s, r, a); } } : {}),
    },
  };
}

/** The member of a group (together) a renamed step or given id belongs to, 0-based; undefined for one problem. */
export function memberOf(id: string): number | undefined {
  const m = new RegExp(`~(\\d+)(#${PART})?$`).exec(id);
  return m ? Number(m[1]) - 1 : undefined;
}

/** A chart for n problems posed together: the one problem's chart once per member, its cells' ids
 *  suffixed as together suffixes the member's steps (each member's products go on its own chart). */
export function chartOf(chart: ChartLayout, n: number): ChartLayout {
  return { ...chart, cells: Array.from({ length: n }, (_, k) => chart.cells.map((c) => ({ ...c, id: `${c.id}~${k + 1}`, member: k }))).flat() };
}

/** Whether a group's step writes a number into its member's chart: as that member's own record says. */
export function writtenInOf(members: string[], writtenOf: (id: string) => string[][] | undefined) {
  return (at: { trace: number; id: string }) => {
    const k = memberOf(at.id);
    return k !== undefined && (writtenOf(members[k])?.[at.trace]?.includes(at.id.replace(/~\d+$/, "")) ?? false);
  };
}

/** Where a group's step is placed: its member's own place for the step's id within that member. */
export function placeIn(members: string[], placesOf: (id: string) => Record<string, [number, string, number]>[] | undefined) {
  return (at: { trace: number; id: string }) => {
    const k = memberOf(at.id);
    if (k === undefined) return undefined;
    return placesOf(members[k])?.[at.trace]?.[at.id.replace(/~\d+$/, "")];
  };
}
