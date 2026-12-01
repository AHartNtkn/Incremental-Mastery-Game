import { describe, expect, it } from "vitest";
import { Catalog } from "../../../interfaces/src/engine/session";
import { normalize, type Monument } from "./schema";
import { builtDays, monumentNeeds, monumentOpen, puzzleUnits } from "./monuments";
import { DAY_MS, latticeMs } from "../core/game";
import { openingOn } from "../../tools/reference_path";
import { CATALOG } from "./stub";
import { STUB } from "./stub-package";

const nodes = normalize(STUB);
const mon: Monument = { id: "m", x: 0, y: 0, puzzle: "p" };
const puz = (moves: string[]) => ({ id: "p", moves });
const with_ = (moves: string[]) => ({ p: puz(moves) });

describe("a monument opens when the units its puzzle's moves use are learned (note 76 §4 items 5-6; note 88 §4c)", () => {
  it("reads the units from the catalog's owner of each move, not from the town file", () => {
    expect(puzzleUnits(puz(["answer.add", "resize.area", "answer.add"]), CATALOG)).toEqual(["add", "area"]);
  });
  it("needs the node that introduces each unit", () => {
    expect(monumentNeeds(mon, with_(["answer.mult1", "resize.area_perim"]), CATALOG, nodes)).toEqual(["area_perim", "mult1"]);
  });
  it("needs no node for a base unit", () => {
    const base = { ...CATALOG.modules.get("add")!, unit: "count", moves: CATALOG.modules.get("add")!.moves.map((s) => ({ ...s, kind: "count.base", unit: "count" })) };
    const cat = new Catalog<any>([base], [...CATALOG.modules.values()]);
    expect(monumentNeeds(mon, with_(["count.base", "answer.sub"]), cat, nodes)).toEqual(["sub"]);
  });
  it("refuses a move the catalog lacks, a unit no node introduces, a puzzle with no moves, and a puzzle the subject lacks", () => {
    expect(() => puzzleUnits(puz(["nope"]), CATALOG)).toThrow(/not in the subject's catalog/);
    expect(() => monumentNeeds(mon, with_(["answer.add"]), CATALOG, nodes.filter((n) => n.id !== "add"))).toThrow(/introduced by no node/);
    expect(() => puzzleUnits(puz([]), CATALOG)).toThrow(/no moves/);
    expect(() => monumentNeeds(mon, {}, CATALOG, nodes)).toThrow(/not among the subject's puzzles/);
  });
  it("is open from the lattice day after the last building it needs first stood (the reference path's rule)", () => {
    const day = 20000, t = (d: number, h: number) => (latticeMs(d) + h * 3_600_000) / DAY_MS;
    const built = builtDays([
      { t: t(day, 9), kind: "lesson", node: "add", ok: true },
      { t: t(day + 2, 23), kind: "lesson", node: "sub", ok: false },
      { t: t(day + 3, 1), kind: "lesson", node: "sub", ok: true },
      { t: t(day + 5, 1), kind: "lesson", node: "add", ok: true },
    ]);
    expect(built).toEqual({ add: day, sub: day + 3 });
    expect(monumentOpen(["add", "sub"], built, day + 3)).toBe(false);
    expect(monumentOpen(["add", "sub"], built, day + 4)).toBe(true);
    expect(monumentOpen(["mult1"], built, day + 9)).toBe(false);
    expect(monumentOpen([], built, day)).toBe(true);
  });
  it("opens on the same return as the reference run's openingOn, start by start", () => {
    const run = { start: 3, order: ["add", "multf", "sub"], at: [0, 2, 5] } as never;
    const built = { add: 3, multf: 5, sub: 8 };
    for (let j = 0; j < 10; j++) expect(monumentOpen(["sub", "multf"], built, 3 + j)).toBe(openingOn(run, ["sub", "multf"]) <= j);
  });
});
