import { Children, isValidElement, type ReactNode } from "react";
import { describe, expect, it } from "vitest";
import { table, tableDrops } from "../table";
import { multipleTest } from "./multiple_test";

type S = ReturnType<typeof multipleTest.start>;
const start = (n?: string, d?: string) => multipleTest.start({ n, d });
const verdict = (s: S) => multipleTest.outlets!(s)[0]?.value;

/** A move: the wheel to a works; cars (one, or one with all behind it) let go somewhere; the sum set; a number taken
 *  to a siding; or, in "divide", a blind pulled or a tile set down. */
type Move =
  | ["wheel", "signal" | "buffers" | "shed"]
  | ["car" | "tail", number, "yes" | "no" | "floor"]
  | ["sum", "s1" | "s0", number]
  | ["judge", "total" | "quot" | "rem" | "parked", "yes" | "no"]
  | ["pull", number, number]
  | ["tile", number | string, string];

function find(s: S, m: Move) {
  const drops = multipleTest.drops(s);
  // where a drop lets go, read off the state it leaves
  const where = (to: S) => to.parked && to.parked !== s.parked ? to.parked.side : "floor";
  let found = drops.filter(() => false);
  if (m[0] === "wheel") found = drops.filter((x) => x.piece === "wheel" && x.to.wheel === m[1]);
  else if (m[0] === "car" || m[0] === "tail") {
    found = drops.filter((x) => x.piece === `${m[0]}${m[1]}` && where(x.to) === m[2]
      && (m[2] !== "floor" || x.to.load.length > s.load.length || x.to.shed.length > s.shed.length));
  } else if (m[0] === "sum") found = drops.filter((x) => x.piece === s.sum.ids[m[2]] && x.to.sum.laid[m[1]]?.id === x.piece);
  else if (m[0] === "judge") {
    const piece = m[1] === "quot" ? "shed.quot" : m[1] === "rem" ? remPiece(s) : m[1];
    found = drops.filter((x) => x.piece === piece && x.to.parked?.side === m[2] && x.to.parked !== s.parked);
  } else if (m[0] === "pull") found = drops.filter((x) => x.piece === `shed.bar${m[1]}` && x.to.div?.rows[m[1]] === m[2]);
  else {
    const id = typeof m[1] === "number" ? s.div!.digits.ids[m[1]] : s.div!.digits.laid[m[1]].id;
    found = drops.filter((x) => x.piece === `shed.${id}` && x.to.div?.digits.laid[m[2]]?.id === id);
  }
  expect(found.length, JSON.stringify(m)).toBe(1);
  return found[0];
}
function remPiece(s: S) {
  const t = s.div!.digits.laid[`l${s.div!.n!.length - 1}`];
  return t ? `shed.${t.id}` : "shed.rem";
}
function play(n: string, d: string, moves: Move[]) {
  let s = start(n, d);
  const steps: string[] = [];
  for (const m of moves) {
    const x = find(s, m);
    steps.push(x.step === "move" ? "move" : x.step.skill);
    s = x.to;
  }
  return { s, steps };
}
/** A whole right division of the digits in "divide", in short-division's moves. */
function divide(n: string, d: number): Move[] {
  const moves: Move[] = [];
  let left = 0;
  [...n].forEach((c, k) => {
    const here = left * 10 + Number(c), q = Math.floor(here / d);
    if (q) moves.push(["pull", k, q]);
    left = here - q * d;
    if (!left) return;
    moves.push(["tile", left, `l${k}`]);
    if (k < n.length - 1) moves.push(["tile", `l${k}`, `p${k + 1}`]);
  });
  return moves;
}
const yn = (n: string, d: number) => (Number(n) % d ? "no" : "yes") as "yes" | "no";
/** The sum laid digit by digit, the ones first. */
const lay = (v: number): Move[] => [["sum", "s0", v % 10], ...(v > 9 ? [["sum", "s1", Math.floor(v / 10)] as Move] : [])];
const digitSum = (n: string) => [...n].reduce((a, c) => a + Number(c), 0);

/** A whole right solution by the quickest test. */
function solve(n: string, d: number): Move[] {
  const last = n.length - 1;
  if (d === 2 || d === 5) return [["wheel", "signal"], ["car", last, yn(n, d)]];
  const add: Move[] = [["wheel", "buffers"], ["tail", 0, "floor"], ...lay(digitSum(n))];
  if (d === 3 || d === 9) return [...add, ["judge", "total", yn(n, d)]];
  if (d === 6) return Number(n) % 2 ? [["wheel", "signal"], ["car", last, "no"]] : [...add, ["judge", "total", yn(String(digitSum(n)), 3)]];
  const from = d === 4 && n.length >= 3 ? n.length - 2 : 0;
  const part = n.slice(from);
  return [["wheel", "shed"], ["tail", from, "floor"], ...divide(part, d), ["judge", "rem", yn(part, d)]];
}

describe("Is it a multiple?", () => {
  const cases = [["51", 3], ["99999", 9], ["99999", 8], ["13716", 4], ["4718", 2], ["4716", 6], ["4715", 6], ["7", 5], ["1230", 5],
    ["1008", 4], ["34", 4], ["9", 4], ["91", 7], ["92", 7], ["5000", 8], ["123", 3], ["8", 9], ["10", 2]] as const;
  it.each(cases)("%s by %i", (n, d) => {
    expect(verdict(play(n, String(d), solve(n, d)).s)).toBe(yn(n, d));
  });

  it("records the step of each skill", () => {
    expect(play("4718", "2", solve("4718", 2)).steps).toEqual(["multiple.1", "test.1"]);
    expect(play("40", "5", solve("40", 5)).steps).toEqual(["multiple.1", "test.2"]);
    expect(play("51", "3", solve("51", 3)).steps).toEqual(["multiple.1", "run.1", "run.1", "test.3"]);
    expect(play("81", "9", solve("81", 9)).steps).toEqual(["multiple.1", "run.1", "run.1", "test.4"]);
    expect(play("52", "4", [["wheel", "shed"], ["tail", 0, "floor"], ["judge", "rem", "yes"]]).steps).toEqual(["multiple.1", "test.7", "group7.1"]);
    expect(play("316", "4", [["wheel", "shed"], ["tail", 1, "floor"]]).steps).toEqual(["multiple.1", "test.6"]);
    expect(play("56", "7", [["wheel", "shed"], ["tail", 0, "floor"]]).steps).toEqual(["multiple.1", "test.7"]);
    expect(play("56", "8", [["wheel", "signal"], ["tail", 0, "yes"]]).steps).toEqual(["multiple.1", "group7.1"]);
    expect(Object.keys(multipleTest.skills).sort()).toEqual(["group7.1", "multiple.1", "run.1", "test.1", "test.2", "test.3", "test.4", "test.6", "test.7"]);
  });

  it("multiple.1: the wheel on the wrong works is left there", () => {
    expect(play("51", "3", [["wheel", "signal"], ["car", 1, "no"]]).s).toMatchObject({ wheel: "signal" });
  });
  it("test.1: the wrong car, or the wrong siding", () => {
    expect(play("4718", "2", [["wheel", "signal"], ["car", 1, "no"]]).s.parked).toEqual({ side: "no", what: "cars", cars: [1] });
    expect(verdict(play("4718", "2", [["wheel", "signal"], ["car", 3, "no"]]).s)).toBe("no");
  });
  it("test.2: the wrong car, or the wrong siding", () => {
    expect(verdict(play("53", "5", [["wheel", "signal"], ["car", 0, "yes"]]).s)).toBe("yes");
  });
  it("run.1: a car left standing, or a wrong sum", () => {
    const { s } = play("999", "9", [["wheel", "buffers"], ["car", 0, "floor"], ["car", 2, "floor"], ...lay(17)]);
    expect(s).toMatchObject({ load: [0, 2] });
    expect(multipleTest.drops(s).some((x) => x.to.parked?.what === "total" && x.to.parked.v === "17")).toBe(true);
  });
  it("test.3 and test.4: the sum on the wrong siding", () => {
    expect(verdict(play("51", "3", [["wheel", "buffers"], ...lay(6), ["judge", "total", "no"]]).s)).toBe("no");
    expect(verdict(play("39", "9", [["wheel", "buffers"], ...lay(12), ["judge", "total", "yes"]]).s)).toBe("yes");
  });
  it("test.6: one car or three go in", () => {
    expect(play("13716", "4", [["wheel", "shed"], ["car", 4, "floor"]]).s.div?.n).toBe("6");
    expect(play("13716", "4", [["wheel", "shed"], ["tail", 2, "floor"]]).s.div?.n).toBe("716");
    expect(play("13716", "4", [["wheel", "shed"], ["car", 3, "floor"], ["car", 4, "floor"]]).s.div?.n).toBe("16");
  });
  it("test.7: only a tail goes in", () => {
    expect(verdict(play("174", "7", [["wheel", "shed"], ["tail", 1, "floor"], ...divide("74", 7), ["judge", "rem", "no"]]).s)).toBe("no");
  });
  it("group7.1: the quotient, or what is left on the wrong siding", () => {
    const moves: Move[] = [["wheel", "shed"], ["tail", 0, "floor"], ...divide("50", 7)];
    expect(play("50", "7", [...moves, ["judge", "quot", "yes"]]).s.parked).toEqual({ side: "yes", what: "quot", v: "7" });
    expect(play("50", "7", [...moves, ["judge", "rem", "yes"]]).s.parked).toEqual({ side: "yes", what: "rem", v: "1" });
  });

  it("takes up again what was put down", () => {
    let { s } = play("51", "3", [["wheel", "buffers"], ["tail", 0, "floor"], ...lay(6), ["judge", "total", "yes"]]);
    s = find(s, ["judge", "parked", "no"]).to;
    expect(verdict(s)).toBe("no");
    const back = multipleTest.drops(s).find((x) => x.piece === "parked" && !x.to.parked)!;
    expect(back.step).toBe("move");
    expect(back.to.sum.laid.s0.d).toBe(6);
    // a car goes back from the adding line; another works clears this one
    expect(multipleTest.drops(back.to).some((x) => x.piece === "car1" && x.step === "move" && x.to.load.join() === "0")).toBe(true);
    expect(find(back.to, ["wheel", "signal"]).to).toMatchObject({ load: [], sum: { laid: {} } });
    s = play("56", "7", [["wheel", "shed"], ["tail", 0, "floor"]]).s;
    expect(multipleTest.drops(s).find((x) => x.piece === "tow")!.to.shed).toEqual([]);
  });

  it("takes carried numbers and gives its verdict", () => {
    const [n, d] = multipleTest.inlets!(start());
    expect(n.put("13716")).toMatchObject({ n: "13716" });
    expect(n.put("123456").n).toBeUndefined();
    expect(d.put("7").d).toBe("7");
    expect(d.put("12").d).toBeUndefined();
    expect(multipleTest.drops(start("12"))).toEqual([]);
    const t = table({ "multiple-test": multipleTest }, [{ kind: "multiple-test", givens: { n: "12", d: "2" } }]);
    expect(tableDrops({ "multiple-test": multipleTest }, t).length).toBe(3);
  });

  // dragology blends two drawings element by element: what has the same id must be built the same way in both
  it("draws each piece the same way wherever it stands", () => {
    const shapes = (s: S) => {
      const out = new Map<string, string>();
      const shape = (node: ReactNode): string => {
        if (Array.isArray(node)) return node.map(shape).join("");
        if (!isValidElement(node)) return "";
        const p = node.props as { id?: string; children?: ReactNode };
        const inside = Children.toArray(p.children).map(shape).join("");
        const own = `${String(node.type)}(${inside})`;
        if (p.id) { out.set(p.id, `${String(node.type)}(${Children.toArray(p.children).filter((c) => isValidElement(c) && !(c.props as { id?: string }).id).map(shape).join("")})`); return ""; }
        return own;
      };
      shape(multipleTest.draw(s, { piece: (id) => ({ id }), can: (id) => multipleTest.drops(s).some((x) => x.piece === id) }));
      return out;
    };
    let seed = 11;
    const rnd = (n: number) => (seed = (seed * 48271) % 2147483647) % n;
    // short-division's own pieces and groups that only hold pieces are not ours to hold to this
    const ours = (id: string) => !id.startsWith("shed") && !["train", "adding", "dividing"].includes(id) && !id.startsWith("tail");
    for (const g of multipleTest.samples) {
      let s = multipleTest.start(g);
      for (let i = 0; i < 25; i++) {
        const drops = multipleTest.drops(s);
        if (!drops.length) break;
        const a = shapes(s);
        for (let j = 0; j < 6; j++) {
          for (const [id, b] of shapes(drops[rnd(drops.length)].to)) if (a.has(id) && ours(id)) expect(b, id).toBe(a.get(id));
        }
        s = drops[rnd(drops.length)].to;
      }
    }
  }, 60000);
});
