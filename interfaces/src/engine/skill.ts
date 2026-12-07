// A skill's problems as items, each act judged by the skill's own rule (P, "A skill's problems" and step 5;
// interfaces/README.md, "Components work on any values"). Subject-free.
//
// A skill's problems are made for it by the subject's problems stage (content/<subject>/procedure/solved/,
// never a collected problem). Each problem is a page: the values it gives, laid out in their stated order,
// and the step it asks for (its worked solution's last step). An item poses one problem, or several side by
// side, on that page; nothing on it comes from the answer.
//
// Every step type the problems use has its component (content/<subject>/procedure/translation_types.json,
// the types stage): a template whose law picks the step's inputs from whatever is on the page and builds or
// chooses the response from the template's whole language (a field's tiles, a decision's options). So:
//
//   - an act is the player's pick of carriers, in order, with a response. No pick and no response is refused
//     for being wrong: the act stands, its product is shown on the page, and later acts may take it
//     (step 5 rule 1);
//   - the act is judged by the subject's rules on the values the picked carriers actually hold (Rules.judge,
//     procedure/construct.py judge over productions.py): right, wrong, or outside the rule's inputs;
//   - nothing is offered that depends on the answer: every component of the item is drawn from the start,
//     a decision's chips are the step type's options over all of the skill's problems, and a field takes any
//     value of its language (step 5 rules 2 and 3);
//   - the end state passes when, for each problem posed, an act of the asked step's rule was made, right on
//     its own inputs, from carriers that are themselves the page's or right acts back to the page, with the
//     inputs the problem asks the step to be done on, and the rule judges its response right on them. Any
//     route that gets there passes; the worked solution is only what the worked example walks.

import { bindingKey, bindingOf } from "./bindings";
import type { Judgement, Rules } from "./rules";
import { Catalog } from "./session";
import type { Draw } from "./skillfree";
import type { Carrier, Item, Move, MoveSpec, ScriptStep, SkillModule, TraceStep } from "./types";

/** One step type's component: its template, and for a choice the options its chips show. */
/** A step type's component: its template, a choice's options, and for a step of the base (a value taken as
 *  it is), `base`: it is an act only where a problem asks it; elsewhere its result stands where its input does. */
export type Component = { template: string; options?: unknown[]; base?: boolean };

/** One of a skill's problems as the problems stage stores it: the page's values and the worked solution,
 *  whose step `answer` is the step the problem asks for, or the steps where it asks several at once (one
 *  result: right only when every one is). `needs`: skills beyond the skill's own prerequisites that the
 *  problem uses (the game poses it only once they are learned). */
export type SkillProblem = { givens: Record<string, unknown>; steps: TraceStep[]; answer: string | string[]; needs?: string[] };

/** The steps a problem asks for: its one asked step, or each of several. */
export const answersOf = (q: Pick<SkillProblem, "answer">): string[] => (Array.isArray(q.answer) ? q.answer : q.answer === "" ? [] : [q.answer]);

/** A skill's item record (items.json, written by scripts/package_items.ts). Seeds are indices into
 *  `problems`; seed 0 is the worked example. */
export type SkillRecord = {
  node: string;
  prompt: string;
  problems: SkillProblem[];
  /** The step types the item offers: every one its problems' worked solutions use (the base `copy`, a value
   *  taken as it is, needs no act: a carrier is picked directly). */
  palette: string[];
  draw: Draw;
};

/** What the subject's kit says about carriers: the published carrier a given or a product sits on, and the
 *  words a carrier shows for a value. */
export type Kit = { carrier(name: string, value: unknown): string; product(template: string): string; face?(carrier: string, value: unknown): string | undefined };

export type Act = { rule: string; bind: string[]; response: string; verdict: Judgement };
/** A state: the posing it belongs to (its key in the posings) and the acts made, in order. */
export type SState = { posing: string; acts: Act[] };

const canon = (v: unknown) => JSON.stringify(v);
const parse = (r: string): unknown => { try { return JSON.parse(r); } catch { return r; } };
const scalar = (v: unknown) => typeof v === "number" || typeof v === "string" || typeof v === "boolean";
/** A value shown on a carrier: a number as it is, anything else as canonical JSON. */
const shown = (v: unknown): string | number => (typeof v === "number" ? v : canon(v));

/** One posing: problems side by side, their carriers and what each asks. */
type Posing = {
  key: string;
  problems: SkillProblem[];
  /** every carrier of the page, by id: its value, the problem it belongs to, and its published carrier */
  page: Map<string, { value: unknown; member: number; template: string }>;
  /** each step asked for: its rule, the values it is asked on, and the problem it belongs to */
  asks: { rule: string; inputs: unknown[]; member: number }[];
  script: ScriptStep[];
  budget: number;
};

/** The subject's catalog and its posings: one spec per step type, each dispatching on the state's posing. */
export class SkillBook {
  private readonly posings = new Map<string, Posing>();
  readonly catalog: Catalog<SState>;

  constructor(readonly components: Record<string, Component>, readonly rules: Rules | undefined, readonly kit: Kit) {
    const modules: SkillModule<SState>[] = Object.keys(components).sort().map((rule) => ({
      unit: rule, role: "execute", node: rule, moves: [this.spec(rule)], annotations: {},
    }));
    this.catalog = new Catalog<SState>([], modules);
  }

  /** The value a carrier holds in a state: a page carrier's, an act's product, or a part of either. */
  valueOf(s: SState, id: string): unknown {
    const p = this.posings.get(s.posing)!;
    const at = p.page.get(id);
    if (at) return at.value;
    const m = /^act:(\d+)(?:#(\d+))?$/.exec(id);
    if (!m) return undefined;
    const a = s.acts[Number(m[1])];
    if (!a) return undefined;
    const v = parse(a.response);
    return m[2] === undefined ? v : Array.isArray(v) ? v[Number(m[2])] : undefined;
  }

  /** Whether a carrier stands on the page in s: a page carrier, or an act made before (or a part of one). */
  private stands(s: SState, id: string): boolean {
    if (this.posings.get(s.posing)!.page.has(id)) return true;
    const m = /^act:(\d+)(?:#(\d+))?$/.exec(id);
    if (!m || Number(m[1]) >= s.acts.length) return false;
    if (m[2] === undefined) return true;
    const v = parse(s.acts[Number(m[1])].response);
    return Array.isArray(v) && Number(m[2]) < v.length;
  }

  /** An act's judgement by the subject's rules on the values its carriers hold. */
  private judged(s: SState, rule: string, bind: string[], response: string): Judgement {
    if (!this.rules) return "out";
    return this.rules.judge(rule, bind.map((id) => this.valueOf(s, id)), parse(response)) ?? "out";
  }

  /** Whether a response is in the component's language: a choice's options, or any value a field builds. */
  private inLanguage(rule: string, response: string): boolean {
    const c = this.components[rule];
    let v: unknown;
    try { v = JSON.parse(response); } catch { return false; }
    if (c.options) return c.options.some((o) => canon(o) === canon(v));
    return v !== null && v !== "";
  }

  private spec(rule: string): MoveSpec<SState> {
    const c = this.components[rule];
    return {
      kind: rule,
      unit: rule,
      step: "act",
      effects: ["product"],
      maxDeps: 8,
      mode: "drag",
      template: c.template,
      vocabulary: vocabulary(c),
      // the acts are every pick of the page's carriers with every response of the language: too many to list
      // for a field; a choice lists its options on the pick the worked example makes nowhere, so nothing is
      // listed and the renderer draws the component from `vocabulary`
      offers: () => [],
      accepts: (s, m) => {
        const bind = bindingOf(String(m.args[0]));
        return !!bind && bind.length > 0 && bind.every((id) => this.stands(s, id)) && this.inLanguage(rule, String(m.args[1]));
      },
      apply: (s, m) => {
        const bind = bindingOf(String(m.args[0]))!;
        const verdict = this.judged(s, rule, bind, String(m.args[1]));
        return { state: { posing: s.posing, acts: [...s.acts, { rule, bind, response: String(m.args[1]), verdict }] }, effects: verdict === "right" ? [{ kind: "product", unit: rule }] : [] };
      },
      verdict: (s, m) => {
        const j = this.judged(s, rule, bindingOf(String(m.args[0]))!, String(m.args[1]));
        return j === "right" ? { ok: true } : { ok: false, error: j === "out" ? "outside the rule's inputs" : "not the rule's result on these inputs" };
      },
      deps: (_s, m) => bindingOf(String(m.args[0]))!.filter((id) => id.startsWith("act:")).map((id) => id.replace(/#\d+$/, "")),
      products: (_b, after) => [`act:${after.acts.length - 1}`],
      key: (_s, m) => `${rule}:${m.args[0]}<-${m.args[1]}`,
      describe: (_s, m) => `${rule}: ${m.args[1]}`,
      result: (_b, _a, m) => { const v = parse(String(m.args[1])); return typeof v === "number" ? v : canon(v); },
      operands: (_s, m) => bindingOf(String(m.args[0]))!,
      productCarrier: (_b, after) => `act:${after.acts.length - 1}`,
    };
  }

  /** Whether a carrier was made validly: a page carrier, or a right act whose inputs were made validly. */
  private valid(s: SState, id: string): boolean {
    if (this.posings.get(s.posing)!.page.has(id)) return true;
    const m = /^act:(\d+)/.exec(id);
    const a = m ? s.acts[Number(m[1])] : undefined;
    return !!a && a.verdict === "right" && a.bind.every((i) => this.valid(s, i));
  }

  /** The problems (members) a carrier's derivation reaches back to on the page. */
  private membersOf(s: SState, id: string, out = new Set<number>()): Set<number> {
    const p = this.posings.get(s.posing)!;
    const at = p.page.get(id);
    if (at) { if (at.member >= 0) out.add(at.member); return out; }
    const m = /^act:(\d+)/.exec(id);
    const a = m ? s.acts[Number(m[1])] : undefined;
    for (const i of a?.bind ?? []) this.membersOf(s, i, out);
    return out;
  }

  /** The units of the wrong acts an attempt at an answer was made from. */
  private wrongBehind(s: SState, id: string, out: Set<string>, seen = new Set<string>()) {
    const m = /^act:(\d+)/.exec(id);
    if (!m || seen.has(m[0])) return;
    seen.add(m[0]);
    const a = s.acts[Number(m[1])];
    if (!a) return;
    if (a.verdict !== "right") out.add(a.rule);
    for (const i of a.bind) this.wrongBehind(s, i, out, seen);
  }

  /** The end state: each problem posed is answered by a valid act of its asked rule on the inputs it asks for. */
  judge(s: SState): { ok: boolean; error?: string; faulty: string[]; missing: string[] } {
    const p = this.posings.get(s.posing)!;
    const sorted = (xs: unknown[]) => xs.map(canon).sort().join("\n");
    const answered = p.asks.map((ask) => s.acts.some((a, k) =>
      a.rule === ask.rule && a.verdict === "right" && this.valid(s, `act:${k}`)
      && [...this.membersOf(s, `act:${k}`)].every((x) => x === ask.member)
      && sorted(a.bind.map((i) => this.valueOf(s, i))) === sorted(ask.inputs)
      && (this.rules?.judge(ask.rule, ask.inputs, parse(a.response)) === "right")));
    if (answered.every(Boolean)) return { ok: true, faulty: [], missing: [] };
    const asked = new Set(p.asks.map((a) => a.rule));
    const faulty = new Set<string>();
    s.acts.forEach((a, k) => { if (asked.has(a.rule)) this.wrongBehind(s, `act:${k}`, faulty); });
    const tried = s.acts.some((a) => asked.has(a.rule));
    const missing = tried ? [] : [...asked].filter((r) => !faulty.has(r));
    return { ok: false, error: tried ? "The answer is not right yet." : "There is no answer yet.", faulty: [...faulty], missing };
  }

  /** The carriers made validly in s, each with the act that made it: every right act whose inputs were made
   *  validly back to the page (a puzzle reads its solutions off these, engine/puzzle.ts). */
  made(s: SState): { id: string; rule: string; inputs: string[]; value: string }[] {
    return s.acts.flatMap((a, k) => (this.valid(s, `act:${k}`) ? [{ id: `act:${k}`, rule: a.rule, inputs: a.bind, value: a.response }] : []));
  }

  /** Everything on the page in s: each problem's values (with the parts of a list), each act's product. */
  display(s: SState): Carrier[] {
    const p = this.posings.get(s.posing)!;
    const out: Carrier[] = [];
    for (const [id, c] of p.page) out.push({ id, template: c.template, value: /#\d+$/.test(id) && scalar(c.value) ? (c.value as string | number) : shown(c.value), origin: id.startsWith("place:") ? `given:${id}` : `given:${id.slice(6)}` });
    s.acts.forEach((a, k) => {
      const v = parse(a.response), id = `act:${k}`, template = this.kit.product(this.components[a.rule].template);
      out.push({ id, template, value: shown(v), origin: `product:${id}`, reads: a.bind });
      if (Array.isArray(v)) v.forEach((x, i) => out.push({ id: `${id}#${i}`, template, value: scalar(x) ? (x as string | number) : shown(x), origin: `product:${id}` }));
    });
    return out;
  }

  /** Pose problems side by side under a key: the page, what each asks, and the worked solutions' walk. */
  pose(key: string, problems: SkillProblem[]): Posing {
    const hit = this.posings.get(key);
    if (hit) return hit;
    const page = new Map<string, { value: unknown; member: number; template: string }>();
    const pre = (j: number) => (problems.length > 1 ? `${j + 1}.` : "");
    let places = -1;
    problems.forEach((q, j) => {
      for (const [name, v] of Object.entries(q.givens)) {
        const id = `given:${pre(j)}${name}`;
        page.set(id, { value: v, member: j, template: this.kit.carrier(name, v) });
        if (Array.isArray(v)) v.forEach((x, i) => page.set(`${id}#${i}`, { value: x, member: j, template: this.kit.carrier(`${name}#${i}`, x) }));
      }
      for (const st of q.steps) for (const i of st.inputs) if (i.startsWith("place:")) places = Math.max(places, Number(i.slice(6)));
    });
    // a column's place is read off its heading (the subject's place labels), shared by every problem
    for (let k = 0; k <= places; k++) page.set(`place:${k}`, { value: k, member: -1, template: "place-label" });
    // the worked solutions walked act by act: a step's inputs are the page's carriers or earlier acts
    const script: ScriptStep[] = [];
    const asks: Posing["asks"] = [];
    let acts = 0;
    problems.forEach((q, j) => {
      const at = new Map<string, string>(); // step id -> the carrier holding its result
      const values = new Map<string, unknown>();
      const carrierOf = (ref: string): string => {
        if (ref.startsWith("place:")) return ref;
        const m = /^(given|step):([^#]+)(?:#(\d+))?$/.exec(ref);
        if (!m) throw new Error(`${key}: the worked solution reads ${ref}, which names no carrier`);
        const base = m[1] === "given" ? `given:${pre(j)}${m[2]}` : at.get(m[2]);
        if (!base) throw new Error(`${key}: the worked solution reads ${ref} before it is made`);
        return m[3] === undefined ? base : `${base}#${m[3]}`;
      };
      const valueOfRef = (ref: string): unknown => {
        if (ref.startsWith("place:")) return Number(ref.slice(6));
        const m = /^(given|step):([^#]+)(?:#(\d+))?$/.exec(ref)!;
        const v = m[1] === "given" ? q.givens[m[2]] : values.get(m[2]);
        return m[3] === undefined ? v : (v as unknown[])[Number(m[3])];
      };
      for (const st of q.steps) {
        values.set(st.id, st.result);
        if (!this.components[st.rule] || (this.components[st.rule].base && !answersOf(q).includes(`step:${st.id}`))) {
          // a step with no component (the base `copy`: a value taken as it is) is no act: its result is its input's carrier
          if (st.inputs.length !== 1) throw new Error(`${key}: step ${st.id} (${st.rule}) is no act and is not a copy of one value`);
          at.set(st.id, carrierOf(st.inputs[0]));
          continue;
        }
        script.push({ move: { kind: st.rule, args: [bindingKey(st.inputs.map(carrierOf), true), canon(st.result)] }, instructional: true, goal: st.reason, direction: st.reason });
        at.set(st.id, `act:${acts++}`);
      }
      // a page that asks no one step (a puzzle) has no answer: its solutions are read off `made`
      for (const ref of answersOf(q)) {
        const ask = q.steps.find((x) => `step:${x.id}` === ref);
        if (!ask) throw new Error(`${key}: the asked step ${ref} is not in its worked solution`);
        asks.push({ rule: ask.rule, inputs: ask.inputs.map(valueOfRef), member: j });
      }
    });
    const posing: Posing = { key, problems, page, asks, script, budget: Math.max(1, script.length) };
    this.posings.set(key, posing);
    return posing;
  }

  /** The item that poses problems side by side: its state starts on their page with no acts. */
  item(r: SkillRecord, seeds: number[], prompt = r.prompt): Item<SState> {
    const key = `${r.node}@${seeds.join(",")}`;
    const p = this.pose(key, seeds.map((k) => r.problems[k]));
    const start: SState = { posing: key, acts: [] };
    const asked = [...new Set(p.asks.map((a) => a.rule))];
    return {
      id: key,
      node: r.node,
      // the step whose act answers the problem: the skill's own (a choice of what to use is made in that act)
      claim: p.asks[0]?.rule ?? r.node,
      kind: "gate",
      prompt,
      palette: r.palette,
      budget: p.budget,
      givens: () => start,
      grade: (s) => { const v = this.judge(s); return v.ok ? { ok: true } : { ok: false, error: v.error }; },
      judge: (s) => this.judge(s),
      goalLeaves: asked.length,
      script: p.script,
      display: (s) => this.display(s),
      ...(this.kit.face ? { face: this.kit.face } : {}),
      gradeAct: (s, m) => {
        const bind = bindingOf(String(m.args[0])) ?? [];
        const j = this.judged(s, m.kind, bind, String(m.args[1]));
        return { inputs: bind.map((id) => this.valueOf(s, id)), right: j === "right", unscored: j === "out" };
      },
      stateKey: (s) => canon(s.acts),
      valueOf: (s, id) => this.valueOf(s, id),
    };
  }
}

/** A skill's item as the game poses it: one stored problem at its seed, the worked example at seed 0. */
export function skillItem(book: SkillBook, r: SkillRecord): Item<SState> {
  const base = book.item(r, [0]);
  const one = (seed: number) => {
    if (!r.problems[seed]) throw new Error(`${r.node} has no problem ${seed} (it has ${r.problems.length})`);
    return book.item(r, [seed]);
  };
  return {
    ...base,
    at: (seed: number) => (seed === 0 ? base : one(seed)),
    stored: r.problems.length - 1,
    draw: r.draw,
    one,
  };
}

/** The responses a move of a choice offers, for drawing its chips: the component's options as the move
 *  language writes them. */
export const vocabulary = (c: Component | undefined): string[] => (c?.options ?? []).map(canon);
