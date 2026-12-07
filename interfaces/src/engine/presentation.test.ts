// Each presentation gate (note 15 §7.18) must catch the violation planted against it, on a toy
// subject-free kit: two given numbers shown as tiles, one step that drops them on a slot.
import { describe, expect, it } from "vitest";
import { enumerateRoutes } from "./enumerate";
import { g12Carriers, g13DisplayTiming, g14GuessRate, g16Support } from "./presentation";
import { Catalog } from "./session";
import type { BankProblem, Carrier, Item, MoveSpec, SkillModule, Translation } from "./types";

type T = { a: number; b: number; sum?: number };

const spec = (patch: Partial<MoveSpec<T>> = {}): MoveSpec<T> => ({
  kind: "sum", unit: "t.sum", step: "drop", effects: ["write"], maxDeps: 0, mode: "drag", template: "drop",
  offers: (s) => (s.sum === undefined ? Array.from({ length: 19 }, (_, v) => ({ kind: "sum", args: [v] })) : []),
  accepts: (s) => s.sum === undefined,
  apply: (s, m) => ({ state: { ...s, sum: Number(m.args[0]) }, effects: [{ kind: "write", unit: "t.sum" }] }),
  verdict: (s, m) => ({ ok: Number(m.args[0]) === s.a + s.b }),
  deps: () => [],
  products: (_b, a) => (a.sum === undefined ? [] : ["sum"]),
  key: (_s, m) => `sum=${m.args[0]}`,
  describe: (_s, m) => `drop on ${m.args[0]}`,
  result: (_b, _a, m) => Number(m.args[0]),
  operands: () => ["tile-a", "tile-b"],
  productCarrier: () => "slot",
  ...patch,
});

const display = (s: T): Carrier[] => [
  { id: "tile-a", template: "tile", value: s.a, origin: "given:a" },
  { id: "tile-b", template: "tile", value: s.b, origin: "given:b" },
  { id: "slot", template: "slot", value: s.sum, origin: s.sum === undefined ? "floor:empty" : "product:sum" },
];

const make = (sp: MoveSpec<T>, itemPatch: Partial<Item<T>> = {}) => {
  const mod: SkillModule<T> = { unit: "t.sum", role: "execute", node: "N.sum", moves: [sp], annotations: {}, oracle: (s) => sp.offers(s).filter((m) => sp.verdict(s, m).ok) };
  const cat = new Catalog<T>([], [mod]);
  const item: Item<T> = {
    id: "sum/gate", node: "N.sum", claim: "t.sum", kind: "gate", prompt: "Put them together.", palette: ["t.sum"], budget: 1,
    givens: () => ({ a: 3, b: 4 }), grade: (s) => ({ ok: s.sum === s.a + s.b }), goalLeaves: 1, script: [], problem: "p1",
    display, family: "sum", ...itemPatch,
  };
  // the item's stored problems (G16): each a problem of its own with its worked solution, posed at its seed
  const pool = (gs: { a: number; b: number }[]) => ({ at: (s: number): Item<T> => (s === 0 ? item : { ...item, id: `sum@${s}`, givens: () => gs[s - 1],
    script: [{ move: { kind: "sum", args: [gs[s - 1].a + gs[s - 1].b] }, instructional: false }] }), stored: gs.length });
  return { cat, item, pool, e: enumerateRoutes(cat, item) };
};

const bank: Record<string, BankProblem> = { p1: { id: "p1", family: "sum", givens: { a: 3, b: 4 }, traces: [{ method: "m", steps: [{ id: "s1", rule: "t.sum", inputs: ["given:a", "given:b"], result: 7, reason: "both amounts go in" }] }] } };
const tr = (patch: Partial<Translation> = {}): Translation => ({
  conventions: { carriers: ["tile", "slot"], bounds: { epsilon: 0.1, N: 20 } },
  types: { "t.sum": { mode: "drag", template: "drop", min_evidence: 0.9 } },
  columns: { "N.sum": [] },
  ...patch,
});

describe("presentation gates catch planted violations (note 15 §7.18)", () => {
  const good = make(spec());
  it("a correct toy item passes G12, G13 and G16", () => {
    expect(g12Carriers(good.cat, good.item, good.e, bank, tr()).findings).toEqual([]);
    expect(g13DisplayTiming(good.cat, good.item, good.e).findings).toEqual([]);
    expect(g16Support(good.cat, { ...good.item, ...good.pool([{ a: 1, b: 2 }, { a: 5, b: 4 }]) }).findings).toEqual([]);
  });
  it("G12: an operand that is not the step's input (binding identity)", () => {
    const x = make(spec({ operands: () => ["tile-a"] }));
    expect(g12Carriers(x.cat, x.item, x.e, bank, tr()).pass).toBe(false);
  });
  it("G12: a given shown only in the text", () => {
    const x = make(spec({ operands: () => ["tile-a"] }), { display: (s) => display(s).filter((c) => c.id !== "tile-b") });
    expect(g12Carriers(x.cat, x.item, x.e, bank, tr()).findings.some((m) => m.includes("given:b has no visible carrier"))).toBe(true);
  });
  it("G12: a field next to the statement (operands are text)", () => {
    const x = make(spec({ operands: () => ["prompt"] }), { display: (s) => [...display(s), { id: "prompt", template: "text", origin: "prompt" }] });
    expect(g12Carriers(x.cat, x.item, x.e, bank, tr()).pass).toBe(false);
  });
  it("G12: the product is not shown where the player put it", () => {
    const x = make(spec({ productCarrier: () => "tile-a" }));
    expect(g12Carriers(x.cat, x.item, x.e, bank, tr()).pass).toBe(false);
  });
  it("G13: the display shows the answer before the step", () => {
    const x = make(spec(), { display: (s) => [...display(s), { id: "hint", template: "badge", value: s.a + s.b, origin: "floor:hint" }] });
    expect(g13DisplayTiming(x.cat, x.item, x.e).pass).toBe(false);
  });
  it("G13: the drag preview shows the result before the commit", () => {
    const x = make(spec({ preview: (_s, m) => [{ id: "ghost", template: "slot", value: Number(m.args[0]), origin: "floor:ghost" }] }));
    expect(g13DisplayTiming(x.cat, x.item, x.e).pass).toBe(false);
  });
  it("G13: display code that consults the checker", () => {
    const x = make(spec(), { display: (s) => { const it = { grade: (_: T) => ({ ok: true }) }; void it.grade(s); return display(s); } });
    expect(g13DisplayTiming(x.cat, x.item, x.e).pass).toBe(false);
  });
  it("G14: the toy item's guess rate is 1/19, and a guard that offers only the correct target fails", () => {
    const script = [{ move: { kind: "sum", args: [7] }, step: "drop", instructional: true }] as Item<T>["script"];
    const g = make(spec(), { script });
    expect(g14GuessRate(g.cat, g.item).data?.guess).toBeCloseTo(1 / 19, 12);
    expect(g14GuessRate(g.cat, g.item, 1 / 20).pass).toBe(false);
    expect(g14GuessRate(g.cat, g.item).pass).toBe(true);   // MAX_GUESS = 1/10
    const sp = spec();
    const x = make(spec({ offers: (s) => sp.offers(s).filter((m) => sp.verdict(s, m).ok) }), { script });
    expect(g14GuessRate(x.cat, x.item, 1).pass).toBe(false);
    expect(g14GuessRate(make(spec()).cat, make(spec()).item).pass).toBe(false);   // no script to replay
  });
  it("G16: a stored problem with no success", () => {
    expect(g16Support(good.cat, { ...good.item, ...good.pool([{ a: 1, b: 2 }, { a: 9, b: 12 }]) }).pass).toBe(false);
  });
});
