import { describe, expect, it } from "vitest";
import { normalize, type Layout, type TownFiles } from "./schema";
import { townOf } from "./town";
import { pngSize } from "../../vite-png-sprite";
import { readFileSync } from "node:fs";
import { assemble } from "./package";
import { STUB_PARTS } from "./stub";
import { STUB } from "./stub-package";
import { noSchedule } from "../core/coin-schedule";

const nodes = normalize(STUB);
const png = (name: string, width = 40, height = 32) => ({ src: `${name}.png`, width, height });
const every = STUB.town!.layout!.plots!;
/** A town file placing every node where the stub does, with these plots and files over it. */
const file = (plots: Layout["plots"] = {}, extra: TownFiles & { hall?: Layout["hall"] } = {}): TownFiles => {
  const { hall, ...rest } = extra;
  return { layout: { plots: { ...every, ...plots }, hall }, ...rest };
};

describe("something hidden", () => {
  it("is on the nearest of the scenery it is part of, wherever that stands, and nowhere when the plan has none", () => {
    const fish = { on: "pond", x: 1, y: 2, wide: 5, tap: { x: 0, y: 0, w: 5, h: 5 }, play: [0, 1], sound: "bubbles" };
    const at = (props: { art: string; x: number; y: number }[], width = 10) =>
      townOf(nodes, { layout: { plots: every, props }, hidden: { fish }, art: { "scenery/pond": png("pond"), "hidden/fish": png("fish", width, 5) } }).hidden.map((h) => [h.at.x, h.at.y]);
    expect(at([{ art: "pond", x: 90, y: 0 }, { art: "pond", x: 0, y: -40 }])).toEqual([[0, -40]]);
    expect(at([])).toEqual([]);
    expect(() => at([], 5)).toThrow(/too few drawings/);
  });
});

describe("the town is read from the town file (design.md, the player's screen: the layout is ours)", () => {
  it("draws the stub from its authored town file: every node placed there", () => {
    const t = townOf(nodes, STUB.town);
    for (const n of nodes) {
      expect(t.plots[n.id]).toMatchObject(STUB.town!.layout!.plots![n.id]);
      const drawn = STUB.town!.art![`buildings/${n.id}/building`];
      if (drawn) expect(t.plots[n.id]).toMatchObject({ building: drawn });
      else expect(t.plots[n.id].building?.src).toMatch(/house-/);
    }
    // The stub draws one building and its workshop upgrade, as PNG files read through "?sprite".
    expect(t.plots.add.building).toMatchObject({ width: 40, height: 32 });
    expect(t.plots.add.building!.src).toMatch(/building\.png/);
    expect(Object.keys(t.plots.add.upgrades)).toEqual(["workshop"]);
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
    const id = nodes[0].id, own = png("mine"), flowers = png("flowers");
    const buildings = Object.fromEntries(nodes.map((n, i) => [n.id, { upgrades: [{ id: "mill", icon: "🏭", name: "Open" }, i ? { id: "tree", icon: "🌳", name: "A tree" } : { id: "flowers", icon: "🌷", name: "Flowers" }] }]));
    const t = townOf(nodes, { ...file(), buildings,
      art: { [`buildings/${id}/building`]: own, [`buildings/${id}/flowers`]: flowers, "scenery/hall": own } });
    expect(t.plots[id].building).toBe(own);
    expect(t.plots[id].upgrades).toEqual({ flowers });
    expect(t.plots[id].levels.map((f) => f.id)).toEqual(["mill", "flowers"]);
    expect(t.plots[nodes[1].id].levels.map((f) => f.id)).toEqual(["mill", "tree"]);
    expect(t.levels).toBe(2);
    expect(t.scenery.hall).toEqual({ art: own });
    expect(t.ground?.sprite).toBeDefined();
    for (const n of nodes.slice(1)) expect(t.plots[n.id].building).toBeDefined();
  });
  it("reads an image's size in pixels from its PNG file", () => {
    expect(pngSize(readFileSync(new URL("../../test-fixtures/stub/town/buildings/add/building.png", import.meta.url)))).toEqual({ width: 40, height: 32 });
    expect(() => pngSize(Buffer.from("<svg/>"))).toThrow(/not a PNG/);
  });
  it("refuses an upgrade image whose size differs from its building's: a building's images are layers of one canvas", () => {
    const id = nodes[0].id, upgrades = (n: string) => STUB.town!.buildings![n].upgrades!;
    const art = { [`buildings/${id}/building`]: png("b"), [`buildings/${id}/${upgrades(id)[0].id}`]: png("u", 40, 36) };
    expect(() => townOf(nodes, { ...file(), buildings: STUB.town!.buildings, art })).toThrow(new RegExp(`buildings/${id}/${upgrades(id)[0].id}\\.png is 40×36 pixels.*40×32`));
  });
  it("refuses buildings with different numbers of upgrades (every building has ℓ_max, note 88 §4b)", () => {
    expect(() => townOf(nodes, { ...file(), buildings: { [nodes[0].id]: { upgrades: [{ id: "mill", icon: "🏭", name: "Open" }] } } })).toThrow(/different numbers/);
  });
  it("stands the plan's scenery on its spots and along its streets, and refuses a sprite that isn't there", () => {
    const tree = png("tree", 30, 60), plan = (until: string): TownFiles => ({
      layout: { plots: every, ground: { x: -9, y: -8 }, city: { x: -5, y: -5, w: 10, h: 10 }, props: [{ art: "tree", x: 3, y: 4 }], neighborhoods: { green: { name: "Green", instrument: "reed-flute", spots: [{ x: 1, y: 2, until }, { x: 5, y: 6 }] } } },
      art: { "scenery/tree": tree, "scenery/ground": png("land") } });
    const t = townOf(nodes, plan("tree"));
    expect(t.props).toEqual([{ x: 3, y: 4, art: tree }]);
    expect(t.until).toEqual([{ x: 1, y: 2, art: tree }]);
    expect(t.ground).toEqual({ sprite: png("land"), at: { x: -9, y: -8 } });
    expect(() => townOf(nodes, plan("castle"))).toThrow(/scenery\/castle\.png/);
  });
  it("ignores files for what the town does not draw: an unknown node, upgrade, scenery part or plot", () => {
    const art = (key: string) => ({ art: { [key]: png("x") } });
    const plain = townOf(nodes, file());
    for (const extra of [art("buildings/nowhere/building"), art(`buildings/${nodes[0].id}/nope`), art("scenery/castle")])
      expect(townOf(nodes, { ...file(), ...extra })).toEqual(plain);
    expect(townOf(nodes, file({ nowhere: { x: 0, y: 0 } })).plots).toEqual(plain.plots);
  });
});

describe("a subject's package is assembled from data alone", () => {
  it("takes a schedule only when it is this subject's", () => {
    const other = { ...noSchedule(), subject: "elsewhere" };
    const { pkg, notes } = assemble("stub", STUB.dag, STUB_PARTS, file(), other);
    expect(pkg.schedule).toBeUndefined();
    expect(notes.join(" ")).toMatch(/No monument prices/);
  });
  it("says how many buildings are still placeholders", () => {
    const { notes } = assemble("stub", STUB.dag, STUB_PARTS, { ...file(), art: { [`buildings/${nodes[0].id}/building`]: png("x") } });
    expect(notes.join(" ")).toContain(`${nodes.length - 1} of ${nodes.length} buildings are still placeholders`);
  });
  it("refuses a subject whose town places no skill", () => {
    expect(() => assemble("stub", STUB.dag, STUB_PARTS, undefined)).toThrow(/no plot/);
  });
});

describe("a town file's monuments are checked when the package is assembled", () => {
  it("refuses a monument whose puzzle the subject lacks, or whose puzzle uses a component of no skill of the subject", () => {
    const bad = file({}, { monuments: [{ id: "m", x: 0, y: 0, puzzle: "nope" }] });
    expect(() => assemble("stub", STUB.dag, STUB_PARTS, bad)).toThrow(/not among the subject's puzzles/);
    const wrong = { ...STUB_PARTS, puzzles: { field: { ...STUB_PARTS.puzzles!.field, skills: ["nope"] } } };
    expect(() => assemble("stub", STUB.dag, wrong, file({}, { monuments: [{ id: "m", x: 0, y: 0, puzzle: "field" }] }))).toThrow(/no skill of the DAG/);
  });
});
