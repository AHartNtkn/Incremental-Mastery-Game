// G10 must catch what it claims to catch: a toy, subject-free column addition (21 + 13).
import { describe, expect, it } from "vitest";
import { g10Conformance } from "./conformance";
import { enumerateRoutes } from "./enumerate";
import { Catalog } from "./session";
import type { BankProblem, Item, MoveSpec, SkillModule } from "./types";

type T = { a1: number; b1: number; a10: number; b10: number; ones?: number; tens?: number; w?: number; ans?: number };
const spec = (p: Partial<MoveSpec<T>> & Pick<MoveSpec<T>, "kind" | "unit" | "offers" | "apply">): MoveSpec<T> => ({
  step: p.kind, effects: [], maxDeps: 2, accepts: () => true, verdict: () => ({ ok: true }), deps: () => [], products: () => [],
  key: (_s, m) => `${m.kind}|${m.args.join(",")}`, describe: (_s, m) => `${m.kind} ${m.args.join(",")}`, ...p,
});
const ADD: SkillModule<T> = { unit: "base.add_digits", role: "base", node: "base", annotations: {}, moves: [spec({
  kind: "add", unit: "base.add_digits",
  offers: (s) => [...(s.ones === undefined ? [{ kind: "add", args: ["ones"] }] : []), ...(s.tens === undefined ? [{ kind: "add", args: ["tens"] }] : [])],
  apply: (s, m) => ({ state: m.args[0] === "ones" ? { ...s, ones: s.a1 + s.b1 } : { ...s, tens: s.a10 + s.b10 }, effects: [] }),
  products: (_b, _a, m) => [String(m.args[0])], result: (_b, a, m) => (m.args[0] === "ones" ? a.ones! : a.tens!),
})] };
const writeOnes = spec({ kind: "wo", unit: "u.write_ones", offers: (s) => (s.ones !== undefined && s.w === undefined ? [{ kind: "wo", args: [] }] : []),
  apply: (s) => ({ state: { ...s, w: s.ones! % 10 }, effects: [] }), deps: () => ["ones"], products: () => ["w"], result: (_b, a) => a.w! });
const compose = spec({ kind: "comp", unit: "u.compose", offers: (s) => (s.tens !== undefined && s.w !== undefined && s.ans === undefined ? [{ kind: "comp", args: [] }] : []),
  apply: (s) => ({ state: { ...s, ans: 10 * s.tens! + s.w! }, effects: [] }), deps: () => ["tens", "w"], products: () => ["ans"], result: (_b, a) => a.ans! });
const mod = (unit: string, sp: MoveSpec<T>): SkillModule<T> => ({ unit, role: "execute", node: unit, annotations: {}, moves: [sp], oracle: (s) => sp.offers(s) });
const good = new Catalog<T>([ADD], [mod("u.write_ones", writeOnes), mod("u.compose", compose)]);

const item: Item<T> = { id: "add21-13", node: "u.compose", claim: "u.compose", kind: "gate", prompt: "Add.", palette: ["u.write_ones", "u.compose"],
  budget: 6, givens: () => ({ a1: 1, b1: 3, a10: 2, b10: 1 }), grade: (s) => ({ ok: s.ans === 34 }), goalLeaves: 1, script: [], problem: "p2" };
const step = (id: string, rule: string, inputs: string[], result: number) => ({ id, rule, inputs, result, reason: "r" });
const bank: Record<string, BankProblem> = { p2: { id: "p2", family: "add2", givens: {}, traces: [{ method: "columns", steps: [
  step("s1", "base.add_digits", ["given:a1", "given:b1"], 4), step("s2", "u.write_ones", ["step:s1"], 4),
  step("s3", "base.add_digits", ["given:a10", "given:b10"], 3), step("s4", "u.compose", ["step:s3", "step:s2"], 34)] }] } };

describe("G10 trace conformance", () => {
  it("passes when the interface poses exactly the stored worked solution", () => {
    const r = g10Conformance(item, enumerateRoutes(good, item), bank);
    expect(r.findings).toEqual([]);
  });
  it("fails an item with no stored worked solution", () => {
    expect(g10Conformance({ ...item, problem: undefined }, enumerateRoutes(good, item), bank).pass).toBe(false);
  });
  it("fails an interface that folds a step into another commit (answer-only composing)", () => {
    const folded = spec({ ...compose, offers: (s) => (s.tens !== undefined && s.ones !== undefined && s.ans === undefined ? [{ kind: "comp", args: [] }] : []),
      apply: (s) => ({ state: { ...s, ans: 10 * s.tens! + (s.ones! % 10) }, effects: [] }), deps: () => ["tens", "ones"] });
    const cat = new Catalog<T>([ADD], [mod("u.write_ones", writeOnes), mod("u.compose", folded)]);
    expect(g10Conformance(item, enumerateRoutes(cat, item), bank).pass).toBe(false);
  });
  it("fails when a stored step's result is not what the commit produces", () => {
    const wrong = structuredClone(bank); wrong.p2.traces[0].steps[1].result = 5;
    expect(g10Conformance(item, enumerateRoutes(good, item), wrong).pass).toBe(false);
  });
  it("fails a stored method the interface never poses", () => {
    const two = structuredClone(bank);
    two.p2.traces.push({ method: "other", steps: [step("x", "u.compose", ["given:a10", "given:a1"], 34)] });
    expect(g10Conformance(item, enumerateRoutes(good, item), two).pass).toBe(false);
  });
  it("matches a call step compactly or by its expansion", () => {
    const called = structuredClone(bank);
    called.p2.traces[0].steps = [step("s1", "base.add_digits", ["given:a1", "given:b1"], 4),
      { id: "c", rule: "u.write_ones", kind: "call", node: "ones-node", inputs: ["step:s1"], result: 4, reason: "r", expansion: [step("e1", "u.write_ones", ["arg:0"], 4)] },
      step("s3", "base.add_digits", ["given:a10", "given:b10"], 3), step("s4", "u.compose", ["step:s3", "step:c"], 34)];
    expect(g10Conformance(item, enumerateRoutes(good, item), called).findings).toEqual([]);
  });
});
