import { describe, expect, it } from "vitest";
import { KINDS } from "./index";
import { table, tableDrops, zoneAt } from "./table";

const kinds = KINDS.grade4;

describe("a value let go on a put-away card", () => {
  const t = { ...table(kinds, [{ kind: "cut-zeros", givens: { n: "470", d: "10" } }, { kind: "subtraction" }]) };
  const cut = tableDrops(kinds, t).find((d) => d.piece === "p0.b2")!.to;
  const drops = tableDrops(kinds, cut).filter((d) => d.piece === "p0.quot" && (d.to.parts[1].s as { a?: string; b?: string }) !== cut.parts[1].s);
  it("goes to the place on the side it is let go, and leaves what is open open", () => {
    const zones = drops.map((d) => d.zone!);
    const s = (x: number) => drops[zoneAt(zones, zones[0].x + x, zones[0].y + 10)].to;
    expect(drops).toHaveLength(2);
    expect(s(10).parts[1].s).toMatchObject({ a: expect.any(String), b: undefined });
    expect(s(110).parts[1].s).toMatchObject({ a: undefined, b: expect.any(String) });
    expect(s(10).open).toBe("p0");
  });
});
