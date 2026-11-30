import { describe, expect, it } from "vitest";
import { Catalog } from "../../../interfaces/src/engine/session";
import { normalize, type Monument } from "./schema";
import { monumentNeeds, monumentOpen, puzzleUnits } from "./monuments";
import { CATALOG, STUB } from "./stub";

const nodes = normalize(STUB);
const mon = (moves: string[]): Monument => ({ id: "m", x: 0, y: 0, puzzle: { id: "p", moves } });

describe("a monument opens when the units its puzzle's moves use are learned (note 76 §4 items 5-6; note 88 §4c)", () => {
  it("reads the units from the catalog's owner of each move, not from the town file", () => {
    expect(puzzleUnits(mon(["answer.add", "resize.area", "answer.add"]), CATALOG)).toEqual(["add", "area"]);
  });
  it("needs the node that introduces each unit", () => {
    expect(monumentNeeds(mon(["answer.mult1", "resize.area_perim"]), CATALOG, nodes)).toEqual(["area_perim", "mult1"]);
  });
  it("needs no node for a base unit", () => {
    const base = { ...CATALOG.modules.get("add")!, unit: "count", moves: CATALOG.modules.get("add")!.moves.map((s) => ({ ...s, kind: "count.base", unit: "count" })) };
    const cat = new Catalog<any>([base], [...CATALOG.modules.values()]);
    expect(monumentNeeds(mon(["count.base", "answer.sub"]), cat, nodes)).toEqual(["sub"]);
  });
  it("refuses a move the catalog lacks, a unit no node introduces, and a puzzle with no moves", () => {
    expect(() => puzzleUnits(mon(["nope"]), CATALOG)).toThrow(/not in the subject's catalog/);
    expect(() => monumentNeeds(mon(["answer.add"]), CATALOG, nodes.filter((n) => n.id !== "add"))).toThrow(/introduced by no node/);
    expect(() => puzzleUnits(mon([]), CATALOG)).toThrow(/no moves/);
  });
  it("is open in a town once every node it needs is built", () => {
    expect(monumentOpen(["add", "sub"], { add: "built", sub: "laid" })).toBe(false);
    expect(monumentOpen(["add", "sub"], { add: "built", sub: "built" })).toBe(true);
  });
});
