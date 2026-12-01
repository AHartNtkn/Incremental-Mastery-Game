import { describe, expect, it } from "vitest";
import { normalize, type Layout, type TownFiles } from "./schema";
import { townOf } from "./town";
import { spriteOf } from "./art";
import { assemble } from "./package";
import { STUB_MODULE } from "./stub";
import { STUB } from "./stub-package";

const nodes = normalize(STUB);
const file = (plots: Layout["plots"], extra: TownFiles & { wonder?: Layout["wonder"]; hall?: Layout["hall"] } = {}): TownFiles => {
  const { wonder, hall, ...rest } = extra;
  return { layout: { plots, wonder, hall }, ...rest };
};

describe("the town is read from the town file (decision 2026-11-23 'Fixed, authored town layout')", () => {
  it("draws the stub from its authored town file: every node placed there, none on the stopgap", () => {
    const t = townOf(nodes, STUB.town);
    expect(t.unplaced).toEqual([]);
    for (const n of nodes) {
      expect(t.plots[n.id]).toMatchObject(STUB.town!.layout!.plots![n.id]);
      expect(t.plots[n.id].building).toBe(STUB.town!.art![`buildings/${n.id}/building`]);
    }
    expect(t.hall).toEqual(STUB.town!.layout!.hall);
    expect(t.wonder).toEqual(STUB.town!.layout!.wonder);
    for (const n of nodes) expect(t.plots[n.id].levels).toEqual(STUB.town!.buildings![n.id].upgrades);
    expect(t.levels).toBe(STUB.town!.buildings![nodes[0].id].upgrades!.length);
  });
  it("puts an authored plot, hall, wonder and look exactly where the file says", () => {
    const t = townOf(nodes, file({ [nodes[0].id]: { x: 500, y: -40 } }, { hall: { x: 10, y: 20 }, wonder: { x: -300, y: 0 } }));
    expect(t.plots[nodes[0].id]).toMatchObject({ x: 500, y: -40 });
    expect(t.hall).toEqual({ x: 10, y: 20 });
    expect(t.wonder).toEqual({ x: -300, y: 0 });
  });
  it("places what the file leaves out on the stopgap spiral, outside every authored plot", () => {
    const placed = { [nodes[0].id]: { x: 200, y: 0 }, [nodes[1].id]: { x: -150, y: 90 } };
    const t = townOf(nodes, file(placed));
    expect(t.unplaced.sort()).toEqual(nodes.slice(2).map((n) => n.id).sort());
    const reach = Math.max(...Object.values(placed).map((p) => Math.hypot(p.x, p.y / 0.72)));
    for (const id of t.unplaced) expect(Math.hypot(t.plots[id].x, t.plots[id].y / 0.72)).toBeGreaterThan(reach);
  });
  it("keeps the stopgap spiral off an authored wonder and monuments (game review 21 F1)", () => {
    for (const k of [1, 2, 3, 4]) {
      const plots = Object.fromEntries(nodes.slice(0, k).map((n, i) => [n.id, { x: 40 * i, y: 30 }]));
      const wonder = { x: 83, y: 192 }, monument = { id: "m", x: -150, y: -260, puzzle: "p" };
      const t = townOf(nodes, file(plots, { wonder, monuments: [monument] }));
      for (const id of t.unplaced) for (const p of [wonder, monument]) expect(Math.hypot(t.plots[id].x - p.x, t.plots[id].y - p.y)).toBeGreaterThan(60);
    }
  });
  it("with no town files, places every node on the stopgap with the default building's upgrades", () => {
    const t = townOf(nodes, {});
    expect(t.unplaced.length).toBe(nodes.length);
    for (const n of nodes) expect(t.plots[n.id].levels.length).toBe(t.levels);
  });
  it("draws each building and each of its upgrades from that building's own folder, the rest from the defaults", () => {
    const id = nodes[0].id, own = { svg: "<g class='mine'/>" }, flowers = { svg: "<g class='flowers'/>" };
    const buildings = Object.fromEntries(nodes.map((n, i) => [n.id, { upgrades: [{ id: "mill", icon: "🏭", name: "Open" }, i ? { id: "tree", icon: "🌳", name: "A tree" } : { id: "flowers", icon: "🌷", name: "Flowers" }] }]));
    const t = townOf(nodes, { buildings,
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
    expect(() => townOf(nodes, { buildings: { [nodes[0].id]: { upgrades: [{ id: "mill", icon: "🏭", name: "Open" }] } } })).toThrow(/different numbers/);
  });
  it("refuses an art file the town does not draw: an unknown node, upgrade or scenery part", () => {
    const art = (key: string) => ({ art: { [key]: { svg: "" } } });
    expect(() => townOf(nodes, art("buildings/nowhere/building"))).toThrow(/not a part/);
    expect(() => townOf(nodes, art(`buildings/${nodes[0].id}/nope`))).toThrow(/not a part/);
    expect(() => townOf(nodes, art("scenery/castle"))).toThrow(/not a part/);
  });
  it("refuses a plot for a node the DAG does not have", () => {
    expect(() => townOf(nodes, file({ nowhere: { x: 0, y: 0 } }))).toThrow(/not a node/);
  });
});

describe("a subject's package is assembled from data alone", () => {
  it("takes a schedule only when it is this subject's, and says when no town is authored", () => {
    const other = { ...STUB.schedule!, subject: "elsewhere" };
    const { pkg, notes } = assemble("stub", STUB.dag, STUB_MODULE, undefined, other);
    expect(pkg.town).toBeUndefined();
    expect(pkg.schedule).toBeUndefined();
    expect(notes.join(" ")).toMatch(/No town is authored/);
    expect(notes.join(" ")).toMatch(/No coin schedule/);
  });
  it("says how many buildings the town file does not place yet", () => {
    const { notes } = assemble("stub", STUB.dag, STUB_MODULE, file({ [nodes[0].id]: { x: 0, y: 300 } }), STUB.schedule as never);
    expect(notes.join(" ")).toContain(`${nodes.length - 1} of ${nodes.length} buildings`);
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
