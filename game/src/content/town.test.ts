import { describe, expect, it } from "vitest";
import { normalize, type Layout, type TownFiles } from "./schema";
import { townOf } from "./town";
import { spriteOf } from "./art";
import { assemble } from "./package";
import { STUB_MODULE } from "./stub";
import { STUB } from "./stub-package";

const nodes = normalize(STUB);
const every = STUB.town!.layout!.plots!;
/** A town file placing every node where the stub does, with these plots and files over it. */
const file = (plots: Layout["plots"] = {}, extra: TownFiles & { hall?: Layout["hall"] } = {}): TownFiles => {
  const { hall, ...rest } = extra;
  return { layout: { plots: { ...every, ...plots }, hall }, ...rest };
};

describe("the town is read from the town file (design.md, the player's screen: the layout is ours)", () => {
  it("draws the stub from its authored town file: every node placed there", () => {
    const t = townOf(nodes, STUB.town);
    for (const n of nodes) {
      expect(t.plots[n.id]).toMatchObject(STUB.town!.layout!.plots![n.id]);
      expect(t.plots[n.id].building).toBe(STUB.town!.art![`buildings/${n.id}/building`]);
    }
    expect(t.hall).toEqual(STUB.town!.layout!.hall);
    for (const n of nodes) expect(t.plots[n.id].levels).toEqual(STUB.town!.buildings![n.id].upgrades);
    expect(t.levels).toBe(STUB.town!.buildings![nodes[0].id].upgrades!.length);
  });
  it("puts an authored plot, hall and look exactly where the file says", () => {
    const t = townOf(nodes, file({ [nodes[0].id]: { x: 500, y: -40 } }, { hall: { x: 10, y: 20 } }));
    expect(t.plots[nodes[0].id]).toMatchObject({ x: 500, y: -40 });
    expect(t.hall).toEqual({ x: 10, y: 20 });
  });
  it("refuses a town that leaves a skill without a plot, naming the skill", () => {
    const { [nodes[1].id]: _, ...rest } = every;
    expect(() => townOf(nodes, { layout: { plots: rest } })).toThrow(new RegExp(`no plot for 1 skill.*${nodes[1].id}`));
    expect(() => townOf(nodes, {})).toThrow(/no plot/);
  });
  it("draws each building and each of its upgrades from that building's own folder, the rest from the defaults", () => {
    const id = nodes[0].id, own = { svg: "<g class='mine'/>" }, flowers = { svg: "<g class='flowers'/>" };
    const buildings = Object.fromEntries(nodes.map((n, i) => [n.id, { upgrades: [{ id: "mill", icon: "🏭", name: "Open" }, i ? { id: "tree", icon: "🌳", name: "A tree" } : { id: "flowers", icon: "🌷", name: "Flowers" }] }]));
    const t = townOf(nodes, { ...file(), buildings,
      art: { [`buildings/${id}/building`]: own, [`buildings/${id}/flowers`]: flowers, "scenery/hall": own } });
    expect(t.plots[id].building).toBe(own);
    expect(t.plots[id].upgrades).toEqual({ flowers });
    expect(t.plots[id].levels.map((f) => f.id)).toEqual(["mill", "flowers"]);
    expect(t.plots[nodes[1].id].levels.map((f) => f.id)).toEqual(["mill", "tree"]);
    expect(t.levels).toBe(2);
    expect(t.scenery.hall).toBe(own);
    expect(t.scenery.ground).toBeDefined();
    for (const n of nodes.slice(1)) expect(t.plots[n.id].building).toBeDefined();
  });
  it("reads a sprite's inside and size from its SVG file", () => {
    expect(spriteOf('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 32" width="64" height="32">\n <rect/>\n</svg>\n')).toEqual({ svg: "<rect/>", width: 64, height: 32 });
  });
  it("refuses buildings with different numbers of upgrades (every building has ℓ_max, note 88 §4b)", () => {
    expect(() => townOf(nodes, { ...file(), buildings: { [nodes[0].id]: { upgrades: [{ id: "mill", icon: "🏭", name: "Open" }] } } })).toThrow(/different numbers/);
  });
  it("ignores files for what the town does not draw: an unknown node, upgrade, scenery part or plot", () => {
    const art = (key: string) => ({ art: { [key]: { svg: "" } } });
    const plain = townOf(nodes, file());
    for (const extra of [art("buildings/nowhere/building"), art(`buildings/${nodes[0].id}/nope`), art("scenery/castle")])
      expect(townOf(nodes, { ...file(), ...extra })).toEqual(plain);
    expect(townOf(nodes, file({ nowhere: { x: 0, y: 0 } })).plots).toEqual(plain.plots);
  });
});

describe("a subject's package is assembled from data alone", () => {
  it("takes a schedule only when it is this subject's", () => {
    const other = { levels: [{ price: 0, gate: 0 }], bonuses: {}, monuments: {}, notes: [], missing: [], subject: "elsewhere" };
    const { pkg, notes } = assemble("stub", STUB.dag, STUB_MODULE, file(), other);
    expect(pkg.schedule).toBeUndefined();
    expect(notes.join(" ")).toMatch(/No coin prices/);
  });
  it("says how many buildings are still placeholders", () => {
    const { notes } = assemble("stub", STUB.dag, STUB_MODULE, { ...file(), art: { [`buildings/${nodes[0].id}/building`]: { svg: "" } } });
    expect(notes.join(" ")).toContain(`${nodes.length - 1} of ${nodes.length} buildings are still placeholders`);
  });
  it("refuses a subject whose town places no skill", () => {
    expect(() => assemble("stub", STUB.dag, STUB_MODULE, undefined)).toThrow(/no plot/);
  });
});

describe("a town file's monuments are checked when the package is assembled", () => {
  it("refuses a monument whose puzzle the subject lacks, or whose puzzle names a move the subject lacks", () => {
    const bad = file({}, { monuments: [{ id: "m", x: 0, y: 0, puzzle: "nope" }] });
    expect(() => assemble("stub", STUB.dag, STUB_MODULE, bad)).toThrow(/not among the subject's puzzles/);
    const wrong = { ...STUB_MODULE, PUZZLES: { field: { ...STUB_MODULE.PUZZLES!.field, moves: ["nope"] } } };
    expect(() => assemble("stub", STUB.dag, wrong, file({}, { monuments: [{ id: "m", x: 0, y: 0, puzzle: "field" }] }))).toThrow(/not in the subject's catalog/);
  });
});
