import { describe, expect, it } from "vitest";
import { chooseSign, combine, divideBy, equivalent, gradeSolved, makeEquation, moveTerm, showEq, tidy } from "./algebra/model";
import { commit, gradeBisect, gradeEquilateral, reachable, startState, type GeoState } from "./geometry/model";
import { andElim, dropOn, gradeProof, makeProof, parse, show } from "./logic/model";

function draw(s: GeoState, tool: "seg" | "circle", from: string, to: string): GeoState {
  const t = reachable({ ...s, tool }, from).find((x) => x.draft!.to === to)!;
  return commit(t);
}

describe("geometry", () => {
  it("Euclid I.1 in four moves", () => {
    let s = startState(true);
    expect(gradeEquilateral(s).pass).toBe(false);
    s = draw(s, "circle", "A", "B");
    s = draw(s, "circle", "B", "A");
    const C = s.points.find((p) => p.label === "C")!;
    expect(C).toBeTruthy();
    expect(gradeEquilateral(s).message).toMatch(/aren't both drawn/);
    s = draw(s, "seg", "A", "C");
    s = draw(s, "seg", "B", "C");
    expect(gradeEquilateral(s)).toEqual({ pass: true, message: "Triangle ABC is equilateral." });
    expect(s.log.map((m) => m.kind)).toEqual([
      "postulate 3 (circle)",
      "postulate 3 (circle)",
      "postulate 1 (segment)",
      "postulate 1 (segment)",
    ]);
  });
  it("Euclid I.10 in three moves", () => {
    let s = startState(true);
    s = draw(s, "circle", "A", "B");
    s = draw(s, "circle", "B", "A");
    s = draw(s, "seg", "C", "D");
    expect(gradeBisect(s).pass).toBe(true);
  });
  it("repeating an object is logged as a non-move", () => {
    let s = startState(true);
    s = draw(s, "circle", "A", "B");
    s = draw(s, "circle", "A", "B");
    expect(s.log[1].ok).toBe(false);
    expect(s.objs.length).toBe(2);
  });
});

describe("algebra", () => {
  it("solves 3x + 5 = 20 in lesson mode", () => {
    let s = makeEquation("3x + 5 = 20");
    const five = s.lhs[1].id, x = s.lhs[0].id, twenty = s.rhs[0].id;
    s = tidy(moveTerm(s, five, "rhs", 1, false));
    expect(showEq(s)).toBe("3x = 20 − 5");
    s = tidy(combine(s, s.rhs[1].id, twenty));
    expect(showEq(s)).toBe("3x = 15");
    s = tidy(divideBy(s, x));
    expect(showEq(s)).toBe("x = 5");
    expect(gradeSolved(s).pass).toBe(true);
  });
  it("test mode: wrong sign choice is caught and named", () => {
    let s = makeEquation("3x + 5 = 20");
    s = moveTerm(s, s.lhs[1].id, "rhs", 1, true);
    expect(s.pending).toBeTruthy();
    s = chooseSign(s, 1); // keeps +5: wrong
    expect(equivalent(s)).toBe(false);
    s = tidy(combine(s, s.rhs[1].id, s.rhs[0].id));
    s = tidy(divideBy(s, s.lhs[0].id));
    const v = gradeSolved(s);
    expect(v.pass).toBe(false);
    expect(v.message).toMatch(/move 1 \(transpose\)/);
  });
  it("test mode: combining unlike terms is named", () => {
    let s = makeEquation("3x + 5 = 20");
    s = tidy(combine(s, s.lhs[1].id, s.lhs[0].id));
    expect(showEq(s)).toBe("8x = 20");
    expect(s.log[0].kind).toBe("ERROR combined unlike terms");
  });
  it("test mode: dividing only part of a side is named", () => {
    let s = makeEquation("3x + 6 = 12");
    s = divideBy(s, s.lhs[0].id);
    expect(showEq(s)).toBe("x + 6 = 4");
    expect(s.log[0].ok).toBe(false);
  });
});

describe("logic", () => {
  it("parses and prints", () => {
    expect(show(parse("p & q -> r"))).toBe("p ∧ q → r");
    expect(show(parse("(p -> q) -> r"))).toBe("(p → q) → r");
  });
  it("p ∧ q, p → r, q → s ⊢ r ∧ s", () => {
    let s = makeProof(["p & q", "p -> r", "q -> s"], "r & s");
    s = andElim(s, "c0", "l"); // c3 = p
    s = andElim(s, "c0", "r"); // c4 = q
    s = dropOn(s, "c3", "c1").state; // c5 = r
    s = dropOn(s, "c4", "c2").state; // c6 = s
    s = dropOn(s, "c5", "c6").state; // r ∧ s
    expect(gradeProof(s).pass).toBe(true);
    expect(s.log.every((m) => m.ok)).toBe(true);
  });
  it("affirming the consequent is named and doesn't count", () => {
    let s = makeProof(["s", "p -> s", "s -> t"], "t");
    const r = dropOn(s, "c0", "c1");
    expect(r.legal).toBe(false);
    s = r.state;
    expect(s.log[0].kind).toBe("ERROR affirming the consequent");
    expect(show(s.cards[3].f)).toBe("p");
    expect(s.cards[3].sound).toBe(false);
  });
});
