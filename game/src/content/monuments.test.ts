import { describe, expect, it } from "vitest";
import { normalize, type Monument } from "./schema";
import { builtDays, monumentNeeds, monumentOpen, puzzleSkills } from "./monuments";
import { DAY_MS, latticeMs } from "../core/game";
import { STUB } from "./stub-package";

const nodes = normalize(STUB);
const mon: Monument = { id: "m", x: 0, y: 0, puzzle: "p" };
const puz = (skills: string[]) => ({ id: "p", uses: skills.map((skill) => ({ skill })) });
const with_ = (skills: string[]) => ({ p: puz(skills) });

describe("a monument opens when the skills its puzzle's components belong to are learned (note 76 §4 items 5-6; note 88 §4c)", () => {
  it("reads the skills from the components the puzzle uses, not from the town file", () => {
    expect(puzzleSkills(puz(["add", "area", "add"]))).toEqual(["add", "area"]);
  });
  it("needs the building of each of those skills", () => {
    expect(monumentNeeds(mon, with_(["mult1", "area_perim"]), nodes)).toEqual(["area_perim", "mult1"]);
  });
  it("refuses a component of no skill of the DAG, a puzzle with no components, and a puzzle the subject lacks", () => {
    expect(() => monumentNeeds(mon, with_(["nope"]), nodes)).toThrow(/no skill of the DAG/);
    expect(() => puzzleSkills(puz([]))).toThrow(/no component/);
    expect(() => monumentNeeds(mon, {}, nodes)).toThrow(/not among the subject's puzzles/);
  });
  it("is open once every building it needs stands", () => {
    const day = 20000, t = (d: number, h: number) => (latticeMs(d) + h * 3_600_000) / DAY_MS;
    const built = builtDays([
      { t: t(day, 9), kind: "lesson", node: "add", ok: true },
      { t: t(day + 2, 23), kind: "lesson", node: "sub", ok: false },
      { t: t(day + 3, 1), kind: "lesson", node: "sub", ok: true },
      { t: t(day + 5, 1), kind: "lesson", node: "add", ok: true },
    ]);
    expect(built).toEqual({ add: day, sub: day + 3 });
    expect(monumentOpen(["add", "sub"], built, day + 2)).toBe(false);
    expect(monumentOpen(["add", "sub"], built, day + 3)).toBe(true);
    expect(monumentOpen(["mult1"], built, day + 9)).toBe(false);
    expect(monumentOpen([], built, day)).toBe(true);
  });
});
