// Inferences as statement and reason. The player picks the rule card, fills
// its premise slots, and names the conclusion's parts (segments or angles);
// one commit (a declared ordered bundle). The interface never writes a
// conclusion: it stores what the player stated, scored after the commit. A
// wrong statement is kept in tests, marked unsound, and taints everything
// derived from it.

import type { Move, MoveSpec } from "../../engine/types";
import { angKey, ordered, segParts, addStmt, allSegs, angPts, fact, factKey, hasPt, hasStmt, kindOf, obj, objKey, partsKey, ptKey, stmtForm, stmtText, type EState, type FactKind } from "./state";

/** Premise slot kinds. Statement slots are typed by the statement's kind (a type-correct binding). */
export type Slot = "circle" | "pt" | "fact" | "afact" | "sum" | "right" | "par" | "gt" | "agt" | "area" | "eqany";
export type Premises = string[];
const FACT_SLOT: Partial<Record<Slot, FactKind[]>> = { fact: ["seg_eq"], afact: ["ang_eq"], sum: ["sum2R"], right: ["right"], par: ["par"], gt: ["gt", "agt"], agt: ["agt"], area: ["area"], eqany: ["seg_eq", "ang_eq", "area"] };
export const isFactSlot = (k: Slot) => !!FACT_SLOT[k];
export const SLOT_KIND = FACT_SLOT;

export type InferenceDef = {
  unit: string;
  kind: string;
  slots: Slot[];
  caption: string;
  /** Kind of statement concluded (default seg_eq). */
  concl?: FactKind;
  /** Premise slots play different roles (e.g. a vertex): offer every order, not one per set. */
  ordered?: boolean;
  /** For an ordered rule: the canonical order of premises that mean the same (for the key). */
  canon?(p: Premises): Premises;
  /** Why the premises can't be used, or null. Reads the figure; decides nothing. */
  premiseError(s: EState, p: Premises): string | null;
  /** The statements that follow from these premises by this rule (scoring only), as part lists. */
  follows(s: EState, p: Premises): string[][];
  /** Parts (segments or angles) offered for the conclusion blanks (right and wrong). */
  conclusionSegs(s: EState, p: Premises): string[];
  deps(s: EState, p: Premises): string[];
  /** Most distinct earlier commits one instance can depend on (checked during search). */
  maxDeps?: number;
  /** For rules whose premises are points: the figure shape a binding must have to be type-correct (for example
   *  three points on one drawn line and a drawn segment from the middle one). Wrong bindings of that shape stay
   *  committable; without it, n points give n^4 bindings. */
  shape?(s: EState, p: Premises): boolean;
  /** The shelf the card sits on (default "rules"); the congruence tests share their own shelf. */
  menu?: string;
  /** The registry recognition whose pattern covers this rule (rec.alt for the parallel rules, ...). */
  recognizedBy?: string;
  /** What each premise slot is, for the view (the line's end, the point on the line, ...). */
  roles?: string[];
  /** The statement names one part twice (a side common to two triangles: AD = AD). */
  reflexive?: boolean;
};

export const conclKind = (def: InferenceDef): FactKind => def.concl ?? "seg_eq";
/** How many parts a conclusion of this kind names. */
export const arities = (k: FactKind): number[] => (k === "contra" ? [0] : k === "right" ? [1] : k === "sum2R" ? [2, 3] : [2]);

const choose2 = <T,>(xs: T[]) => xs.flatMap((a, i) => xs.slice(i + 1).map((b) => [a, b] as [T, T]));
const chooseK = <T,>(xs: T[], k: number): T[][] => (k === 0 ? [[]] : xs.flatMap((a, i) => chooseK(xs.slice(i + 1), k - 1).map((r) => [a, ...r])));

function slotValues(s: EState, k: Slot): string[] {
  if (k === "circle") return s.objs.filter((o) => o.kind === "circle").map((o) => o.id);
  if (k === "pt") return s.pts.map((p) => p.id);
  return s.facts.filter((f) => FACT_SLOT[k]!.includes(kindOf(f))).map((f) => f.id);
}

/** All type-correct premise tuples (distinct values; unordered within a run of one kind unless the rule is ordered). */
function premiseTuples(s: EState, slots: Slot[], ordered = false): Premises[] {
  let out: Premises[] = [[]];
  for (let i = 0; i < slots.length; i++) {
    const vals = slotValues(s, slots[i]);
    out = out.flatMap((t) => vals.filter((v) => !(!ordered && slots[i - 1] === slots[i] && v <= t[i - 1]) && !t.includes(v)).map((v) => [...t, v]));
  }
  return out;
}

/** Type-correct bindings of a rule: its typed tuples, narrowed by the rule's figure shape when it reads points. */
const bindingsOf = (def: InferenceDef, s: EState) => premiseTuples(s, def.slots, def.ordered).filter((p) => !def.shape || def.shape(s, p));

function typeOk(s: EState, slots: Slot[], p: Premises): boolean {
  return p.length === slots.length && p.every((v, i) =>
    slots[i] === "circle" ? obj(s, v)?.kind === "circle" : slots[i] === "pt" ? hasPt(s, v) : !!fact(s, v) && FACT_SLOT[slots[i]]!.includes(kindOf(fact(s, v)!)));
}

const validPart = (s: EState, k: FactKind, x: string) =>
  segParts(k) ? x.length === 2 && x[0] !== x[1] && hasPt(s, x[0]) && hasPt(s, x[1])
    : k === "area" ? x.length === 3 && new Set(x).size === 3 && [...x].every((p) => hasPt(s, p)) && [...x].sort().join("") === x
    : x.length === 3 && new Set(x).size === 3 && angPts(x).every((p) => hasPt(s, p)) && x[0] < x[2];

/** Slot kinds and conclusion kind per inference move kind, for views that build the bundle. */
export const SLOTS: Record<string, { slots: Slot[]; caption: string; concl: FactKind; roles?: string[] }> = {};

const soundPremises = (def: InferenceDef, s: EState, p: Premises) => p.every((v, i) => !isFactSlot(def.slots[i]) || fact(s, v)!.sound);

export function inferenceSpec(def: InferenceDef): MoveSpec<EState> {
  const ck = conclKind(def);
  SLOTS[def.kind] = { slots: def.slots, caption: def.caption, concl: ck, roles: def.roles };
  const n = def.slots.length;
  const split = (m: Move) => ({ p: m.args.slice(0, n).map(String), c: m.args.slice(n).map(String) });
  const verdict = (s: EState, m: Move) => {
    const { p, c } = split(m);
    const e = def.premiseError(s, p);
    if (e) return { ok: false, error: e };
    if (!def.follows(s, p).some((x) => stmtForm(ck, x) === stmtForm(ck, c)))
      return { ok: false, error: `${stmtText(ck, c)} does not follow from these premises by this rule.` };
    return { ok: true };
  };
  return {
    kind: def.kind, unit: def.unit, step: "state with reason", bundle: ["choose rule card", "fill premises", "name conclusion"],
    effects: ["statement"], maxDeps: def.maxDeps ?? def.slots.length, menu: def.menu ?? "rules", concludes: ck,
    recognition: def.recognizedBy ? (s) => {
      const n = new Set(bindingsOf(def, s).map((p) => (def.canon ? def.canon(p) : p).join(","))).size;
      return n > 1 ? { unit: def.recognizedBy!, bindings: n } : undefined;
    } : undefined,
    offers: (s) => bindingsOf(def, s).flatMap((p) => {
      const parts = [...new Set(def.conclusionSegs(s, p))].filter((x) => validPart(s, ck, x)).sort();
      // a statement whose parts keep their order (greater first) is offered both ways round
      const sets = def.reflexive ? parts.map((x) => [x, x]) : arities(ck).flatMap((k) => chooseK(parts, k));
      return (ordered(ck) && ck !== "right" ? sets.flatMap((c) => (c.length === 2 ? [c, [c[1], c[0]]] : [c])) : sets).map((c) => ({ kind: def.kind, args: [...p, ...c] }));
    }),
    accepts: (s, m) => {
      const { p, c } = split(m);
      return typeOk(s, def.slots, p) && (!def.shape || def.shape(s, p)) && arities(ck).includes(c.length) && c.every((x) => validPart(s, ck, x)) && (def.reflexive ? c.length === 2 && c[0] === c[1] : new Set(c).size === c.length);
    },
    apply: (s, m) => {
      const { p, c } = split(m);
      const v = verdict(s, m);
      const premFacts = p.filter((_, i) => isFactSlot(def.slots[i]));
      const sound = v.ok && premFacts.every((f) => fact(s, f)!.sound);
      const r = addStmt(s, ck, c, def.unit, premFacts, sound);
      return { state: r.state, effects: [{ kind: "statement", unit: def.unit, detail: `${stmtText(ck, c)} (${def.caption})` }] };
    },
    verdict,
    deps: (s, m) => def.deps(s, split(m).p),
    products: (_b, after) => [`fact:${after.facts[after.facts.length - 1].id}`],
    key: (s, m) => {
      const { p, c } = split(m);
      // Premises of one slot type are read as a set (what follows does not change with the order
      // they were tapped in), so the key sorts them; the conclusion fixes the roles of an ordered
      // rule. The same commit reached by tapping in another order is the same move (theory/37: set
      // keys must not split equivalent commits, or a restricted search misses its own routes).
      // An ordered rule's premises have roles, so its key keeps their order (review of batch 2: sorting
      // let a commit with the roles swapped share the right commit's key).
      const pk0 = (def.canon ? def.canon(p) : p).map((v, i) => `${def.slots[i]}:${def.slots[i] === "circle" ? objKey(s, v) : def.slots[i] === "pt" ? ptKey(s, v) : factKey(s, v)}`);
      const pk = def.ordered ? pk0 : pk0.sort();
      return `${def.unit}(${pk.join(";")}⇒${partsKey(s, ck, c)})`;
    },
    describe: (_s, m) => {
      const { p, c } = split(m);
      return `${stmtText(ck, c)} by ${def.caption} from ${p.join(", ")}`;
    },
  };
}

/** Oracle for gates and search only: sound instances whose statement is new. */
export function inferenceOracle(def: InferenceDef) {
  const ck = conclKind(def);
  return (s: EState): Move[] =>
    bindingsOf(def, s).filter((p) => !def.premiseError(s, p) && soundPremises(def, s, p))
      .flatMap((p) => def.follows(s, p).filter((c) => !hasStmt(s, ck, c)).map((c) => ({ kind: def.kind, args: [...p, ...c] })));
}

export { allSegs, choose2 };

/** True if some sound binding of the rule concludes this statement in this state (scoring only). */
export function ruleGives(def: InferenceDef, s: EState, parts: string[]): boolean {
  const ck = conclKind(def);
  return bindingsOf(def, s).some((p) => !def.premiseError(s, p) && soundPremises(def, s, p)
    && def.follows(s, p).some((c) => stmtForm(ck, c) === stmtForm(ck, parts)));
}

/**
 * Rejecting a rule for a statement to check (a Boolean recognition, judge-not[rule]). The player
 * commits "this rule does not give it"; the verdict scores that against the figure. The interface
 * never decides it and never marks which statements are which.
 */
export function rejectSpec(def: InferenceDef, unit = `judge-not[${def.unit}]`): MoveSpec<EState> {
  const kind = `reject.${def.kind.replace(/^infer\./, "")}`;
  const cand = (s: EState, m: Move) => (s.cands ?? []).find((c) => c.id === String(m.args[0]));
  const ck = (c: { kind?: FactKind }) => kindOf(c);
  const open = (s: EState) => (s.cands ?? []).filter((c) => !hasStmt(s, ck(c), c.s, false) && !(s.rejected ?? []).some((r) => r.cand === c.id && r.unit === unit));
  const verdict = (s: EState, m: Move) => {
    const c = cand(s, m)!;
    return ruleGives(def, s, c.s) ? { ok: false, error: `${stmtText(c.kind, c.s)} does follow by ${def.caption}.` } : { ok: true };
  };
  return {
    kind, unit, step: "reject rule", effects: ["judgment"], maxDeps: 0,
    offers: (s) => open(s).map((c) => ({ kind, args: [c.id] })),
    accepts: (s, m) => m.args.length === 1 && open(s).some((c) => c.id === String(m.args[0])),
    apply: (s, m) => {
      const c = cand(s, m)!;
      const sound = verdict(s, m).ok;
      return { state: { ...s, rejected: [...(s.rejected ?? []), { cand: c.id, unit, sound }] }, effects: [{ kind: "judgment", unit, detail: `${stmtText(c.kind, c.s)}: not by ${def.caption}` }] };
    },
    verdict,
    deps: () => [],
    products: () => [],
    key: (s, m) => { const c = cand(s, m)!; return `${unit}(${partsKey(s, ck(c), c.s)})`; },
    describe: (_s, m) => `${m.args[0]} is not given by ${def.caption}`,
  };
}

/** Oracle for a rejection: the sound rejections still open. */
export const rejectOracle = (spec: MoveSpec<EState>) => (s: EState): Move[] => spec.offers(s).filter((m) => spec.verdict(s, m).ok);

/**
 * Answering a recognition question (find the part of the figure the question is about). The player
 * picks one answer among every type-correct option; the verdict scores it. The view offers all options
 * alike and never marks the right one.
 */
export type RecognitionDef = {
  unit: string; kind: string; caption: string;
  /** The question as the view shows it. */
  question(about: string[]): string;
  /** Type-correct answers to the question (right and wrong). */
  options(s: EState, about: string[]): string[];
  /** Whether the answer is right (scoring only). */
  correct(s: EState, about: string[], ans: string): boolean;
  /** Label-free key of an answer. */
  keyOf(s: EState, ans: string): string;
};
/** Captions of recognition questions, for views. */
export const RECOG: Record<string, string> = {};
export const RECOG_Q: Record<string, (about: string[]) => string> = {};
export function answerSpec(def: RecognitionDef): MoveSpec<EState> {
  RECOG[def.unit] = def.caption;
  RECOG_Q[def.unit] = def.question;
  const qs = (s: EState) => (s.cands ?? []).filter((c) => c.ask === def.unit);
  const open = (s: EState) => qs(s).filter((c) => !(s.answers ?? []).some((a) => a.cand === c.id));
  const q = (s: EState, m: Move) => qs(s).find((c) => c.id === String(m.args[0]))!;
  const verdict = (s: EState, m: Move) => def.correct(s, q(s, m).s, String(m.args[1])) ? { ok: true } : { ok: false, error: `That is not the part asked for.` };
  return {
    kind: def.kind, unit: def.unit, step: "pick answer", effects: ["judgment"], maxDeps: 0,
    offers: (s) => open(s).flatMap((c) => def.options(s, c.s).map((a) => ({ kind: def.kind, args: [c.id, a] }))),
    accepts: (s, m) => m.args.length === 2 && open(s).some((c) => c.id === String(m.args[0]) && def.options(s, c.s).includes(String(m.args[1]))),
    apply: (s, m) => {
      const c = q(s, m), sound = verdict(s, m).ok;
      return { state: { ...s, answers: [...(s.answers ?? []), { cand: c.id, unit: def.unit, ans: String(m.args[1]), sound }] }, effects: [{ kind: "judgment", unit: def.unit, detail: `${c.id}: ${m.args[1]}` }] };
    },
    verdict,
    deps: () => [],
    products: () => [],
    key: (s, m) => `${def.unit}(${q(s, m).s.map((x) => (x.length === 3 ? angKey(s, x) : x)).join(",")}⇒${def.keyOf(s, String(m.args[1]))})`,
    describe: (_s, m) => `${m.args[0]}: ${m.args[1]}`,
  };
}
export const answerOracle = (spec: MoveSpec<EState>) => (s: EState): Move[] => spec.offers(s).filter((m) => spec.verdict(s, m).ok);
