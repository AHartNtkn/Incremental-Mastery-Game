import { describe, expect, it } from "vitest";
import { normalize, type TownFile } from "./schema";
import { townOf, TOWN_SCHEMA } from "./town";
import { assemble } from "./package";
import { STUB_MODULE } from "./stub";
import { STUB } from "./stub-package";

const nodes = normalize(STUB);
const file = (plots: TownFile["plots"], extra: Partial<TownFile> = {}): TownFile => ({ schema: TOWN_SCHEMA, subject: "stub", plots, ...extra });

describe("the town is read from the town file (decision 2026-11-23 'Fixed, authored town layout')", () => {
  it("draws the stub from its authored town file: every node placed there, none on the stopgap", () => {
    const t = townOf(nodes, STUB.town);
    expect(t.unplaced).toEqual([]);
    for (const n of nodes) {
      const p = STUB.town!.plots![n.id];
      expect(t.plots[n.id]).toMatchObject({ x: p.x, y: p.y, paint: p.paint });
      expect(t.plots[n.id].building).toEqual([p.building].flat());
    }
    expect(t.hall).toEqual(STUB.town!.hall);
    expect(t.wonder).toEqual(STUB.town!.wonder);
    expect(t.flourishes).toEqual(STUB.town!.flourishes);
  });
  it("puts an authored plot, hall, wonder and look exactly where the file says", () => {
    const t = townOf(nodes, file({ [nodes[0].id]: { x: 500, y: -40, building: ["house-2", "house-1"], paint: { "--hue": "120" } } }, { hall: { x: 10, y: 20 }, wonder: { x: -300, y: 0 } }));
    expect(t.plots[nodes[0].id]).toEqual({ x: 500, y: -40, building: ["house-2", "house-1"], paint: { "--hue": "120" } });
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
      const wonder = { x: 83, y: 192 }, monument = { id: "m", x: -150, y: -260, puzzle: { id: "p", moves: ["answer.add"] } };
      const t = townOf(nodes, file(plots, { wonder, monuments: [monument] }));
      for (const id of t.unplaced) for (const p of [wonder, monument]) expect(Math.hypot(t.plots[id].x - p.x, t.plots[id].y - p.y)).toBeGreaterThan(60);
    }
  });
  it("with no town file, places every node on the stopgap and has no flourishes", () => {
    const t = townOf(nodes);
    expect(t.unplaced.length).toBe(nodes.length);
    expect(t.flourishes).toEqual([]);
  });
  it("takes all its art from data: the defaults file, with the subject's sprites and scenery over it", () => {
    const t = townOf(nodes);
    for (const id of [...Object.values(t.scenery).flat(), ...Object.values(t.plots).flatMap((p) => p.building)]) expect(t.art[id as string]).toBeDefined();
    const own = townOf(nodes, file({}, { art: { tower: { svg: "<rect/>" } }, scenery: { hall: "tower" } }));
    expect(own.scenery.hall).toBe("tower");
    expect(own.scenery.ground).toBe(t.scenery.ground);
  });
  it("refuses a sprite id that has no art", () => {
    expect(() => townOf(nodes, file({ [nodes[0].id]: { x: 0, y: 0, building: "nope" } }))).toThrow(/no art/);
    expect(() => townOf(nodes, file({}, { scenery: { ground: "nope" } }))).toThrow(/no art/);
    expect(() => townOf(nodes, file({}, { flourishes: [{ icon: "x", name: "X", sprite: "nope" }] }))).toThrow(/no art/);
  });
  it("refuses a plot for a node the DAG does not have, and another schema", () => {
    expect(() => townOf(nodes, file({ nowhere: { x: 0, y: 0 } }))).toThrow(/not a node/);
    expect(() => townOf(nodes, { ...file({}), schema: "other/1" })).toThrow(/schema/);
  });
});

describe("a subject's package is assembled from data alone", () => {
  it("takes a town and a schedule only when they are this subject's", () => {
    const other = { ...STUB.schedule!, subject: "elsewhere" };
    const { pkg, notes } = assemble("stub", STUB.dag, STUB_MODULE, { ...STUB.town!, subject: "elsewhere" }, other);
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
  it("refuses a monument whose puzzle names a move the subject lacks", () => {
    const bad = file({}, { monuments: [{ id: "m", x: 0, y: 0, puzzle: { id: "p", moves: ["nope"] } }] });
    expect(() => assemble("stub", STUB.dag, STUB_MODULE, bad)).toThrow(/not in the subject's catalog/);
  });
});
